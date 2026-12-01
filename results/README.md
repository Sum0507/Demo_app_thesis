# results/
* `results_v4.csv` + `figs/`: Track A, from results_bundle_v4.zip.
* `trackb_reported.json`: Track B numbers as reported by the Track B team (earlier dataset). Shown in "Track A vs Track B".
* `trackb_results_v4.csv` (optional): Track B evaluated on the v4 folds and paraphrase set, same columns as results_v4.csv
  (fold, model, cond, seed, split, macro_f1, roc_auc, ...). When this file exists it replaces the reported numbers and the
  page also shows the difference row.
