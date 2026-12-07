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
  step='Step', live='Live', dev='In development', tested='Tested (v3): negative',
  c_bestp='best on paraphrases',
  ta_t='Track A: trained classifiers', ta_p='Lightweight classical models on character n-gram TF-IDF features, which run in milliseconds on a CPU, and fine-tuned Bangla and multilingual transformers.',
  tb_t='Track B: paraphrase-aware detector', tb_p="Built for the weak spot Track A found: AI paraphrases of human writing, where the best Track A model reaches only 0.659 macro-F1 (mean of the 5 folds). The idea is <b>hard cases</b>: about 2,570 human passages reworded by BanglaT5, back-translation and Gemini, labelled as AI and added to training (taken only from each fold's training side; Gemini rewrites are dropped when Gemini is the unseen writer). In the same Track B training loop this lifts BanglaBERT's paraphrase macro-F1 from 0.620 to 0.728 (AUC 0.83), while the normal test stays at 0.98: this is the <b>paraphrase-aware detector</b>. The cost is more false alarms on human text that is very close to an AI rewrite. A contrastive loss and a kNN memory (from DeTeCtive, NeurIPS 2024) add almost nothing (0.734). The proposed method is <b>hard cases + hard negatives</b>: short human passages are added as human examples, which brings the false alarms back down. It raises paraphrase macro-F1 and AUC on all 10 models tested, for example BanglaBERT full fine-tuning from 0.659 to 0.797 (table on the Results page). It also trains a 1 MB character-level CNN from zero, which reaches 0.655 ± 0.008 (AUC 0.715) with 36% false alarms, and it runs on any CPU. On the earlier v3 data, a Gemini zero-shot judge reached macro-F1 0.951 (AUC 0.969), but it needs a paid API call for every text, so it is not in this demo.",
  rw_t='Rewriting baseline (RAiDAR)', rw_p='A language model rewrites the text; AI text tends to change less. Tested on the earlier v3 data with Gemini as the rewriter, at character, word and grapheme level: it works only when the rewriter is also the writer (Gemini on Gemini, AUC 0.745), overall AUC is 0.553, and grapheme level is no better than character level (0.521 vs 0.523). A negative result, so it is not a live detector.',
  det='Detectors in this demo', data='Data',
  data_p='14,114 Bangla texts after cleaning: a main set of 12,180 (5,473 human-written, 6,707 AI-generated) and a separate set of 1,934 AI paraphrases of human texts, used only for testing. AI texts come from Gemini, ChatGPT, DeepSeek, Grok, Claude, Kimi, GLM, Qwen and Copilot. Human texts are mainly news writing.',
  ev='Evaluation',
  ev_l=['<b>Leave-one-generator-out:</b> each model is tested on texts from a generator it never saw in training (Gemini, ChatGPT, DeepSeek, Grok-4 Fast, others).',
        '<b>No near-duplicate leakage:</b> texts with TF-IDF cosine similarity of 0.80 or more are kept on the same side of every split.',
        '<b>Shortcut controls:</b> runs with digits, punctuation and newspaper names masked, and with length-matched classes.',
        '<b>Reported:</b> accuracy, macro-F1, ROC-AUC, PR-AUC, true-positive rate at 5% false-positive rate, bootstrap confidence intervals.'],
  demo_note="Live models: the four lightweight models were retrained on the whole v4 main set; BanglaBERT is the model with Grok-4 Fast held out; the char-CNN is the final Track B model (hard cases + hard negatives) retrained on the whole v4 main set. Their behaviour can differ slightly from the per-fold numbers on the Results page.",
  res='Results', res_empty='The evaluation results will be published here once the final runs are complete.',
  res_lede='Mean over the five held-out generators, original (unmasked) text. Bold marks the best value in each column.',
  res_fold='Macro-F1 by held-out generator', model='Model',
  cmp='Track A vs Track B', cmp_lede='The exam that matters is the <b>paraphrase set</b>: human articles and ChatGPT rewrites of them, never used for training. Numbers are means over the 5 folds. <b>AI caught</b> is the share of the rewrites flagged as AI; <b>false alarms</b> is the share of the human originals wrongly flagged as AI.',
  c_track='Track', c_data='Data', c_f1='Macro-F1, normal test (5 folds)', c_auc='Macro-F1, paraphrase set', c_para='AI caught, paraphrase set', c_fpr='False alarms, paraphrase set', hn_t='Hard cases + hard negatives on all 10 models', hn_lede='Paraphrase macro-F1 (false alarms in brackets), mean of the 5 folds; transformers are one seed (42), the char-CNN 3 seeds. The recipe raises paraphrase macro-F1 and AUC for every model, while the normal test stays at 0.93–0.98.', hn_base='Plain (as in Track A)', hn_hc='+ hard cases', hn_hn='+ hard cases + hard negatives',
  c_best='best overall', c_light='best lightweight', c_diff='Difference on paraphrases (Track B best − Track A best)',
  d_v4='v4', d_old='v4 (reported)', na='not reported',
  cmp_note_rep="Track B numbers come from the Track B team's summary of their v4 run (same folds and paraphrase set as Track A; the char-CNN rows are means of 3 seeds). They will be replaced by the per-run results once those are checked. Catching more rewrites has a cost: the hard-case models also flag 43–44% of the human originals in the paraphrase set as AI (32% without hard cases; best Track A model 27%).",
  cmp_note_v4='Both tracks are evaluated on the same v4 folds and paraphrase set; paraphrase columns are means over all 5 folds (Track B: 3 seeds each).',
  about='About',
  about_p='This is an undergraduate thesis project on detecting AI-generated Bangla text with lightweight methods. Track A evaluates trained classifiers, from lightweight TF-IDF models to fine-tuned transformers, under an evaluation designed to avoid data leakage and shortcut features. Track B proposes paraphrase-aware detectors for the case where Track A fails: AI rewrites of human writing.',
  people=[('authors', 'Authors'), ('supervisor', 'Supervisor'), ('cosupervisor', 'Co-supervisor'), ('department', 'Department'), ('institution', 'Institution'), ('contact', 'Contact'), ('code_url', 'Code')],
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
  step='ধাপ', live='চালু', dev='তৈরি হচ্ছে', tested='পরীক্ষিত (v3): নেতিবাচক',
  c_bestp='প্যারাফ্রেজে সেরা',
  ta_t='ট্র্যাক এ: প্রশিক্ষিত ক্লাসিফায়ার', ta_p='ক্যারেক্টার এন-গ্রাম TF-IDF বৈশিষ্ট্যের ওপর হালকা ক্লাসিক্যাল মডেল, যা সিপিইউতে মিলিসেকেন্ডে চলে, এবং ফাইন-টিউন করা বাংলা ও বহুভাষিক ট্রান্সফরমার।',
  tb_t='ট্র্যাক বি: প্যারাফ্রেজ-সচেতন ডিটেক্টর', tb_p='ট্র্যাক এ-তে পাওয়া দুর্বলতার জন্য তৈরি: মানুষের লেখার এআই প্যারাফ্রেজ, যেখানে ট্র্যাক এ-র সেরা মডেলও মাত্র ০.৬৫৯ ম্যাক্রো-F1 পায় (৫ ফোল্ডের গড়)। মূল ভাবনা হলো <b>কঠিন উদাহরণ</b>: প্রায় ২,৫৭০টি মানুষের লেখা অংশ BanglaT5, ব্যাক-ট্রান্সলেশন ও Gemini দিয়ে নতুন করে লেখা, এআই হিসেবে চিহ্নিত করে প্রশিক্ষণে যোগ করা (প্রতিটি ফোল্ডের শুধু প্রশিক্ষণ অংশ থেকে নেওয়া; Gemini অদেখা লেখক হলে Gemini-র রিরাইট বাদ)। একই ট্র্যাক বি প্রশিক্ষণে এতে BanglaBERT-এর প্যারাফ্রেজ ম্যাক্রো-F1 ০.৬২০ থেকে ০.৭২৮-এ ওঠে (AUC ০.৮৩), আর সাধারণ পরীক্ষায় থাকে ০.৯৮: এটিই <b>প্যারাফ্রেজ-সচেতন ডিটেক্টর</b>। এর মূল্য হলো এআই রিরাইটের খুব কাছাকাছি মানুষের লেখায় বেশি ভুল সতর্কতা। কনট্রাস্টিভ লস ও kNN মেমরি (DeTeCtive, NeurIPS 2024 থেকে) প্রায় কিছুই যোগ করে না (০.৭৩৪)। প্রস্তাবিত পদ্ধতি হলো <b>কঠিন উদাহরণ + কঠিন নেতিবাচক</b>: ছোট মানুষের লেখা মানুষ হিসেবে যোগ করা হয়, এতে ভুল সতর্কতা আবার কমে। পরীক্ষিত ১০টি মডেলের প্রতিটিতে এটি প্যারাফ্রেজ ম্যাক্রো-F1 ও AUC বাড়ায়, যেমন BanglaBERT ফুল ফাইন-টিউনিং ০.৬৫৯ থেকে ০.৭৯৭ (ফলাফল পাতার টেবিল দেখুন)। এ পদ্ধতিতে শূন্য থেকে প্রশিক্ষিত ১ MB-র ক্যারেক্টার-লেভেল CNN ০.৬৫৫ ± ০.০০৮ (AUC ০.৭১৫) পায়, ভুল সতর্কতা ৩৬%, আর যেকোনো সিপিইউতে চলে। আগের v3 ডেটায় Gemini জিরো-শট বিচারক ম্যাক্রো-F1 ০.৯৫১ (AUC ০.৯৬৯) পেয়েছিল, কিন্তু প্রতিটি লেখার জন্য পেইড API কল লাগে, তাই এটি এই ডেমোতে নেই।',
  rw_t='রিরাইট-ভিত্তিক বেসলাইন (RAiDAR)', rw_p='একটি ভাষা মডেল লেখাটি নতুন করে লেখে; এআই-লিখিত লেখা সাধারণত কম বদলায়। আগের v3 ডেটায় Gemini-কে রিরাইটার করে ক্যারেক্টার, শব্দ ও গ্রাফিম স্তরে পরীক্ষা করা হয়েছে: এটি কাজ করে শুধু যখন রিরাইটার আর লেখক একই (Gemini-র লেখায় Gemini, AUC ০.৭৪৫); সামগ্রিক AUC ০.৫৫৩, এবং গ্রাফিম স্তর ক্যারেক্টার স্তরের চেয়ে ভালো নয় (০.৫২১ বনাম ০.৫২৩)। ফলাফল নেতিবাচক, তাই এটি চালু ডিটেক্টর নয়।',
  det='এই ডেমোর ডিটেক্টর', data='ডেটা',
  data_p='পরিষ্কারের পর ১৪,১১৪টি বাংলা লেখা: ১২,১৮০টির মূল সেট (৫,৪৭৩টি মানুষের লেখা, ৬,৭০৭টি এআই-লিখিত) এবং মানুষের লেখার ১,৯৩৪টি এআই প্যারাফ্রেজের আলাদা সেট, যা শুধু পরীক্ষায় ব্যবহৃত। এআই লেখাগুলো Gemini, ChatGPT, DeepSeek, Grok, Claude, Kimi, GLM, Qwen ও Copilot থেকে নেওয়া। মানুষের লেখাগুলো মূলত সংবাদ।',
  ev='মূল্যায়ন',
  ev_l=['<b>লিভ-ওয়ান-জেনারেটর-আউট:</b> প্রতিটি মডেলকে এমন জেনারেটরের লেখায় পরীক্ষা করা হয়, যা প্রশিক্ষণে কখনো দেখেনি (Gemini, ChatGPT, DeepSeek, Grok-4 Fast, অন্যান্য)।',
        '<b>প্রায়-অনুরূপ লেখার ফাঁস নেই:</b> TF-IDF কোসাইন সাদৃশ্য ০.৮০ বা তার বেশি এমন লেখাগুলো প্রতিটি বিভাজনে একই দিকে রাখা হয়।',
        '<b>শর্টকাট নিয়ন্ত্রণ:</b> সংখ্যা, যতিচিহ্ন ও পত্রিকার নাম ঢেকে, এবং দৈর্ঘ্য মিলিয়ে আলাদা পরীক্ষা।',
        '<b>যা মাপা হয়েছে:</b> অ্যাকুরেসি, ম্যাক্রো-F1, ROC-AUC, PR-AUC, ৫% ভুল-পজিটিভ হারে সত্য-পজিটিভ হার, বুটস্ট্র্যাপ কনফিডেন্স ইন্টারভাল।'],
  demo_note='চালু মডেল: চারটি হালকা মডেল পুরো v4 মূল সেটে আবার প্রশিক্ষিত; BanglaBERT হলো Grok-4 Fast বাদ রেখে প্রশিক্ষিত মডেল; ক্যারেক্টার CNN হলো ট্র্যাক বি-র চূড়ান্ত মডেল (কঠিন উদাহরণ + কঠিন নেতিবাচক), পুরো v4 মূল সেটে আবার প্রশিক্ষিত। তাই ফলাফল পাতার ফোল্ডভিত্তিক সংখ্যা থেকে আচরণ সামান্য আলাদা হতে পারে।',
  res='ফলাফল', res_empty='চূড়ান্ত পরীক্ষা শেষ হলে মূল্যায়নের ফলাফল এখানে প্রকাশ করা হবে।',
  res_lede='পাঁচটি বাদ-রাখা জেনারেটরের গড়, মূল (অঢাকা) লেখা। প্রতিটি কলামের সেরা মান গাঢ় করে দেখানো।',
  res_fold='বাদ-রাখা জেনারেটর অনুযায়ী ম্যাক্রো-F1', model='মডেল',
  cmp='ট্র্যাক এ বনাম ট্র্যাক বি', cmp_lede='আসল পরীক্ষা হলো <b>প্যারাফ্রেজ সেট</b>: মানুষের লেখা সংবাদ আর ChatGPT দিয়ে সেগুলোর রিরাইট, যা কখনো প্রশিক্ষণে ব্যবহৃত হয়নি। সংখ্যাগুলো ৫ ফোল্ডের গড়। <b>ধরা পড়া এআই</b> মানে রিরাইটগুলোর কত অংশ এআই হিসেবে চিহ্নিত হয়েছে; <b>ভুল সতর্কতা</b> মানে মূল মানুষের লেখার কত অংশ ভুল করে এআই বলা হয়েছে।',
  c_track='ট্র্যাক', c_data='ডেটা', c_f1='ম্যাক্রো-F1, সাধারণ পরীক্ষা (৫ ফোল্ড)', c_auc='ম্যাক্রো-F1, প্যারাফ্রেজ সেট', c_para='ধরা পড়া এআই, প্যারাফ্রেজ সেট', c_fpr='ভুল সতর্কতা, প্যারাফ্রেজ সেট', hn_t='১০টি মডেলেই কঠিন উদাহরণ + কঠিন নেতিবাচক', hn_lede='প্যারাফ্রেজ ম্যাক্রো-F1 (বন্ধনীতে ভুল সতর্কতা), ৫ ফোল্ডের গড়; ট্রান্সফর্মারগুলো একটি সিড (৪২), ক্যারেক্টার CNN ৩টি সিড। এই পদ্ধতি প্রতিটি মডেলের প্যারাফ্রেজ ম্যাক্রো-F1 ও AUC বাড়ায়, আর সাধারণ পরীক্ষা থাকে ০.৯৩–০.৯৮।', hn_base='সাধারণ (ট্র্যাক এ-র মতো)', hn_hc='+ কঠিন উদাহরণ', hn_hn='+ কঠিন উদাহরণ + কঠিন নেতিবাচক',
  c_best='সামগ্রিক সেরা', c_light='সেরা হালকা মডেল', c_diff='প্যারাফ্রেজে পার্থক্য (ট্র্যাক বি সেরা − ট্র্যাক এ সেরা)',
  d_v4='v4', d_old='v4 (রিপোর্টকৃত)', na='রিপোর্ট করা হয়নি',
  cmp_note_rep='ট্র্যাক বি-র সংখ্যাগুলো ট্র্যাক বি দলের v4 রানের সারাংশ থেকে নেওয়া (ট্র্যাক এ-র মতোই একই ফোল্ড ও প্যারাফ্রেজ সেট; CNN-এর সারিগুলো ৩টি সিডের গড়)। প্রতিটি রানের ফলাফল যাচাই হলে এগুলো বদলে দেওয়া হবে। বেশি রিরাইট ধরার একটি মূল্য আছে: কঠিন উদাহরণে প্রশিক্ষিত মডেলগুলো প্যারাফ্রেজ সেটের মানুষের মূল লেখার ৪৩–৪৪%-কেও এআই বলে চিহ্নিত করে (কঠিন উদাহরণ ছাড়া ৩২%; ট্র্যাক এ-র সেরা মডেল ২৭%)।',
  cmp_note_v4='দুই ট্র্যাকই একই v4 ফোল্ড ও প্যারাফ্রেজ সেটে মূল্যায়িত; প্যারাফ্রেজের কলামগুলো ৫ ফোল্ডের গড় (ট্র্যাক বি: প্রতিটিতে ৩টি সিড)।',
  about='পরিচিতি',
  about_p='এটি হালকা পদ্ধতিতে এআই-লিখিত বাংলা লেখা শনাক্ত করার একটি স্নাতক থিসিস প্রকল্প। ডেটা ফাঁস ও শর্টকাট বৈশিষ্ট্য এড়ানোর মতো করে সাজানো মূল্যায়নে ট্র্যাক এ হালকা TF-IDF মডেল থেকে ফাইন-টিউন করা ট্রান্সফরমার পর্যন্ত প্রশিক্ষিত ক্লাসিফায়ার মূল্যায়ন করে। ট্র্যাক বি সেই জায়গার জন্য প্যারাফ্রেজ-সচেতন ডিটেক্টর প্রস্তাব করে যেখানে ট্র্যাক এ ব্যর্থ হয়: মানুষের লেখার এআই রিরাইট।',
  people=[('authors', 'লেখক'), ('supervisor', 'তত্ত্বাবধায়ক'), ('cosupervisor', 'সহ-তত্ত্বাবধায়ক'), ('department', 'বিভাগ'), ('institution', 'প্রতিষ্ঠান'), ('contact', 'যোগাযোগ'), ('code_url', 'কোড')],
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
 <div class="rd-card2"><h3>{x['rw_t']} {st(True) if has_rewrite else f'<span class="rd-status off">{x["tested"]}</span>'}</h3><p>{x['rw_p']}</p></div>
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


def _para_fold(para):
    """Paraphrase rows of the fold where ChatGPT (the paraphrase writer) is held out, as the Track B team reports."""
    if 'fold' in para and (para.fold == 'ChatGPT').any():
        pass   # all folds are used (official basis, Samira 2026-12-05)
    return para


TB_NAMES = {'BanglaBERT mean-pool CE (our loop)': 'A: BanglaBERT, plain (Track B training)',
            'BanglaBERT + hard cases': 'B: BanglaBERT + hard cases (paraphrase-aware detector)',
            'Proposed D (hard cases + contrastive)': 'D: B + contrastive (variant)',
            'Char-CNN from scratch (1 MB)': 'Char-CNN, plain (1 MB)',
            'Char-CNN from scratch + hard cases': 'Char-CNN + hard cases (1 MB)',
            'CNN + hard cases + hard negatives': 'Char-CNN + hard cases + hard negatives (1 MB, live)'}


# paraphrase macro-F1 and false alarms (%), mean of 5 folds; transformers seed 42 (final package, 2026-12-07)
HN_ROWS = [('BanglaBERT (full)', [(.659, 29), (.748, 43), (.797, 24)]), ('BanglaBERT (LoRA)', [(.411, 31), (.783, 34), (.813, 21)]),
           ('IndicBERT v2 (full)', [(.599, 28), (.724, 46), (.761, 32)]), ('MuRIL (full)', [(.613, 24), (.700, 53), (.756, 36)]),
           ('XLM-RoBERTa (full)', [(.575, 28), (.595, 68), (.656, 55)]),
           ('LR + TF-IDF', [(.543, 17), (.633, 30), (.640, 23)]), ('Naive Bayes + TF-IDF', [(.551, 27), (.580, 38), (.569, 31)]),
           ('Linear SVM + TF-IDF', [(.579, 24), (.674, 35), (.686, 24)]),
           ('Random Forest + TF-IDF', [(.601, 37), (.643, 55), (.648, 19)]), ('Char-CNN (1 MB)', [(.541, 27), (.639, 47), (.655, 36)])]


def _summary(test, para):
    """Per model: normal-test macro-F1 (mean of folds), paraphrase macro-F1 and AI caught (ChatGPT-held-out fold)."""
    s = test.groupby('model')[['macro_f1']].mean()
    p = _para_fold(para)
    s['para_f1'] = p.groupby('model').macro_f1.mean() if len(p) else float('nan')
    s['para_rec'] = p.groupby('model').ai_rec.mean() if len(p) and 'ai_rec' in p else float('nan')
    s['para_fpr'] = p.groupby('model').fpr.mean() if len(p) and 'fpr' in p else float('nan')
    return s.sort_values('macro_f1', ascending=False)


def comparison(lang, results_dir, a_test, a_para):
    """Track A vs Track B. Track B comes from trackb_results_v4.csv (same format as Track A, same folds) when it
    exists, otherwise from trackb_reported.json (numbers reported by the Track B team)."""
    x = TXT[lang]
    a = _summary(a_test, a_para)
    best = a.index[0]
    best_p = a.para_f1.idxmax() if a.para_f1.notna().any() else None
    light = next((m for m in a.index if m in CLASSIC), None)
    rows = [('A', f'{best} ({x["c_best"]})', x['d_v4'], *a.loc[best])]
    if best_p and best_p != best:
        rows.append(('A', f'{best_p} ({x["c_bestp"]})', x['d_v4'], *a.loc[best_p]))
    if light and light not in (best, best_p):
        rows.append(('A', f'{light} ({x["c_light"]})', x['d_v4'], *a.loc[light]))
    v4 = results_dir / 'trackb_results_v4.csv'
    rep = results_dir / 'trackb_reported.json'
    same_data = v4.exists()
    nan = float('nan')
    if same_data:
        b = _summary(*_load_results(v4))
        rows += [('B', TB_NAMES[m], x['d_v4'], *b.loc[m]) for m in TB_NAMES if m in b.index]
    elif rep.exists():
        import json
        for m in json.loads(rep.read_text(encoding='utf-8')).get('models', []):
            g = lambda k: nan if m.get(k) is None else m[k]
            rows.append(('B', m['name'], x['d_old'], g('macro_f1'), g('para_f1'), g('para_ai_caught'), nan))
    else:
        return ''
    body = []
    f = lambda v: f'<td class="num">{x["na"] if v != v else f"{v:.3f}"}</td>'
    pc = lambda v: f'<td class="num">{x["na"] if v != v else f"{v:.0%}"}</td>'
    for trk, name, data, f1, pf1, prec, pfpr in rows:
        body.append(f'<tr><td style="white-space:nowrap">{E(ui.trk(lang, "Track " + trk))}</td><td>{E(name)}</td>'
                    f'<td>{E(data)}</td>{f(f1)}{f(pf1)}{pc(prec)}{pc(pfpr)}</tr>')
    pa = [r[4] for r in rows if r[0] == 'A' and r[4] == r[4]]
    pb = [r[4] for r in rows if r[0] == 'B' and r[4] == r[4]]
    if pa and pb:
        body.append(f'<tr><td colspan="4"><b>{x["c_diff"]}</b></td><td class="num"><b>{max(pb) - max(pa):+.3f}</b></td>'
                    f'<td class="num">&mdash;</td><td class="num">&mdash;</td></tr>')
    head = ''.join(f'<th class="{"num" if i > 2 else ""}">{h}</th>' for i, h in
                   enumerate([x['c_track'], x['model'], x['c_data'], x['c_f1'], x['c_auc'], x['c_para'], x['c_fpr']]))
    table = (f'<div class="rd-tablewrap"><table class="rd-table"><thead><tr>{head}</tr></thead>'
             f'<tbody>{"".join(body)}</tbody></table></div>')
    note = x['cmp_note_v4'] if same_data else x['cmp_note_rep']
    hn = ''.join(f'<tr><td>{m}</td>' + ''.join(f'<td class="num">{v:.3f} ({fa}%)</td>' for v, fa in r) + '</tr>' for m, r in HN_ROWS)
    hn = (f'<h3>{x["hn_t"]}</h3><p class="rd-sub">{x["hn_lede"]}</p><div class="rd-tablewrap"><table class="rd-table"><thead><tr><th>{x["model"]}</th>'
          f'<th class="num">{x["hn_base"]}</th><th class="num">{x["hn_hc"]}</th><th class="num">{x["hn_hn"]}</th></tr></thead><tbody>{hn}</tbody></table></div>')
    return f'<h2>{x["cmp"]}</h2><p class="rd-lede">{x["cmp_lede"]}</p>{table}<p class="rd-sub" style="font-size:.85rem">{note}</p>{hn}'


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
    bib = (f'@thesis{{paraphraserobust{site["year"]},\n  title  = {{{site["name"] + (": " + site["title"] if site.get("title") else "")}}},\n'
           f'  author = {{{" and ".join(x.strip() for x in site["authors"].split(",")) or "..."}}},\n'
           f'  school = {{{site["institution"] or "..."}}},\n  year   = {{{site["year"]}}}\n}}')
    resp = ''.join(f'<li>{li}</li>' for li in x['resp_l'])
    return f"""<div class="rd-page">
<h2>{x['about']}</h2><p class="rd-lede">{x['about_p']}</p>{who}
<h2>{x['resp']}</h2><ul>{resp}</ul>
<h2>{x['cite']}</h2><div class="rd-cite">{E(bib)}</div>
</div>"""
