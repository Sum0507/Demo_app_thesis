"""The "backend": loads the saved models and turns text into P(AI).

Models are found automatically in the models/ folder:
  * models/*.joblib            -> a classical model (TF-IDF + LR / NB / SVM / RF), made by tools/train_classic.py
  * models/<name>/config.json  -> a fine-tuned transformer folder (model.save_pretrained + tokenizer.save_pretrained)
  * models/hub_models.json     -> transformers stored in a Hugging Face model repo instead of this folder
Track B:
  * models/*.pt                -> the from-scratch character CNN (checkpoint with 'vocab', 'L', 'state')
  * models/<name>/detector_config.json -> the contrastive BanglaBERT (encoder + classifier_head.pt, mean pooling)
  * trackb/                    -> the rewrite-based check (RAiDAR), still a slot (see trackb/__init__.py).
Every detector answers the same two questions: predict_proba(texts) and explain(text).
"""
import json
import os
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
MODELS_DIR = ROOT / 'models'

try:
    from lime.lime_text import LimeTextExplainer
    LIME_AVAILABLE = True
except Exception:  # pragma: no cover
    LIME_AVAILABLE = False


class Detector:
    key = ''
    name = ''
    track = 'Track A'
    family = ''
    order = 50
    note = ''              # shown in the model list (e.g. scores from the thesis)

    def available(self) -> bool:
        return True

    def predict_proba(self, texts):          # -> np.ndarray of P(AI), one per text
        raise NotImplementedError

    def explain(self, text, num_samples=300):  # -> list of (word, weight); weight > 0 pushes towards AI
        if not LIME_AVAILABLE:
            return occlusion_explain(self.predict_proba, text)
        explainer = LimeTextExplainer(class_names=['human', 'AI'], split_expression=r'\s+', random_state=42)
        def fn(xs):
            p = np.asarray(self.predict_proba(list(xs)))
            return np.column_stack([1 - p, p])
        exp = explainer.explain_instance(text, fn, num_features=40, num_samples=num_samples, labels=(1,))
        return exp.as_list(label=1)


def occlusion_explain(predict, text, max_words=300):
    """Fallback when LIME is missing: drop one word at a time and see how P(AI) moves."""
    words = text.split()[:max_words]
    base = predict([' '.join(words)])[0]
    variants = [' '.join(words[:i] + words[i + 1:]) for i in range(len(words))]
    probs = predict(variants)
    scores = Counter()
    for w, p in zip(words, probs):
        scores[w] += base - p
    return sorted(scores.items(), key=lambda kv: -abs(kv[1]))[:40]


class ClassicDetector(Detector):
    """TF-IDF + scikit-learn classifier saved as {'vectorizer', 'classifier', 'meta'} with joblib."""

    def __init__(self, path):
        import joblib
        obj = joblib.load(path)
        self.vec, self.clf, meta = obj['vectorizer'], obj['classifier'], obj.get('meta', {})
        self.key = meta.get('key', Path(path).stem)
        self.name = meta.get('name', self.key)
        self.family = meta.get('family', 'Classical ML')
        self.order = meta.get('order', 10)
        self.note = meta.get('note', '')
        self.meta = meta

    def predict_proba(self, texts):
        return self.clf.predict_proba(self.vec.transform(texts))[:, 1]

    def explain(self, text, num_samples=500):
        if hasattr(self.clf, 'coef_'):
            return self._exact_linear(text)
        return super().explain(text, num_samples)

    def _exact_linear(self, text):
        """Exact word contributions for logistic regression on character n-grams.

        logit(P(AI)) = intercept + sum_f coef_f * tfidf_f. Every n-gram of the char_wb analyzer belongs to one
        word, so each word gets the summed contribution of its n-grams (an n-gram seen in k words is split k ways).
        The word scores therefore add up exactly to the model's logit minus the intercept.
        """
        analyzer = self.vec.build_analyzer()
        x = self.vec.transform([text]).tocsr()
        weight = dict(zip(x.indices, x.data * self.clf.coef_[0][x.indices]))
        vocab = self.vec.vocabulary_
        words = text.split()
        grams = [[vocab[g] for g in analyzer(w) if g in vocab] for w in words]
        count = Counter(f for gs in grams for f in gs)
        scores = Counter()
        for w, gs in zip(words, grams):
            scores[w] += sum(weight.get(f, 0.0) / count[f] for f in gs)
        return sorted(scores.items(), key=lambda kv: -abs(kv[1]))


class TransformerDetector(Detector):
    """A fine-tuned encoder (BanglaBERT, XLM-R, ...) loaded lazily on first use."""

    def __init__(self, source, meta):
        self.source = source
        self.key = meta.get('key', Path(str(source)).name)
        self.name = meta.get('name', self.key)
        self.family = meta.get('family', 'Transformer')
        self.order = meta.get('order', 30)
        self.note = meta.get('note', '')
        self.max_len = int(meta.get('max_len', 256))
        self.track = meta.get('track', 'Track A')
        self.meta = meta
        self._model = self._tok = None
        self.error = ''
        try:
            import torch  # noqa: F401
            import transformers  # noqa: F401
        except Exception as e:  # pragma: no cover
            self.error = f'torch/transformers not installed ({e.__class__.__name__})'
        src = Path(str(source))
        if not self.error and src.is_dir() and not any(
                (src / w).exists() for w in ('model.safetensors', 'pytorch_model.bin')):
            # config/tokenizer present but weights not uploaded yet: hide it instead of failing on use
            self.error = 'model weights (model.safetensors) not found'

    def available(self):
        return not self.error

    def _load(self):
        if self._model is None:
            import torch
            from transformers import AutoModelForSequenceClassification, AutoTokenizer
            torch.set_num_threads(max(1, os.cpu_count() or 1))
            self._tok = AutoTokenizer.from_pretrained(self.source)
            self._model = AutoModelForSequenceClassification.from_pretrained(self.source).eval()

    def predict_proba(self, texts, batch=16):
        import torch
        self._load()
        out = []
        for i in range(0, len(texts), batch):
            enc = self._tok(list(texts[i:i + batch]), truncation=True, max_length=self.max_len,
                            padding=True, return_tensors='pt')
            with torch.no_grad():
                out.append(torch.softmax(self._model(**enc).logits, -1)[:, 1].numpy())
        return np.concatenate(out)

    def tokens_used(self, text):
        """How many words fit in the model's window (it only reads the first max_len tokens)."""
        self._load()
        ids = self._tok(text, truncation=False)['input_ids']
        return len(ids), self.max_len


class CharCNNDetector(Detector):
    """Track B: character-level CNN trained from zero (no pretrained model, about 288K parameters, 1 MB).
    Same network as scratch_model.py in the Track B repository."""
    track = 'Track B'
    family = 'Character-level CNN'

    def __init__(self, path):
        import torch
        import torch.nn as nn
        import torch.nn.functional as F

        class CNN(nn.Module):
            def __init__(s, V, E=64, C=128):
                super().__init__(); s.emb = nn.Embedding(V, E, padding_idx=0)
                s.convs = nn.ModuleList([nn.Conv1d(E, C, k, padding=k // 2) for k in (3, 5, 7)])
                s.conv2 = nn.ModuleList([nn.Conv1d(C, C, 3, padding=1) for _ in range(3)])
                s.drop = nn.Dropout(0.3); s.out = nn.Linear(6 * C, 2)

            def forward(s, x):
                m = (x > 0).unsqueeze(1).float(); h = s.emb(x).transpose(1, 2); feats = []
                for c1, c2 in zip(s.convs, s.conv2):
                    z = F.relu(c2(F.max_pool1d(F.relu(c1(h)), 2)))
                    mm = F.max_pool1d(m, 2)[:, :, :z.shape[2]]
                    feats += [(z * mm).sum(2) / mm.sum(2).clamp(min=1), (z - (1 - mm) * 1e4).max(2).values]
                return s.out(s.drop(torch.cat(feats, 1)))

        ck = torch.load(path, map_location='cpu', weights_only=False)
        self.vocab, self.L = ck['vocab'], int(ck['L'])
        self.model = CNN(len(self.vocab) + 2, ck.get('emb', 64), ck.get('channels', 128))
        self.model.load_state_dict(ck['state']); self.model.eval()
        meta = _read_json(Path(path).with_suffix('.json'))
        self.key = meta.get('key', Path(path).stem)
        self.name = meta.get('name', 'Char-CNN (1 MB, no pretraining)')
        self.order = meta.get('order', 40)
        self.note = meta.get('note', ck.get('note', ''))

    def predict_proba(self, texts, batch=64):
        import torch
        out = []
        for i in range(0, len(texts), batch):
            chunk = list(texts[i:i + batch])
            X = torch.zeros((len(chunk), self.L), dtype=torch.long)
            for j, t in enumerate(chunk):
                ids = [self.vocab.get(c, 1) for c in str(t)[:self.L]]
                if ids:
                    X[j, :len(ids)] = torch.tensor(ids)
            with torch.no_grad():
                out.append(torch.softmax(self.model(X), 1)[:, 1].numpy())
        return np.concatenate(out) if out else np.zeros(0)


class ContrastiveDetector(TransformerDetector):
    """Track B: BanglaBERT trained with contrastive loss and paraphrase hard cases.
    Folder = encoder (save_pretrained) + tokenizer + classifier_head.pt + detector_config.json; mean pooling."""

    def __init__(self, source, meta):
        cfg = _read_json(Path(source) / 'detector_config.json')
        meta = {'name': 'Contrastive BanglaBERT + paraphrase training', 'family': 'Transformer', 'order': 25,
                'max_len': cfg.get('max_length', 256), 'track': 'Track B', **meta}
        super().__init__(source, meta)

    def _load(self):
        if self._model is None:
            import torch
            import torch.nn as nn
            from transformers import AutoModel, AutoTokenizer
            torch.set_num_threads(max(1, os.cpu_count() or 1))
            self._tok = AutoTokenizer.from_pretrained(self.source)
            self._enc = AutoModel.from_pretrained(self.source).eval()
            head = nn.Linear(self._enc.config.hidden_size, 2)
            head.load_state_dict(torch.load(Path(self.source) / 'classifier_head.pt', map_location='cpu'))
            self._head = head.eval()
            self._model = self._enc

    def predict_proba(self, texts, batch=16):
        import torch
        self._load()
        out = []
        for i in range(0, len(texts), batch):
            enc = self._tok(list(texts[i:i + batch]), truncation=True, max_length=self.max_len,
                            padding=True, return_tensors='pt')
            with torch.no_grad():
                h = self._enc(**enc).last_hidden_state
                m = enc['attention_mask'].unsqueeze(-1).float()
                e = (h * m).sum(1) / m.sum(1).clamp(min=1)
                out.append(torch.softmax(self._head(e), -1)[:, 1].numpy())
        return np.concatenate(out)


def _read_json(p):
    try:
        return json.loads(Path(p).read_text(encoding='utf-8'))
    except Exception:
        return {}


def load_detectors():
    """Find every model in models/ (+ Track B). Returns (detectors, problems)."""
    found, problems = [], []
    for p in sorted(MODELS_DIR.glob('*.joblib')):
        try:
            found.append(ClassicDetector(p))
        except Exception as e:
            problems.append(f'{p.name}: {e}')
    for p in sorted(MODELS_DIR.glob('*.pt')):
        try:
            found.append(CharCNNDetector(p))
        except Exception as e:
            problems.append(f'{p.name}: {e}')
    for d in sorted(x for x in MODELS_DIR.iterdir() if x.is_dir() and (x / 'config.json').exists()):
        meta = _read_json(d / 'demo_meta.json')
        if (d / 'detector_config.json').exists():
            found.append(ContrastiveDetector(str(d), meta))
        else:
            found.append(TransformerDetector(str(d), meta))
    for meta in _read_json(MODELS_DIR / 'hub_models.json').get('models', []):
        if meta.get('repo'):
            found.append(TransformerDetector(meta['repo'], meta))
    try:
        from trackb import TrackBDetector
        tb = TrackBDetector()
        if tb.available():
            found.append(tb)
    except Exception as e:
        problems.append(f'Track B: {e}')
    good = [d for d in found if d.available()]
    problems += [f'{d.name}: {d.error}' for d in found if not d.available()]
    return sorted(good, key=lambda d: (d.order, d.name)), problems
