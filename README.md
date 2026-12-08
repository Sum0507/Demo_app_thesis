---
title: Paraphrase-Robust Bangla AI-Text Detection
emoji: 🔎
colorFrom: blue
colorTo: indigo
sdk: gradio
sdk_version: 6.32.0
python_version: "3.12"
app_file: app.py
pinned: false
short_description: Detect AI-generated Bangla text
---

# Paraphrase-Robust Detection of AI-Generated Bangla Text: demo

Paste Bangla text or upload a PDF, Word or text file. The document is split into passages, every passage is
scored by the thesis detectors, and the result is shown as a report (with a downloadable PDF), in English or Bangla.

## How the pieces fit

```
app.py            the page layout + what happens when you press Analyze (edit SITE at the top for names/university)
ui.py             the look: colours, fonts, and the HTML for the result card, report, tables and evidence view
i18n.py           every piece of interface text in English and Bangla (fix wording here)
pages.py          the Method, Results and About pages (English and Bangla)
docio.py          reads PDF / DOCX / TXT, repairs Bangla PDF text, splits documents into passages
report.py         the downloadable PDF report
assets/           Hind Siliguri font (for the PDF) and the Bangla word list used to check PDF text quality
packages.txt      system libraries Hugging Face installs for the PDF report
detectors.py      the backend: finds the saved models and asks each one for P(AI)
preprocess.py     the same cleaning as the training data (v4 rules + BUET normalizer)
models/           the trained files from Track A (put new ones here, they are picked up automatically)
trackb/           the slot for Track B (rewrite-based detector), switched off until filled in
results/          results_v4.csv + figs/*.png from the Track A notebook -> "Thesis results" tab
examples.json     example texts that were kept out of training
tools/            train_classic.py (makes the classical models), publish_demo.ipynb (puts it online)
```

The app never trains anything. It loads the saved models once and only predicts, so it runs on a free CPU.

## Run it on your own computer

Needs Python 3.11 and Git. On Windows (VS Code terminal, Command Prompt):
```
py -3.11 -m venv venv
venv\Scripts\activate
pip install gradio==6.32.0 -r requirements.txt
python app.py            # then open http://127.0.0.1:7860
```
On Mac/Linux use `python3.11 -m venv venv` and `source venv/bin/activate`.

## Status

| Part | State |
|---|---|
| Classical Track A models (LR, NB, SVM, RF on char TF-IDF) | in `models/`, trained on the v4 `main` subset |
| BanglaBERT (full fine-tune) | slot ready; add the `model_lime` folder from Drive or a Hugging Face model repo |
| Track B | slot ready in `trackb/`, shown as "coming soon" |
| Thesis results tab | fills itself once `results/results_v4.csv` is added |
