"""Reading uploaded documents (TXT, DOCX, PDF) and cutting them into passages.

Bangla PDFs often give damaged text when extracted (vowel signs moved or lost, spaces missing, or old
Bijoy/ANSI fonts). We therefore try several extractors, repair missing spaces with a word list taken from
the training data, and measure the quality of every candidate as the share of Bangla words that are
real words ("vocabulary coverage"). The best candidate is used; if even that one is poor, the app says
so instead of scoring garbage.
"""
import gzip
import math
import re
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / 'assets'
BN_WORD = re.compile(r'[ঀ-৿]+')
SENT_END = re.compile(r'(?<=[।?!])\s+')
LATIN1_BIJOY = re.compile(r'[\u0080-ÿ‘-›]')   # typical of legacy Bijoy (ANSI) text

MIN_CHUNK, TARGET_CHUNK, MAX_CHUNK = 80, 180, 300       # words per scored passage
GOOD_COVERAGE, POOR_COVERAGE = 0.80, 0.60


def _load_vocab():
    try:
        rows = gzip.decompress((ASSETS / 'bn_vocab.tsv.gz').read_bytes()).decode('utf-8').split('\n')
        counts = {w: int(n) for w, n in (r.split('\t') for r in rows if '\t' in r)}
    except Exception:
        counts = {}
    total = sum(counts.values()) or 1
    return {w: -math.log(n / total) for w, n in counts.items()}, max((len(w) for w in counts), default=1)


COST, MAXLEN = _load_vocab()


def coverage(text):
    words = BN_WORD.findall(text)
    if not words or not COST:
        return 0.0
    return sum(w in COST for w in words) / len(words)


def _segment(token):
    """Split a run of Bangla letters that lost its spaces into the most likely words (unigram Viterbi)."""
    n = len(token)
    best = [0.0] + [math.inf] * n
    back = [0] * (n + 1)
    for i in range(1, n + 1):
        for j in range(max(0, i - MAXLEN), i):
            w = token[j:i]
            c = COST.get(w, 25.0 + 3.0 * len(w))       # unknown pieces are expensive
            if best[j] + c < best[i]:
                best[i], back[i] = best[j] + c, j
    out, i = [], n
    while i > 0:
        out.append(token[back[i]:i])
        i = back[i]
    return ' '.join(reversed(out))


def repair_spaces(text):
    def fix(m):
        t = m.group(0)
        return t if t in COST or len(t) < 8 else _segment(t)
    return BN_WORD.sub(fix, text)


# ------------------------------------------------------------------ readers
def _read_txt(path):
    raw = Path(path).read_bytes()
    for enc in ('utf-8-sig', 'utf-16', 'cp1252'):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode('utf-8', errors='replace')


def _read_docx(path):
    import docx
    d = docx.Document(path)
    parts = [p.text for p in d.paragraphs]
    for table in d.tables:
        for row in table.rows:
            parts.append(' '.join(c.text for c in row.cells))
    return '\n\n'.join(p for p in parts if p.strip())


def _pdf_candidates(path):
    cands = []
    try:
        import pymupdf
        doc = pymupdf.open(path)
        blocks = [b[4] for page in doc for b in page.get_text('blocks') if b[6] == 0]
        cands.append(('PyMuPDF', '\n\n'.join(re.sub(r'\s*\n\s*', ' ', b).strip() for b in blocks)))
    except Exception:
        pass
    try:
        import pypdf
        cands.append(('pypdf', '\n\n'.join(p.extract_text() or '' for p in pypdf.PdfReader(path).pages)))
    except Exception:
        pass
    return cands


def read_document(path):
    """Returns (text, info). info: method, coverage, quality ('good' | 'fair' | 'poor'), message key."""
    ext = Path(path).suffix.lower()
    if ext == '.txt':
        cands = [('text file', _read_txt(path))]
    elif ext == '.docx':
        cands = [('Word document', _read_docx(path))]
    elif ext == '.pdf':
        cands = []
        for name, t in _pdf_candidates(path):
            cands += [(name, t), (name + ' + space repair', repair_spaces(t))]
    else:
        raise ValueError('unsupported')
    cands = [(n, t) for n, t in cands if t and t.strip()]
    if not cands:
        return '', dict(method='', coverage=0.0, quality='empty')
    name, text = max(cands, key=lambda c: coverage(c[1]))
    cov = coverage(text)
    quality = 'good' if cov >= GOOD_COVERAGE else 'fair' if cov >= POOR_COVERAGE else 'poor'
    bijoy = len(LATIN1_BIJOY.findall(text)) > 50 and len(BN_WORD.findall(text)) < 20
    return text, dict(method=name, coverage=cov, quality='bijoy' if bijoy else quality)


# ------------------------------------------------------------------ passages
def _words(s):
    return len(s.split())


def split_passages(text):
    """Paragraphs of about 80-300 words: short paragraphs (headings, captions) are joined to the next one,
    long ones are cut at sentence ends. Returns a list of strings."""
    paras = [re.sub(r'\s+', ' ', p).strip() for p in re.split(r'\n\s*\n|\r\n\s*\r\n', text)]
    paras = [p for p in paras if p]
    if len(paras) == 1 and '\n' in text:                    # single newlines only: treat them as paragraph ends
        paras = [re.sub(r'\s+', ' ', p).strip() for p in text.split('\n') if p.strip()]
    pieces = []
    for p in paras:
        if _words(p) <= MAX_CHUNK:
            pieces.append(p)
            continue
        cur = ''
        for s in SENT_END.split(p):
            if cur and _words(cur) + _words(s) > TARGET_CHUNK:
                pieces.append(cur)
                cur = s
            else:
                cur = f'{cur} {s}'.strip()
        if cur:
            pieces.append(cur)
    out = []
    for p in pieces:
        if out and _words(out[-1]) < MIN_CHUNK:
            out[-1] = f'{out[-1]} {p}'
        else:
            out.append(p)
    if len(out) > 1 and _words(out[-1]) < MIN_CHUNK // 2:   # a tiny tail joins the previous passage
        tail = out.pop()
        out[-1] = f'{out[-1]} {tail}'
    return out
