"""Text cleaning used by every detector.

Pasted text goes through the same steps as the training data:
  1. the cleaning rules of BanglaRAiDAR_build_dataset_v4.ipynb (cell 5), and
  2. the csebuetnlp (BUET) normalizer + whitespace collapse, as in BanglaRAiDAR_trackA_v4.ipynb.
If the normalizer is not installed, step 2 is skipped and the app says so.
"""
import re
import unicodedata

try:
    from normalizer import normalize as _buet_normalize
    BUET_AVAILABLE = True
except Exception:  # pragma: no cover - depends on the environment
    _buet_normalize = None
    BUET_AVAILABLE = False

BYLINE = re.compile(r'^\s*ইত্তেফাক\s*/.*$', re.M)
READMORE = re.compile(r'^\s*(আরও|আরো)\s*পড়ুন.*$', re.M)
READMORE_INLINE = re.compile(r'(আরও|আরো)[\s ]*পড়ুন\s*[:ঃ–-]*[^।]*')
GNEWS = re.compile(r'\S*দৈনিক ইত্তেফাকের সর্বশেষ খবর পেতে Google News অনুসরণ করুন')
CITE = re.compile(r'\[\s*(?:cite\s*:?|note|টীকা|ওয়েব)?\s*[০-৯0-9]+(?:\s*[,-]\s*[০-৯0-9]+)*\s*\]', re.I)
WIKI_TAG = re.compile(r'\[[^\]\[]{0,30}প্রয়োজন\]|\[email\s*protected\]')
HTML = re.compile(r'<[^>]+>')
URL = re.compile(r'https?://\S+|www\.\S+')
INVISIBLE = re.compile('[​‌‍⁠﻿­]')
QUOTES = str.maketrans({c: '"' for c in '‘’‚‛′“”„″\'`'})
SPACE_BEFORE_PUNCT = re.compile(r'\s+([,।;:!?)\]}])')
BANGLA_CHAR = re.compile(r'[ঀ-৿]')
LATIN_CHAR = re.compile(r'[A-Za-z]')


def clean(text: str) -> str:
    s = unicodedata.normalize('NFC', str(text))
    s = HTML.sub(' ', s)
    s = URL.sub(' ', s)
    s = BYLINE.sub(' ', s)
    s = READMORE.sub(' ', s)
    s = READMORE_INLINE.sub(' ', s)
    s = GNEWS.sub(' ', s)
    s = CITE.sub(' ', s)
    s = WIKI_TAG.sub(' ', s)
    s = INVISIBLE.sub('', s)
    s = s.replace(' ', ' ')
    s = s.translate(QUOTES)
    s = re.sub(r'\s+', ' ', s).strip()
    s = SPACE_BEFORE_PUNCT.sub(r'\1', s)
    if BUET_AVAILABLE:
        s = re.sub(r'\s+', ' ', _buet_normalize(s)).strip()
    return s


def text_stats(text: str) -> dict:
    """Word count and script mix, used for the warnings shown next to a prediction."""
    words = text.split()
    letters = len(BANGLA_CHAR.findall(text)) + len(LATIN_CHAR.findall(text))
    latin = len(LATIN_CHAR.findall(text)) / letters if letters else 0.0
    return {'words': len(words), 'latin_share': latin, 'has_bangla': bool(BANGLA_CHAR.search(text))}
