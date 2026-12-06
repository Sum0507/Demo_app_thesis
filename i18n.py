"""All interface text in English and Bangla. Add or correct wording here only."""

LANGS = {'English': 'en', 'বাংলা': 'bn'}

S = {
 'en': {
  'tagline': 'AI-generated text detection for Bangla',
  'badge': 'Research prototype',
  'hero_title': 'Was this Bangla text written by a person or by AI?',
  'hero_text': 'This page runs the detectors developed and evaluated in the thesis. Paste Bangla text or upload a document: '
               'each passage is scored by every detector, and the words behind a score can be shown. Scores are estimates, '
               'not proof of authorship.',
  'dept': 'Department of Computer Science & Engineering', 'inst': 'University of Asia Pacific',
  'sup': 'Supervisor', 'cosup': 'Co-supervisor', 'ug_thesis': 'Undergraduate thesis',
  'tab_check': 'Check', 'tab_method': 'Method', 'tab_results': 'Results', 'tab_about': 'About',
  'in_paste': 'Paste text', 'in_upload': 'Upload document',
  'sec_text': 'Text', 'placeholder': 'Paste Bangla text here…',
  'words_zero': '0 words. At least 100 recommended.', 'words_n': '{n} words', 'words_short': ' (short text, less reliable)',
  'samples': 'Try a sample', 'samples_note': 'not used in training',
  'upload_label': 'PDF, Word (.docx) or text file', 'upload_note': 'Up to about 20 pages. Uploaded files are deleted as soon as they are read; reports are deleted after 30 minutes.',
  'primary': 'Detector', 'analyze': 'Analyze', 'clear': 'Clear',
  'empty': 'Paste a Bangla passage, choose a sample or upload a document, then select <b>Analyze</b>.',
  'result': 'Result',
  'likely_ai': 'Likely AI-generated', 'likely_hu': 'Likely human-written', 'inconclusive': 'Inconclusive',
  'prob_label': 'estimated probability that the text is AI-generated', 'human': 'Human', 'ai': 'AI',
  'agree_ai': '<b>{n} of {m}</b> detectors classify this passage as AI-generated.',
  'agree_hu': '<b>{n} of {m}</b> detectors classify this passage as human-written.',
  'doc_report': 'Document report', 'doc_headline': 'of the text is likely AI-generated',
  'leg_ai': 'Likely AI', 'leg_mid': 'Inconclusive', 'leg_hu': 'Likely human',
  'doc_meta': '{p} passages · {w} words · {d}', 'mean_p': 'Average probability of AI authorship: {m}%',
  'sec_report': 'Passages', 'report_hint': 'Each passage is scored on its own. Colour shows the result for that passage.',
  'sec_details': 'Passage details', 'pick': 'Passage', 'explain_with': 'Explain with', 'show_evidence': 'Show evidence',
  'download': 'Download PDF report',
  'sec_agree': 'Detector agreement', 'threshold': 'decision threshold 50%',
  'th_detector': 'Detector', 'th_type': 'Type', 'th_p': 'P(AI)', 'th_verdict': 'Verdict', 'in_dev': 'In development',
  'v_ai': 'AI', 'v_hu': 'Human', 'track_a': 'Track A', 'track_b': 'Track B', 'trackb_name': 'Rewriting baseline (RAiDAR)',
  'fam_classic': 'Classical ML (lightweight)', 'fam_tr': 'Transformer', 'fam_rw': 'Rewrite-based', 'fam_cnn': 'Character-level CNN',
  'ev_ai': 'Strongest evidence for AI', 'ev_hu': 'Strongest evidence for human', 'to_ai': 'towards AI', 'to_hu': 'towards human',
  'ev_exact': '{d}: exact contribution of each word to the model score',
  'ev_lime': '{d}: LIME estimate from {k} perturbed copies of the text',
  'ev_occl': '{d}: change in score when each word is removed', 'ev_none': '{d} does not provide word-level evidence.',
  'n_nobn': 'No Bangla characters found. The detectors were trained on Bangla text only.',
  'n_min': 'Only {n} words. Training texts had at least 50 words, so treat this result with caution.',
  'n_short': 'Short text ({n} words). Accuracy drops noticeably below about 100 words.',
  'n_latin': '{p}% of the letters are Latin script. Training texts had at most 30%.',
  'n_trunc': '{d} reads the first {k} tokens of a passage only.',
  'n_genre': 'The human training texts are mainly news. Academic or literary writing may be flagged more often than it should be.',
  'n_pdf_fair': 'Some text in this PDF could not be read cleanly ({c}% of words recognised). Scores may be less reliable; a Word or text file is better.',
  'e_pdf_poor': 'The text in this PDF could not be read reliably (only {c}% of words recognised). Many Bangla PDFs store text in a way that breaks on extraction. Please upload the Word (.docx) or text version.',
  'e_bijoy': 'This file seems to use an old Bijoy (ANSI) Bangla font, not Unicode. Please convert it to Unicode (for example with Avro Converter) and upload again.',
  'e_empty': 'No text could be found in this file. If it is a scanned PDF, it contains images, not text.',
  'e_type': 'Please upload a PDF, DOCX or TXT file.', 'e_none': 'Paste some Bangla text or upload a document first.',
  'e_nomodel': 'No detectors are installed.',
  'pass_label': '¶{i} · {p}% AI · {s}…',
  'n_cut': 'Only the first {n} words were analysed.',
  'footer': 'Results are probabilistic and are not proof of authorship.',
  'r_title': 'AI-text detection report', 'r_file': 'Document', 'r_date': 'Date', 'r_detector': 'Detector', 'r_pasted': 'Pasted text',
  'r_disclaimer': 'This report is produced by a research prototype. Detector scores are probabilistic estimates, not proof that '
                  'a text was or was not written with AI, and should not be the only basis for any decision.',
  'r_passage': 'Passage {i}', 'r_method': 'Text is cleaned with the same rules as the training data and split into passages of '
               'about 80 to 300 words; each passage is scored separately. Percentages are shares of words.',
 },
 'bn': {
  'tagline': 'বাংলা লেখায় এআই শনাক্তকরণ',
  'badge': 'গবেষণা প্রোটোটাইপ',
  'hero_title': 'এই বাংলা লেখাটি কি মানুষের লেখা, নাকি এআই-এর?',
  'hero_text': 'এই পাতায় থিসিসে তৈরি ও মূল্যায়িত ডিটেক্টরগুলো চালানো যায়। বাংলা লেখা পেস্ট করুন বা নথি আপলোড করুন: '
               'প্রতিটি অংশকে প্রতিটি ডিটেক্টর স্কোর দেয়, এবং কোন শব্দের কারণে স্কোর, তাও দেখা যায়। স্কোর একটি অনুমান, '
               'লেখকত্বের প্রমাণ নয়।',
  'dept': 'কম্পিউটার সায়েন্স অ্যান্ড ইঞ্জিনিয়ারিং বিভাগ', 'inst': 'ইউনিভার্সিটি অব এশিয়া প্যাসিফিক',
  'sup': 'তত্ত্বাবধায়ক', 'cosup': 'সহ-তত্ত্বাবধায়ক', 'ug_thesis': 'স্নাতক থিসিস',
  'tab_check': 'যাচাই', 'tab_method': 'পদ্ধতি', 'tab_results': 'ফলাফল', 'tab_about': 'পরিচিতি',
  'in_paste': 'লেখা পেস্ট', 'in_upload': 'নথি আপলোড',
  'sec_text': 'লেখা', 'placeholder': 'এখানে বাংলা লেখা পেস্ট করুন…',
  'words_zero': '০ শব্দ। অন্তত ১০০ শব্দ হলে ভালো।', 'words_n': '{n} শব্দ', 'words_short': ' (ছোট লেখা, ফল কম নির্ভরযোগ্য)',
  'samples': 'একটি নমুনা দেখুন', 'samples_note': 'প্রশিক্ষণে ব্যবহৃত হয়নি',
  'upload_label': 'PDF, Word (.docx) বা টেক্সট ফাইল', 'upload_note': 'প্রায় ২০ পৃষ্ঠা পর্যন্ত। আপলোড করা ফাইল পড়ার সঙ্গে সঙ্গে মুছে ফেলা হয়; রিপোর্ট ৩০ মিনিট পর মুছে যায়।',
  'primary': 'ডিটেক্টর', 'analyze': 'বিশ্লেষণ করুন', 'clear': 'মুছুন',
  'empty': 'বাংলা লেখা পেস্ট করুন, নমুনা বেছে নিন বা নথি আপলোড করুন, তারপর <b>বিশ্লেষণ করুন</b> চাপুন।',
  'result': 'ফলাফল',
  'likely_ai': 'সম্ভবত এআই-লিখিত', 'likely_hu': 'সম্ভবত মানুষের লেখা', 'inconclusive': 'নিশ্চিত বলা যাচ্ছে না',
  'prob_label': 'লেখাটি এআই-লিখিত হওয়ার আনুমানিক সম্ভাবনা', 'human': 'মানুষ', 'ai': 'এআই',
  'agree_ai': '<b>{m}টির মধ্যে {n}টি</b> ডিটেক্টর এই অংশটিকে এআই-লিখিত বলছে।',
  'agree_hu': '<b>{m}টির মধ্যে {n}টি</b> ডিটেক্টর এই অংশটিকে মানুষের লেখা বলছে।',
  'doc_report': 'নথির রিপোর্ট', 'doc_headline': 'লেখা সম্ভবত এআই-লিখিত',
  'leg_ai': 'সম্ভবত এআই', 'leg_mid': 'অনিশ্চিত', 'leg_hu': 'সম্ভবত মানুষ',
  'doc_meta': '{p}টি অংশ · {w} শব্দ · {d}', 'mean_p': 'এআই-লিখিত হওয়ার গড় সম্ভাবনা: {m}%',
  'sec_report': 'অংশসমূহ', 'report_hint': 'প্রতিটি অংশ আলাদাভাবে যাচাই করা হয়েছে। রং সেই অংশের ফল দেখায়।',
  'sec_details': 'অংশের বিস্তারিত', 'pick': 'অংশ', 'explain_with': 'ব্যাখ্যা করবে', 'show_evidence': 'প্রমাণ দেখুন',
  'download': 'PDF রিপোর্ট ডাউনলোড',
  'sec_agree': 'ডিটেক্টরগুলোর মত', 'threshold': 'সিদ্ধান্তের সীমা ৫০%',
  'th_detector': 'ডিটেক্টর', 'th_type': 'ধরন', 'th_p': 'P(AI)', 'th_verdict': 'রায়', 'in_dev': 'তৈরি হচ্ছে',
  'v_ai': 'এআই', 'v_hu': 'মানুষ', 'track_a': 'ট্র্যাক এ', 'track_b': 'ট্র্যাক বি', 'trackb_name': 'রিরাইট-ভিত্তিক বেসলাইন (RAiDAR)',
  'fam_classic': 'ক্লাসিক্যাল এমএল (হালকা)', 'fam_tr': 'ট্রান্সফরমার', 'fam_rw': 'রিরাইট-ভিত্তিক', 'fam_cnn': 'ক্যারেক্টার-লেভেল CNN',
  'ev_ai': 'এআই-এর পক্ষে সবচেয়ে জোরালো প্রমাণ', 'ev_hu': 'মানুষের পক্ষে সবচেয়ে জোরালো প্রমাণ', 'to_ai': 'এআই-এর দিকে', 'to_hu': 'মানুষের দিকে',
  'ev_exact': '{d}: মডেলের স্কোরে প্রতিটি শব্দের সঠিক অবদান',
  'ev_lime': '{d}: লেখার {k}টি পরিবর্তিত কপি থেকে LIME অনুমান',
  'ev_occl': '{d}: প্রতিটি শব্দ বাদ দিলে স্কোর কতটা বদলায়', 'ev_none': '{d} শব্দভিত্তিক প্রমাণ দেখায় না।',
  'n_nobn': 'কোনো বাংলা অক্ষর পাওয়া যায়নি। ডিটেক্টরগুলো শুধু বাংলা লেখায় প্রশিক্ষিত।',
  'n_min': 'মাত্র {n}টি শব্দ। প্রশিক্ষণের লেখাগুলো অন্তত ৫০ শব্দের ছিল, তাই এই ফল সাবধানে দেখুন।',
  'n_short': 'ছোট লেখা ({n} শব্দ)। প্রায় ১০০ শব্দের কম হলে নির্ভুলতা লক্ষণীয়ভাবে কমে যায়।',
  'n_latin': 'অক্ষরের {p}% ইংরেজি (লাতিন)। প্রশিক্ষণের লেখায় তা সর্বোচ্চ ৩০% ছিল।',
  'n_trunc': '{d} প্রতিটি অংশের প্রথম {k}টি টোকেনই পড়ে।',
  'n_genre': 'প্রশিক্ষণের মানুষের লেখাগুলো মূলত সংবাদ। তাই গবেষণা বা সাহিত্যধর্মী লেখা প্রয়োজনের চেয়ে বেশি এআই হিসেবে চিহ্নিত হতে পারে।',
  'n_pdf_fair': 'এই PDF-এর কিছু লেখা ঠিকমতো পড়া যায়নি ({c}% শব্দ শনাক্ত হয়েছে)। স্কোর কম নির্ভরযোগ্য হতে পারে; Word বা টেক্সট ফাইল ভালো।',
  'e_pdf_poor': 'এই PDF-এর লেখা নির্ভরযোগ্যভাবে পড়া যায়নি (মাত্র {c}% শব্দ শনাক্ত হয়েছে)। অনেক বাংলা PDF এমনভাবে লেখা রাখে যে তা বের করলে ভেঙে যায়। অনুগ্রহ করে Word (.docx) বা টেক্সট সংস্করণ আপলোড করুন।',
  'e_bijoy': 'ফাইলটি ইউনিকোড নয়, পুরোনো বিজয় (ANSI) ফন্টে লেখা মনে হচ্ছে। ইউনিকোডে রূপান্তর করে (যেমন অভ্র কনভার্টার দিয়ে) আবার আপলোড করুন।',
  'e_empty': 'ফাইলে কোনো লেখা পাওয়া যায়নি। স্ক্যান করা PDF হলে তাতে লেখা নয়, ছবি থাকে।',
  'e_type': 'অনুগ্রহ করে PDF, DOCX বা TXT ফাইল আপলোড করুন।', 'e_none': 'আগে বাংলা লেখা পেস্ট করুন বা নথি আপলোড করুন।',
  'e_nomodel': 'কোনো ডিটেক্টর ইনস্টল করা নেই।',
  'pass_label': '¶{i} · {p}% এআই · {s}…',
  'n_cut': 'শুধু প্রথম {n} শব্দ বিশ্লেষণ করা হয়েছে।',
  'footer': 'ফলাফল সম্ভাবনাভিত্তিক, লেখকত্বের প্রমাণ নয়।',
  'r_title': 'এআই-লেখা শনাক্তকরণ রিপোর্ট', 'r_file': 'নথি', 'r_date': 'তারিখ', 'r_detector': 'ডিটেক্টর', 'r_pasted': 'পেস্ট করা লেখা',
  'r_disclaimer': 'এই রিপোর্টটি একটি গবেষণা প্রোটোটাইপের তৈরি। ডিটেক্টরের স্কোর সম্ভাবনাভিত্তিক অনুমান; কোনো লেখা এআই দিয়ে লেখা '
                  'হয়েছে কি হয়নি তার প্রমাণ নয়, এবং কোনো সিদ্ধান্তের একমাত্র ভিত্তি হওয়া উচিত নয়।',
  'r_passage': 'অংশ {i}', 'r_method': 'লেখাটি প্রশিক্ষণের ডেটার একই নিয়মে পরিষ্কার করে প্রায় ৮০ থেকে ৩০০ শব্দের অংশে ভাগ করা হয়েছে; '
               'প্রতিটি অংশ আলাদাভাবে যাচাই করা হয়েছে। শতাংশগুলো শব্দের অনুপাত।',
 },
}

BN_DIGITS = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')


def t(lang, key, **kw):
    s = S.get(lang, S['en']).get(key) or S['en'][key]
    if kw:
        if lang == 'bn':
            kw = {k: (str(v).translate(BN_DIGITS) if isinstance(v, (int, float)) else v) for k, v in kw.items()}
        s = s.format(**kw)
    return s


def num(lang, x):
    return str(x).translate(BN_DIGITS) if lang == 'bn' else str(x)
