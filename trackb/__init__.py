"""Slot for the rewrite check (RAiDAR), as planned in the pre-defence report.

Status: EMPTY. The app shows "Rewrite check (RAiDAR): in development" until `ENABLED = True` below and
`predict_proba` is filled in. Nothing else in the app has to change: once enabled, it appears in the model list
and in the detector agreement table. (The other Track B detectors, the char-CNN and the contrastive BanglaBERT,
are loaded from models/, see detectors.py.)

The planned method (pre-defence report, Phase 2):
  1. Gemini and ChatGPT each rewrite the text with a fixed prompt,
  2. normalized Levenshtein distance d / max(|s|, |t|) between original and rewrite, at character, word or
     grapheme-cluster level (the regex module, pattern backslash-X),
  3. threshold tau = median distance on held-out human texts; d < tau -> AI.
If the LLM is called through an API, put the key in the Space's secrets (Settings -> Variables and
secrets), e.g. GEMINI_API_KEY, and read it with os.environ - never write a key in this file.
"""
import json
import os
from pathlib import Path

import numpy as np

ENABLED = False
HERE = Path(__file__).resolve().parent
CONFIG = HERE / 'config.json'      # saved by the Track B notebook: prompt, LLM name, threshold, ...


class TrackBDetector:
    key = 'trackb'
    name = 'Rewrite check (RAiDAR)'
    track = 'Track B'
    family = 'Rewrite-based'
    order = 5
    note = ''
    error = 'Track B not plugged in yet'

    def __init__(self):
        self.cfg = json.loads(CONFIG.read_text(encoding='utf-8')) if CONFIG.exists() else {}

    def available(self):
        return ENABLED

    def rewrite(self, text):
        """TODO (Track B): call the LLM with the Track B prompt and return its rewrite."""
        raise NotImplementedError

    def similarity(self, original, rewritten):
        """TODO (Track B): the similarity measure used in the thesis."""
        raise NotImplementedError

    def predict_proba(self, texts):
        """TODO (Track B): P(AI) for each text, e.g. from similarity with the saved threshold."""
        raise NotImplementedError

    def details(self, text):
        """Optional: extra things to show for one text (the rewrite, the similarity score, ...)."""
        return {}

    def explain(self, text, num_samples=0):
        return []
