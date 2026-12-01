"""Train the classical Track A models for the demo and save them to models/.

Same features and settings as BanglaRAiDAR_trackA_v4.ipynb (char_wb 1-3 TF-IDF, 50k features), but
trained once on the whole `main` subset of bangla_clean_v4.csv (no held-out generator), because a demo
should use all the data. A few texts are kept out of training (with their near-duplicates) and saved
to examples.json, so the example buttons in the app are texts the models have never seen.

Runs on CPU in a few minutes (Colab or any PC):
    python tools/train_classic.py --data bangla_clean_v4.csv            # LR only
    python tools/train_classic.py --data bangla_clean_v4.csv --all      # + NB, SVM, RF
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from preprocess import BUET_AVAILABLE, clean  # noqa: E402

SEED = 42
MODELS = {
    'lr_tfidf': ('LR + TF-IDF', 1, lambda: LogisticRegression(max_iter=1000, class_weight='balanced')),
    'nb_tfidf': ('Naive Bayes + TF-IDF', 2, lambda: MultinomialNB(alpha=0.1)),
    'svm_tfidf': ('Linear SVM + TF-IDF', 3, lambda: CalibratedClassifierCV(LinearSVC(C=0.5, class_weight='balanced'), cv=3)),
    'rf_tfidf': ('Random Forest + TF-IDF', 4, lambda: RandomForestClassifier(
        n_estimators=300, max_features='sqrt', min_samples_leaf=2, class_weight='balanced_subsample',
        n_jobs=-1, random_state=SEED)),
}
# example texts for the app: (subset, label, source_file or generator, title)
EXAMPLE_SPECS = [
    ('main', 0, 'data_v2.csv (Prothom Alo)', 'Human news (Prothom Alo)'),
    ('main', 0, 'Bangla_AI_HUMAN_Text_For_Classification.xlsx', 'Human text (Bangla_AI_HUMAN)'),
    ('main', 1, 'Gemini', 'AI text (Gemini)'),
    ('main', 1, 'DeepSeek', 'AI text (DeepSeek)'),
    ('main', 1, 'ChatGPT', 'AI text (ChatGPT)'),
    ('paraphrase', 1, 'ChatGPT', 'Hard case: ChatGPT paraphrase of a human text'),
]


def pick_examples(df):
    rng = np.random.RandomState(SEED)
    rows = []
    for subset, label, src, title in EXAMPLE_SPECS:
        d = df[(df.subset == subset) & (df.label == label) & df.word_count.between(110, 200)]
        d = d[(d.source_file == src) | (d.generator == src)]
        if len(d):
            r = d.iloc[rng.randint(len(d))]
            rows.append({'title': title, 'label': 'AI' if label else 'Human', 'generator': r.generator,
                         'source_file': r.source_file, 'raw_id': int(r.raw_id), 'text': r.text})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', default='bangla_clean_v4.csv')
    ap.add_argument('--all', action='store_true', help='also train NB, SVM and RF')
    ap.add_argument('--out', default=str(ROOT / 'models'))
    a = ap.parse_args()

    df = pd.read_csv(a.data)
    df['text'] = df.text.astype(str).map(clean)
    df['word_count'] = df.text.str.split().str.len()
    examples = pick_examples(df)
    ex_ids = {e['raw_id'] for e in examples}

    main_ = df[df.subset == 'main']
    # drop the examples and anything that is a near-copy of one (word TF-IDF cosine >= 0.8, as in the thesis splits)
    wv = TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=200000, sublinear_tf=True).fit(df.text)
    ex_vec = wv.transform([e['text'] for e in examples])
    sim = (wv.transform(main_.text) @ ex_vec.T).toarray().max(axis=1)
    train = main_[(sim < 0.80) & ~main_.raw_id.isin(ex_ids)]
    print(f'BUET normalizer: {BUET_AVAILABLE} | main rows: {len(main_)} | training rows: {len(train)} '
          f'(human {int((train.label == 0).sum())}, AI {int((train.label == 1).sum())}) | examples kept out: {len(examples)}')

    vec = TfidfVectorizer(analyzer='char_wb', ngram_range=(1, 3), min_df=2, max_features=50000)
    X = vec.fit_transform(train.text)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    keys = list(MODELS) if a.all else ['lr_tfidf']
    for k in keys:
        name, order, make = MODELS[k]
        clf = make().fit(X, train.label)
        meta = dict(key=k, name=name, family='Classical ML (lightweight)', order=order, n_train=len(train),
                    trained_on='bangla_clean_v4.csv, subset=main, all generators (examples held out)',
                    buet_normalizer=BUET_AVAILABLE, sklearn=sklearn.__version__,
                    date=dt.date.today().isoformat(), features='char_wb 1-3 TF-IDF, 50k')
        joblib.dump({'vectorizer': vec, 'classifier': clf, 'meta': meta}, out / f'{k}.joblib', compress=3)
        print('saved', out / f'{k}.joblib', f'{(out / f"{k}.joblib").stat().st_size / 1e6:.1f} MB')

    (ROOT / 'examples.json').write_text(json.dumps(examples, ensure_ascii=False, indent=1), encoding='utf-8')
    print('saved examples.json:', [e['title'] for e in examples])


if __name__ == '__main__':
    main()
