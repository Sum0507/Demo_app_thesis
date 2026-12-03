# results/
* `results_v4.csv` + `figs/`: Track A, from results_bundle_v4.zip.
* `trackb_reported.json`: Track B numbers from the Track B team's v4 run summary (fields: macro_f1 = normal test, para_f1 and para_ai_caught = paraphrase set, ChatGPT-held-out fold). Shown in "Track A vs Track B" until `trackb_results_v4.csv` exists.
* `trackb_results_v4.csv` (optional): Track B evaluated on the v4 folds and paraphrase set, same columns as results_v4.csv
  (fold, model, cond, seed, split, macro_f1, roc_auc, ...). When this file exists it replaces the reported numbers and the
  page also shows the difference row.
