# models/

The app picks up everything in this folder automatically. Nothing in app.py has to change.

| What | How it gets here |
|---|---|
| `lr_tfidf.joblib`, `nb_tfidf.joblib`, `svm_tfidf.joblib`, `rf_tfidf.joblib` | `python tools/train_classic.py --data bangla_clean_v4.csv --all` (CPU, about 1 minute) |
| a transformer folder, e.g. `banglabert/` (has `config.json`, `model.safetensors`, tokenizer files) | the folder written by `save_pretrained` in the Track A notebook (`MyDrive/BanglaRAiDAR/model_lime`) |
| `charcnn_trackb.pt` (+ `charcnn_trackb.json` for its name) | Track B char-CNN, `interface/banglaraidar_scratch_v2.pt` from the Lightweight-Detector repo |
| a Track B folder with `detector_config.json` + `classifier_head.pt` (e.g. `banglaraidar-detector/`) | the contrastive BanglaBERT saved by `train_final.py` (Kaggle output). Drop the whole folder here. |
| `hub_models.json` | only if a transformer is kept in a Hugging Face model repo instead of here (see `publish_demo.ipynb`) |

Optional `demo_meta.json` inside a transformer folder sets its display name:
```json
{"name": "BanglaBERT (full fine-tune)", "family": "Transformer", "order": 20, "max_len": 256}
```
Example `hub_models.json`:
```json
{"models": [{"repo": "<your-hf-username>/banglaraidar-banglabert", "name": "BanglaBERT (full fine-tune)", "order": 20, "max_len": 256}]}
```
