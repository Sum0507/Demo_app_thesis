"""The research pages (Method, Results, About) in English and Bangla."""
import pandas as pd

import ui
from i18n import num

E = ui.E

STEPS = {
 'en': [('Read', 'Text is pasted, or taken from a PDF, Word or text file. Damaged PDF text is detected and repaired where possible.'),
        ('Clean and split', 'The same cleaning rules as the training data, then passages of about 80 to 300 words.'),
        ('Detect', 'Track A classifiers and the Track B detectors score every passage.'),
        ('Explain', 'A report with the share of AI-like text, and word-level evidence for each passage.')],
 'bn': [('পড়া', 'লেখা পেস্ট করা হয়, অথবা PDF, Word বা টেক্সট ফাইল থেকে নেওয়া হয়। PDF-এর ভাঙা লেখা শনাক্ত করে যতটা সম্ভব ঠিক করা হয়।'),
        ('পরিষ্কার ও ভাগ', 'প্রশিক্ষণের ডেটার একই নিয়মে পরিষ্কার করে প্রায় ৮০ থেকে ৩০০ শব্দের অংশে ভাগ করা হয়।'),
        ('শনাক্ত', 'ট্র্যাক এ-র ক্লাসিফায়ার ও ট্র্যাক বি-র ডিটেক্টর প্রতিটি অংশকে স্কোর দেয়।'),
        ('ব্যাখ্যা', 'এআই-সদৃশ লেখার অনুপাতসহ একটি রিপোর্ট, এবং প্রতিটি অংশের শব্দভিত্তিক প্রমাণ।')],
}

TXT = {
 'en': dict(
  how='How it works', how_lede='Every text goes through the same four steps. The detectors only predict; nothing you submit is used for training.',
  step='STEP', live='Live', dev='In development',
  ta_t='Track A: trained classifiers', ta_p='Lightweight classical models on character n-gram TF-IDF features, which run in milliseconds on a CPU, and fine-tuned Bangla and multilingual transformers.',
  tb_t='Track B: paraphrase-aware detectors', tb_p='Built for the weak spot Track A found: AI paraphrases of human writing. <b>(1)</b> BanglaBERT trained with a contrastive objective (AI texts pulled into one group, human texts into another, across generators) plus 2,576 hard cases: human texts reworded by BanglaT5, back-translation and Gemini, labelled as AI. <b>(2)</b> A character-level CNN trained from zero, with no pretrained model (about 288K parameters, 1 MB), that runs on any CPU.',
  rw_t='Rewrite check (RAiDAR)', rw_p='A language model rewrites the text; AI-generated text tends to change less. Edit distance at character, word and grapheme-cluster level, with two rewriters (Gemini, ChatGPT) and a threshold set on human texts.',
  det='Detectors in this demo', data='Data',
  data_p='14,114 Bangla texts after cleaning: a main set of 12,180 (5,473 human-written, 6,707 AI-generated) and a separate set of 1,934 AI paraphrases of human texts, used only for testing. AI texts come from Gemini, ChatGPT, DeepSeek, Grok, Claude, Kimi, GLM, Qwen and Copilot. Human texts are mainly news writing.',
  ev='Evaluation',
  ev_l=['<b>Leave-one-generator-out:</b> each model is tested on texts from a generator it never saw in training (Gemini, ChatGPT, DeepSeek, Grok-4 Fast, others).',
        '<b>No near-duplicate leakage:</b> texts with TF-IDF cosine similarity of 0.80 or more are kept on the same side of every split.',
        '<b>Shortcut controls:</b> runs with digits, punctuation and newspaper names masked, and with length-matched classes.',
        '<b>Reported:</b> accuracy, macro-F1, ROC-AUC, PR-AUC, true-positive rate at 5% false-positive rate, bootstrap confidence intervals.'],
  demo_note='Live models: the four lightweight models were retrained on the whole v4 main set; BanglaBERT is the model with Grok-4 Fast held out; the Track B models were trained by the Track B team on their data. Their behaviour can differ slightly from the per-fold numbers on the Results page.',
  res='Results', res_empty='The evaluation results will be published here once the final runs are complete.',
  res_lede='Mean over the five held-out generators, original (unmasked) text. Bold marks the best value in each column.',
  res_fold='Macro-F1 by held-out generator', model='Model',
  cmp='Track A vs Track B', cmp_lede='The best trained classifiers of Track A against the Track B detectors. <b>Paraphrase AUC</b> measures how well a detector separates human articles from ChatGPT rewrites of them, a set no model was trained on (0.5 = chance).',
  c_track='Track', c_data='Data', c_f1='Macro-F1 (unseen AI)', c_auc='ROC-AUC (unseen AI)', c_para='Paraphrase AUC',
  c_best='best overall', c_light='best lightweight', c_diff='Difference (Track B best − Track A best)',
  d_v4='v4 folds (14,114 texts)', d_old='earlier set (14,133 texts)', na='not reported',
  cmp_note_rep='Track B numbers are as reported by the Track B team on the earlier 14,133-text dataset, not on the v4 folds above, so the difference is not yet a fair comparison. Track B has not reported a paraphrase result yet. Once Track B is evaluated on the same folds, this table updates on its own.',
  cmp_note_v4='Both tracks are evaluated on the same v4 folds and paraphrase set.',
  about='About',
  about_p='BanglaRAiDAR is an undergraduate thesis project on detecting AI-generated Bangla text with lightweight methods. Track A evaluates trained classifiers, from lightweight TF-IDF models to fine-tuned transformers, under an evaluation designed to avoid data leakage and shortcut features. Track B proposes paraphrase-aware detectors for the case where Track A fails: AI rewrites of human writing.',
  people=[('authors', 'Authors'), ('supervisor', 'Supervisor'), ('institution', 'Institution'), ('contact', 'Contact'), ('code_url', 'Code')],
  resp='Use it responsibly',
  resp_l=['A detector gives probabilistic evidence, not proof. Do not use it as the only basis for decisions about a person.',
          'Short texts (under about 100 words) are much less reliable.',
          'Human training texts are mainly news writing. Academic papers, essays, fiction or social media posts may be judged less accurately.',
          'AI paraphrases of human writing are hard for every detector. The <i>Hard</i> sample shows this.',
          'Many Bangla PDFs lose text quality when read by software. When that happens the app says so; Word or text files are more reliable.',
          'Uploaded files are deleted as soon as their text is read. The text stays in memory only while your page is open, downloadable reports are deleted after 30 minutes, and nothing is used for training.'],
  cite='Cite'),
 'bn': dict(
  how='কীভাবে কাজ করে', how_lede='প্রতিটি লেখা একই চারটি ধাপের মধ্য দিয়ে যায়। ডিটেক্টরগুলো শুধু অনুমান করে; আপনার দেওয়া কোনো লেখা প্রশিক্ষণে ব্যবহৃত হয় না।',
  step='ধাপ', live='চালু', dev='তৈরি হচ্ছে',
  ta_t='ট্র্যাক এ: প্রশিক্ষিত ক্লাসিফায়ার', ta_p='ক্যারেক্টার এন-গ্রাম TF-IDF বৈশিষ্ট্যের ওপর হালকা ক্লাসিক্যাল মডেল, যা সিপিইউতে মিলিসেকেন্ডে চলে, এবং ফাইন-টিউন করা বাংলা ও বহুভাষিক ট্রান্সফরমার।',
  tb_t='ট্র্যাক বি: প্যারাফ্রেজ-সচেতন ডিটেক্টর', tb_p='ট্র্যাক এ-তে পাওয়া দুর্বলতার জন্য তৈরি: মানুষের লেখার এআই প্যারাফ্রেজ। <b>(১)</b> কনট্রাস্টিভ লক্ষ্যে প্রশিক্ষিত BanglaBERT (বিভিন্ন জেনারেটরের এআই লেখা এক দলে, মানুষের লেখা আরেক দলে), সঙ্গে ২,৫৭৬টি কঠিন উদাহরণ: BanglaT5, ব্যাক-ট্রান্সলেশন ও Gemini দিয়ে নতুন করে লেখা মানুষের লেখা, যেগুলোকে এআই হিসেবে চিহ্নিত করা হয়েছে। <b>(২)</b> কোনো প্রি-ট্রেইনড মডেল ছাড়া শূন্য থেকে প্রশিক্ষিত একটি ক্যারেক্টার-লেভেল CNN (প্রায় ২,৮৮,০০০ প্যারামিটার, ১ MB), যা যেকোনো সিপিইউতে চলে।',
  rw_t='রিরাইট যাচাই (RAiDAR)', rw_p='একটি ভাষা মডেল লেখাটি নতুন করে লেখে; এআই-লিখিত লেখা সাধারণত কম বদলায়। ক্যারেক্টার, শব্দ ও গ্রাফিম-ক্লাস্টার স্তরে এডিট ডিসটেন্স, দুটি রিরাইটার (Gemini, ChatGPT), এবং মানুষের লেখা থেকে নির্ধারিত সীমা।',
  det='এই ডেমোর ডিটেক্টর', data='ডেটা',
  data_p='পরিষ্কারের পর ১৪,১১৪টি বাংলা লেখা: ১২,১৮০টির মূল সেট (৫,৪৭৩টি মানুষের লেখা, ৬,৭০৭টি এআই-লিখিত) এবং মানুষের লেখার ১,৯৩৪টি এআই প্যারাফ্রেজের আলাদা সেট, যা শুধু পরীক্ষায় ব্যবহৃত। এআই লেখাগুলো Gemini, ChatGPT, DeepSeek, Grok, Claude, Kimi, GLM, Qwen ও Copilot থেকে নেওয়া। মানুষের লেখাগুলো মূলত সংবাদ।',
  ev='মূল্যায়ন',
  ev_l=['<b>লিভ-ওয়ান-জেনারেটর-আউট:</b> প্রতিটি মডেলকে এমন জেনারেটরের লেখায় পরীক্ষা করা হয়, যা প্রশিক্ষণে কখনো দেখেনি (Gemini, ChatGPT, DeepSeek, Grok-4 Fast, অন্যান্য)।',
        '<b>প্রায়-অনুরূপ লেখার ফাঁস নেই:</b> TF-IDF কোসাইন সাদৃশ্য ০.৮০ বা তার বেশি এমন লেখাগুলো প্রতিটি বিভাজনে একই দিকে রাখা হয়।',
        '<b>শর্টকাট নিয়ন্ত্রণ:</b> সংখ্যা, যতিচিহ্ন ও পত্রিকার নাম ঢেকে, এবং দৈর্ঘ্য মিলিয়ে আলাদা পরীক্ষা।',
        '<b>যা মাপা হয়েছে:</b> অ্যাকুরেসি, ম্যাক্রো-F1, ROC-AUC, PR-AUC, ৫% ভুল-পজিটিভ হারে সত্য-পজিটিভ হার, বুটস্ট্র্যাপ কনফিডেন্স ইন্টারভাল।'],
  demo_note='চালু মডেল: চারটি হালকা মডেল পুরো v4 মূল সেটে আবার প্রশিক্ষিত; BanglaBERT হলো Grok-4 Fast বাদ রেখে প্রশিক্ষিত মডেল; ট্র্যাক বি-র মডেলগুলো ট্র্যাক বি দল তাদের ডেটায় প্রশিক্ষণ দিয়েছে। তাই ফলাফল পাতার ফোল্ডভিত্তিক সংখ্যা থেকে আচরণ সামান্য আলাদা হতে পারে।',
  res='ফলাফল', res_empty='চূড়ান্ত পরীক্ষা শেষ হলে মূল্যায়নের ফলাফল এখানে প্রকাশ করা হবে।',
  res_lede='পাঁচটি বাদ-রাখা জেনারেটরের গড়, মূল (অঢাকা) লেখা। প্রতিটি কলামের সেরা মান গাঢ় করে দেখানো।',
  res_fold='বাদ-রাখা জেনারেটর অনুযায়ী ম্যাক্রো-F1', model='মডেল',
  cmp='ট্র্যাক এ বনাম ট্র্যাক বি', cmp_lede='ট্র্যাক এ-র সেরা প্রশিক্ষিত ক্লাসিফায়ার বনাম ট্র্যাক বি-র ডিটেক্টর। <b>প্যারাফ্রেজ AUC</b> মাপে একটি ডিটেক্টর মানুষের লেখা সংবাদ আর ChatGPT দিয়ে সেটির রিরাইট কতটা আলাদা করতে পারে; এই সেটে কোনো মডেল প্রশিক্ষিত নয় (০.৫ = আন্দাজ)।',
  c_track='ট্র্যাক', c_data='ডেটা', c_f1='ম্যাক্রো-F1 (অদেখা এআই)', c_auc='ROC-AUC (অদেখা এআই)', c_para='প্যারাফ্রেজ AUC',
  c_best='সামগ্রিক সেরা', c_light='সেরা হালকা মডেল', c_diff='পার্থক্য (ট্র্যাক বি সেরা − ট্র্যাক এ সেরা)',
  d_v4='v4 ফোল্ড (১৪,১১৪টি লেখা)', d_old='আগের সেট (১৪,১৩৩টি লেখা)', na='রিপোর্ট করা হয়নি',
  cmp_note_rep='ট্র্যাক বি-র সংখ্যাগুলো ট্র্যাক বি দলের রিপোর্ট করা, আগের ১৪,১৩৩টি লেখার ডেটাসেটে, ওপরের v4 ফোল্ডে নয়; তাই পার্থক্যটি এখনো ন্যায্য তুলনা নয়। ট্র্যাক বি এখনো প্যারাফ্রেজ ফলাফল রিপোর্ট করেনি। একই ফোল্ডে ট্র্যাক বি মূল্যায়িত হলে এই টেবিল নিজে থেকেই হালনাগাদ হবে।',
  cmp_note_v4='দুই ট্র্যাকই একই v4 ফোল্ড ও প্যারাফ্রেজ সেটে মূল্যায়িত।',
  about='পরিচিতি',
  about_p='BanglaRAiDAR হালকা পদ্ধতিতে এআই-লিখিত বাংলা লেখা শনাক্ত করার একটি স্নাতক থিসিস প্রকল্প। ডেটা ফাঁস ও শর্টকাট বৈশিষ্ট্য এড়ানোর মতো করে সাজানো মূল্যায়নে ট্র্যাক এ হালকা TF-IDF মডেল থেকে ফাইন-টিউন করা ট্রান্সফরমার পর্যন্ত প্রশিক্ষিত ক্লাসিফায়ার মূল্যায়ন করে। ট্র্যাক বি সেই জায়গার জন্য প্যারাফ্রেজ-সচেতন ডিটেক্টর প্রস্তাব করে যেখানে ট্র্যাক এ ব্যর্থ হয়: মানুষের লেখার এআই রিরাইট।',
  people=[('authors', 'লেখক'), ('supervisor', 'তত্ত্বাবধায়ক'), ('institution', 'প্রতিষ্ঠান'), ('contact', 'যোগাযোগ'), ('code_url', 'কোড')],
  resp='দায়িত্বের সঙ্গে ব্যবহার করুন',
  resp_l=['ডিটেক্টর সম্ভাবনাভিত্তিক প্রমাণ দেয়, নিশ্চিত প্রমাণ নয়। কোনো ব্যক্তির বিষয়ে সিদ্ধান্তের একমাত্র ভিত্তি হিসেবে এটি ব্যবহার করবেন না।',
          'ছোট লেখা (প্রায় ১০০ শব্দের কম) অনেক কম নির্ভরযোগ্য।',
          'প্রশিক্ষণের মানুষের লেখাগুলো মূলত সংবাদ। গবেষণাপত্র, প্রবন্ধ, গল্প বা সামাজিক মাধ্যমের পোস্টের ক্ষেত্রে ফল কম নির্ভুল হতে পারে।',
          'মানুষের লেখার এআই প্যারাফ্রেজ সব ডিটেক্টরের জন্যই কঠিন। <i>কঠিন</i> নমুনাটি তা দেখায়।',
          'অনেক বাংলা PDF সফটওয়্যারে পড়ার সময় লেখার মান হারায়। তেমন হলে অ্যাপটি তা জানায়; Word বা টেক্সট ফাইল বেশি নির্ভরযোগ্য।',
          'আপলোড করা ফাইল তার লেখা পড়ার সঙ্গে সঙ্গে মুছে ফেলা হয়। পেজ খোলা থাকা পর্যন্তই লেখাটি মেমোরিতে থাকে, ডাউনলোডের রিপোর্ট ৩০ মিনিট পর মুছে যায়, এবং কিছুই প্রশিক্ষণে ব্যবহৃত হয় না।'],
  cite='উদ্ধৃতি'),
}


def method_page(lang, detectors, has_track_b, has_rewrite=False):
    x = TXT[lang]
    steps = ''.join(f'<div class="rd-step"><b>{x["step"]} {num(lang, i)}</b><div>{E(h)}</div><p>{E(p)}</p></div>'
                    for i, (h, p) in enumerate(STEPS[lang], 1))
    rows = ''.join(f'<li><b>{E(d.name)}</b> <span class="rd-sub" style="display:inline">({E(ui.trk(lang, d.track))}, '
                   f'{E(ui.fam(lang, d.family))})</span></li>' for d in detectors)
    st = lambda on: f'<span class="rd-status {"on" if on else "off"}">{x["live"] if on else x["dev"]}</span>'
    ev = ''.join(f'<li>{li}</li>' for li in x['ev_l'])
    return f"""<div class="rd-page">
<h2>{x['how']}</h2><p class="rd-lede">{x['how_lede']}</p>
<div class="rd-steps">{steps}</div>
<div class="rd-cards">
 <div class="rd-card2"><h3>{x['ta_t']} <span class="rd-status on">{x['live']}</span></h3><p>{x['ta_p']}</p></div>
 <div class="rd-card2"><h3>{x['tb_t']} {st(has_track_b)}</h3><p>{x['tb_p']}</p></div>
 <div class="rd-card2"><h3>{x['rw_t']} {st(has_rewrite)}</h3><p>{x['rw_p']}</p></div>
</div>
<h2>{x['det']}</h2><ul>{rows}</ul>
<h2>{x['data']}</h2><p>{x['data_p']}</p>
<h2>{x['ev']}</h2><ul>{ev}</ul>
<p class="rd-sub" style="font-size:.85rem">{x['demo_note']}</p>
</div>"""


CLASSIC = ('LR+TF-IDF', 'NB+TF-IDF', 'SVM+TF-IDF', 'RF+TF-IDF')


def _load_results(path):
    """Per-run results in the Track A notebook format; returns (test rows, paraphrase rows) on raw text."""
    r = pd.read_csv(path)
    r = r[~r.model.str.contains('@512', regex=False)]       # 512-token runs exist for the Gemini fold only
    if 'cond' in r:
        r = r[r.cond == 'raw']
    test = r[r.split == 'test'] if 'split' in r else r
    para = r[r.split == 'paraphrase'] if 'split' in r else r.iloc[:0]
    return test, para


def _summary(test, para):
    s = test.groupby('model')[['macro_f1', 'roc_auc']].mean()
    if len(para):
        s['para_auc'] = para.groupby('model').roc_auc.mean()
    else:
        s['para_auc'] = float('nan')
    return s.sort_values('macro_f1', ascending=False)


def comparison(lang, results_dir, a_test, a_para):
    """Track A vs Track B. Track B comes from trackb_results_v4.csv (same format as Track A, same folds) when it
    exists, otherwise from trackb_reported.json (numbers reported by the Track B team)."""
    x = TXT[lang]
    a = _summary(a_test, a_para)
    best = a.index[0]
    light = next((m for m in a.index if m in CLASSIC), None)
    rows = [('A', f'{best} ({x["c_best"]})', x['d_v4'], *a.loc[best])]
    if light:
        rows.append(('A', f'{light} ({x["c_light"]})', x['d_v4'], *a.loc[light]))
    v4 = results_dir / 'trackb_results_v4.csv'
    rep = results_dir / 'trackb_reported.json'
    same_data = v4.exists()
    if same_data:
        b = _summary(*_load_results(v4))
        rows += [('B', m, x['d_v4'], *b.loc[m]) for m in b.index]
    elif rep.exists():
        import json
        for m in json.loads(rep.read_text(encoding='utf-8')).get('models', []):
            rows.append(('B', m['name'], x['d_old'], m.get('macro_f1', float('nan')),
                         m.get('roc_auc', float('nan')), m.get('paraphrase_auc') if m.get('paraphrase_auc') is not None else float('nan')))
    else:
        return ''
    body = []
    for trk, name, data, f1, auc, pa in rows:
        f = lambda v: f'<td class="num">{x["na"] if v != v else f"{v:.3f}"}</td>'
        body.append(f'<tr><td style="white-space:nowrap">{E(ui.trk(lang, "Track " + trk))}</td><td>{E(name)}</td><td>{E(data)}</td>{f(f1)}{f(auc)}{f(pa)}</tr>')
    if same_data:
        bb = b.iloc[0]
        d = lambda v: f'<td class="num"><b>{v:+.3f}</b></td>' if v == v else '<td class="num">&mdash;</td>'
        body.append(f'<tr><td colspan="3"><b>{x["c_diff"]}</b></td>{d(bb.macro_f1 - a.loc[best].macro_f1)}'
                    f'{d(bb.roc_auc - a.loc[best].roc_auc)}{d(bb.para_auc - a.loc[best].para_auc)}</tr>')
    head = ''.join(f'<th class="{"num" if i > 2 else ""}">{h}</th>' for i, h in
                   enumerate([x['c_track'], x['model'], x['c_data'], x['c_f1'], x['c_auc'], x['c_para']]))
    table = (f'<div class="rd-tablewrap"><table class="rd-table"><thead><tr>{head}</tr></thead>'
             f'<tbody>{"".join(body)}</tbody></table></div>')
    note = x['cmp_note_v4'] if same_data else x['cmp_note_rep']
    return f'<h2>{x["cmp"]}</h2><p class="rd-lede">{x["cmp_lede"]}</p>{table}<p class="rd-sub" style="font-size:.85rem">{note}</p>'


def results_page(lang, results_dir):
    x = TXT[lang]
    results_csv = results_dir / 'results_v4.csv'
    if not results_csv.exists():
        return f'<div class="rd-page"><h2>{x["res"]}</h2><p class="rd-lede">{x["res_empty"]}</p></div>'
    r, para = _load_results(results_csv)
    names = {'acc': 'Accuracy', 'macro_f1': 'Macro-F1', 'roc_auc': 'ROC-AUC', 'pr_auc': 'PR-AUC',
             'tpr_at_5fpr_oracle': 'TPR @ 5% FPR', 'fpr': 'Human FPR'}
    cols = [c for c in names if c in r]
    summary = (r.groupby('model')[cols].mean().sort_values('macro_f1', ascending=False).reset_index()
               .rename(columns={**names, 'model': x['model']}))
    out = [f'<div class="rd-page" style="max-width:none"><h2>{x["res"]}</h2><p class="rd-lede">{x["res_lede"]}</p>',
           ui.metric_table(summary, best_cols=[names[c] for c in cols if c != 'fpr'])]
    if 'fold' in r:
        pf = r.groupby(['model', 'fold']).macro_f1.mean().unstack().reset_index().rename(columns={'model': x['model']})
        pf = pf.set_index(x['model']).loc[summary[x['model']]].reset_index()
        out += [f'<h2>{x["res_fold"]}</h2>', ui.metric_table(pf, best_cols=list(pf.columns[1:]))]
    out.append(comparison(lang, results_dir, r, para))
    return ''.join(out) + '</div>'


def about_page(lang, site):
    x = TXT[lang]
    who = ''.join(f'<p><b>{label}:</b> {E(site[k])}</p>' for k, label in x['people'] if site.get(k))
    bib = (f'@thesis{{banglaraidar{site["year"]},\n  title  = {{Lightweight Detection of AI-Generated Bangla Text: '
           f'Proposing BanglaRAiDAR and Evaluating Trained Classifiers}},\n  author = {{{site["authors"] or "..."}}},\n'
           f'  school = {{{site["institution"] or "..."}}},\n  year   = {{{site["year"]}}}\n}}')
    resp = ''.join(f'<li>{li}</li>' for li in x['resp_l'])
    return f"""<div class="rd-page">
<h2>{x['about']}</h2><p class="rd-lede">{x['about_p']}</p>{who}
<h2>{x['resp']}</h2><ul>{resp}</ul>
<h2>{x['cite']}</h2><div class="rd-cite">{E(bib)}</div>
</div>"""
