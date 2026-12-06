"""Thesis demo: check whether Bangla text (pasted or uploaded) looks AI-generated.

Run locally:   pip install gradio==6.32.0 -r requirements.txt && python app.py
On Hugging Face Spaces this file is started automatically.

Files:  detectors.py (models)  docio.py (reading files, passages)  preprocess.py (cleaning)
        ui.py (look)  i18n.py (English/Bangla text)  pages.py (Method/Results/About)  report.py (PDF)
"""
import json
import os
from pathlib import Path

import gradio as gr

# Free Hugging Face Gradio Spaces run on ZeroGPU, which requires at least one
# @spaces.GPU function. The detectors run on CPU; this stub only satisfies that check.
try:
    import spaces

    @spaces.GPU
    def _zerogpu_stub():
        return None
except ImportError:
    pass

import pages
import report
import ui
from detectors import LIME_AVAILABLE, TransformerDetector, load_detectors
from docio import read_document, split_passages
from i18n import LANGS, num, t
from preprocess import BUET_AVAILABLE, clean, text_stats

# ------------------------------------------------------------------ edit these for the public version
SITE = {
    'name': 'Paraphrase-Robust Detection of AI-Generated Bangla Text',
    'title': '',   # the thesis title is the name (renamed 2026-12-05)
    'authors': 'Samira Islam, Jannatun Nur Sumaiya, Mumtahin Zannat Khan',
    'supervisor': 'Dr. Nasima Begum',
    'cosupervisor': 'AL-Amin Sany',
    'department': 'Department of Computer Science & Engineering',
    'institution': 'University of Asia Pacific',
    'year': '2026',
    'contact': '',        # e.g. an e-mail address or a link
    'code_url': '',       # e.g. a GitHub link
}
MAX_WORDS = 12000          # about 20-25 pages; longer documents are cut
MIN_WORDS, SHORT_WORDS = 50, 100

ROOT = Path(__file__).resolve().parent
DETECTORS, PROBLEMS = load_detectors()
BY_NAME = {d.name: d for d in DETECTORS}
HAS_TRACK_B = any(d.track == 'Track B' for d in DETECTORS)
HAS_REWRITE = any(d.family == 'Rewrite-based' for d in DETECTORS)
DEFAULT = next((d.name for d in DETECTORS if d.family == 'Transformer'), DETECTORS[0].name if DETECTORS else None)
EXPLAIN_DEFAULT = next((d.name for d in DETECTORS if hasattr(getattr(d, 'clf', None), 'coef_')), DEFAULT)
try:
    EXAMPLES = json.loads((ROOT / 'examples.json').read_text(encoding='utf-8'))
except Exception:
    EXAMPLES = []
KIND = {'Human-written': ('Human', 'মানুষ'), 'AI-generated': ('AI', 'এআই'), 'Hard case': ('Hard', 'কঠিন')}
SHORT_BN = {'news A': 'সংবাদ ১', 'news B': 'সংবাদ ২', 'paraphrase': 'প্যারাফ্রেজ'}


def sample_label(e, lang):
    k = KIND.get(e['kind'], (e['kind'], e['kind']))[lang == 'bn']
    return f'{k} · {SHORT_BN.get(e["short"], e["short"]) if lang == "bn" else e["short"]}'


# ------------------------------------------------------------------ analysis
def passage_notes(stats, det, text):
    n = []
    if not stats['has_bangla']:
        n.append(('n_nobn', {}))
    if stats['words'] < MIN_WORDS:
        n.append(('n_min', {'n': stats['words']}))
    elif stats['words'] < SHORT_WORDS:
        n.append(('n_short', {'n': stats['words']}))
    if stats['latin_share'] > 0.3:
        n.append(('n_latin', {'p': round(stats['latin_share'] * 100)}))
    if isinstance(det, TransformerDetector):
        n_tok, max_len = det.tokens_used(text)
        if n_tok > max_len:
            n.append(('n_trunc', {'d': det.name, 'k': max_len}))
    return n


def all_detector_rows(text, det, p):
    rows = []
    for d in DETECTORS:
        try:
            q = p if d is det else float(d.predict_proba([text])[0])
            rows.append(dict(name=d.name, track=d.track, family=d.family, p=q, status=''))
        except Exception as e:  # one broken model must not break the page
            rows.append(dict(name=d.name, track=d.track, family=d.family, p=None, status=f'error ({e.__class__.__name__})'))
    return rows


def agree_text(rows, lang):
    scored = [r for r in rows if r['p'] is not None]
    n_ai = sum(r['p'] >= 0.5 for r in scored)
    if n_ai * 2 >= len(scored):
        return t(lang, 'agree_ai', n=n_ai, m=len(scored))
    return t(lang, 'agree_hu', n=len(scored) - n_ai, m=len(scored))


def get_input(lang, mode, text, file, cache):
    """Returns (raw text, source name, notes, cache). An uploaded file is read once and deleted right away;
    its text stays in this browser session's memory only, so the same document can be re-checked."""
    if mode == 'upload':
        if not file:
            raise gr.Error(t(lang, 'e_none'))
        path = file if isinstance(file, str) else file.name
        if cache and cache.get('path') == path:
            return cache['raw'], cache['name'], list(cache['notes']), cache
        try:
            raw, info = read_document(path)
        except ValueError:
            raise gr.Error(t(lang, 'e_type'))
        except Exception:
            raise gr.Error(t(lang, 'e_empty'))
        finally:
            try:
                Path(path).unlink()      # the uploaded copy is deleted right after reading
            except Exception:
                pass
        if info['quality'] == 'empty' or not raw.strip():
            raise gr.Error(t(lang, 'e_empty'))
        if info['quality'] == 'bijoy':
            raise gr.Error(t(lang, 'e_bijoy'))
        if info['quality'] == 'poor':
            raise gr.Error(t(lang, 'e_pdf_poor', c=round(info['coverage'] * 100)))
        notes = [('n_pdf_fair', {'c': round(info['coverage'] * 100)})] if info['quality'] == 'fair' else []
        cache = dict(path=path, raw=raw, name=Path(path).name, notes=notes)
        return raw, cache['name'], list(notes), cache
    if not (text or '').strip():
        raise gr.Error(t(lang, 'e_none'))
    return text, None, [], cache


def analyze(lang, mode, text, file, model_name, cache):
    """Problems (empty input, unreadable PDF, ...) are shown in the result card instead of a pop-up error."""
    try:
        return _analyze(lang, mode, text, file, model_name, cache)
    except gr.Error as e:
        return (ui.error_card(str(e.message if hasattr(e, 'message') else e), lang), '', gr.Column(visible=False),
                gr.Dropdown(visible=False), '', '', gr.DownloadButton(visible=False), None,
                None if mode == 'upload' else cache)


def _analyze(lang, mode, text, file, model_name, cache):
    if not DETECTORS:
        raise gr.Error(t(lang, 'e_nomodel'))
    raw, source, notes, cache = get_input(lang, mode, text, file, cache)
    words = raw.split()
    if len(words) > MAX_WORDS:
        notes.append(('n_cut', {'n': MAX_WORDS}))
        raw = ' '.join(words[:MAX_WORDS])  # keeps paragraph breaks only up to the cut
    passages = [c for c in (clean(p) for p in split_passages(raw)) if c]
    if not passages:
        raise gr.Error(t(lang, 'e_none'))
    det = BY_NAME.get(model_name) or DETECTORS[0]
    probs = [float(x) for x in det.predict_proba(passages)]
    state = dict(passages=passages, probs=probs, model=det.name, source=source, notes=notes, rows={})
    if len(passages) == 1:
        stats = text_stats(passages[0])
        state['notes'] = notes + passage_notes(stats, det, passages[0])
    else:
        state['notes'] = notes + [('n_genre', {})]
    pick = max(range(len(passages)), key=lambda i: probs[i])
    return render_all(lang, state, pick) + (state, cache)


def shares_of(state):
    w = [len(p.split()) for p in state['passages']]
    total = sum(w) or 1
    s = {'ai': 0, 'mid': 0, 'hu': 0}
    for n, p in zip(w, state['probs']):
        s[ui.band(p)] += n
    mean = sum(n * p for n, p in zip(w, state['probs'])) / total
    return {k: v / total for k, v in s.items()}, mean


def render_all(lang, state, pick):
    """Result card, passage list, passage picker, agreement table, evidence (cleared), download button."""
    notes = [t(lang, k, **kw) for k, kw in state['notes']]
    passages, probs = state['passages'], state['probs']
    if len(passages) == 1:
        rows = details_rows(state, 0)
        card = ui.result(probs[0], state['model'], agree_text(rows, lang), notes, lang)
        plist = ''
    else:
        shares, mean = shares_of(state)
        words = sum(len(p.split()) for p in passages)
        card = ui.doc_summary(shares, mean, num(lang, len(passages)), num(lang, words), state['model'], notes, lang)
        plist = ui.section(t(lang, 'sec_report')) + ui.passages_view(passages, probs, lang)
    choices = [(t(lang, 'pass_label', i=i + 1, p=round(p * 100), s=' '.join(x.split()[:6])), i)
               for i, (x, p) in enumerate(zip(passages, probs))]
    picker = gr.Dropdown(choices=choices, value=pick, label=t(lang, 'pick'), visible=len(passages) > 1)
    table = ui.agreement_table(details_rows(state, pick), lang)
    pdf = report.build_pdf(lang, state['source'] or t(lang, 'r_pasted'), state['model'], passages, probs,
                           *shares_of(state), notes)
    dl = gr.DownloadButton(t(lang, 'download'), value=pdf, visible=bool(pdf))
    return card, plist, gr.Column(visible=True), picker, table, '', dl


def details_rows(state, i):
    if i not in state['rows']:
        det = BY_NAME.get(state['model']) or DETECTORS[0]
        state['rows'][i] = all_detector_rows(state['passages'][i], det, state['probs'][i])
    return state['rows'][i]


def on_pick(lang, state, i):
    if not state or i is None:
        return '', ''
    return ui.agreement_table(details_rows(state, int(i)), lang), ''


def evidence(lang, state, i, model_name):
    if not state:
        raise gr.Error(t(lang, 'e_none'))
    text = state['passages'][int(i or 0)]
    det = BY_NAME.get(model_name) or DETECTORS[0]
    linear = hasattr(getattr(det, 'clf', None), 'coef_')
    k = 500 if det.family.startswith('Classical') else 200
    scores = det.explain(text, k)
    if not scores:
        return f'<div class="rd-count">{t(lang, "ev_none", d=ui.E(det.name))}</div>'
    method = t(lang, 'ev_exact' if linear else 'ev_lime' if LIME_AVAILABLE else 'ev_occl', d=det.name, k=k)
    return ui.evidence(text, scores, method, lang)


# ------------------------------------------------------------------ layout
def HTML(value='', **kw):
    return gr.HTML(value, padding=False, container=False, **kw)


L0 = 'en'
# delete_cache: Gradio's own copies of uploads and reports are removed after 30 minutes
with gr.Blocks(title=f'{SITE["name"]}: {t(L0, "tagline")}', delete_cache=(600, 1800)) as demo:
    lang = gr.State(L0)
    mode = gr.State('paste')
    result_state = gr.State(None)
    doc_cache = gr.State(None)

    with gr.Row(equal_height=True, elem_classes='rd-toprow'):
        header = HTML(ui.header(SITE, L0), scale=5)
        lang_pick = gr.Radio(list(LANGS), value='English', show_label=False, container=False, scale=1, min_width=170,
                             elem_classes='rd-lang')
    hero = HTML(ui.hero(L0))

    with gr.Tabs():
        with gr.Tab(t(L0, 'tab_check')) as tab_check:
            with gr.Row(equal_height=False):
                with gr.Column(scale=7, min_width=320):
                    with gr.Tabs():
                        with gr.Tab(t(L0, 'in_paste')) as tab_paste:
                            txt = gr.Textbox(show_label=False, lines=11, max_lines=24, elem_id='rd-input',
                                             placeholder=t(L0, 'placeholder'))
                            counter = HTML(ui.word_count(0, L0))
                            samples_h = HTML(ui.section(t(L0, 'samples'), t(L0, 'samples_note')))
                            with gr.Row(elem_classes='rd-samples'):
                                ex_buttons = [gr.Button(sample_label(e, L0), size='sm', variant='secondary') for e in EXAMPLES]
                        with gr.Tab(t(L0, 'in_upload')) as tab_upload:
                            file = gr.File(label=t(L0, 'upload_label'), file_types=['.pdf', '.docx', '.txt'],
                                           type='filepath', elem_id='rd-upload')
                            upload_note = HTML(f'<div class="rd-count">{t(L0, "upload_note")}</div>')
                    with gr.Row(equal_height=False, elem_classes='rd-controls'):
                        model = gr.Dropdown([d.name for d in DETECTORS], value=DEFAULT, label=t(L0, 'primary'),
                                            scale=3, min_width=200)
                        go = gr.Button(t(L0, 'analyze'), variant='primary', scale=1, min_width=120, elem_classes='rd-act')
                        clear = gr.Button(t(L0, 'clear'), variant='secondary', scale=1, min_width=90, elem_classes='rd-act')
                with gr.Column(scale=5, min_width=300):
                    result = HTML(ui.empty_result(L0))
                    download = gr.DownloadButton(t(L0, 'download'), visible=False, variant='secondary')
            plist = HTML()
            with gr.Column(visible=False) as details:
                details_h = HTML(ui.section(t(L0, 'sec_details'), t(L0, 'threshold')))
                picker = gr.Dropdown(label=t(L0, 'pick'), visible=False)
                agreement = HTML()
                with gr.Row(equal_height=False, elem_classes='rd-controls'):
                    exp_model = gr.Dropdown([d.name for d in DETECTORS], value=EXPLAIN_DEFAULT,
                                            label=t(L0, 'explain_with'), scale=4, min_width=200)
                    exp_btn = gr.Button(t(L0, 'show_evidence'), variant='secondary', scale=1, min_width=140,
                                        elem_classes='rd-act')
                exp_out = HTML()

        with gr.Tab(t(L0, 'tab_method')) as tab_method:
            method_html = HTML(pages.method_page(L0, DETECTORS, HAS_TRACK_B, HAS_REWRITE))
        with gr.Tab(t(L0, 'tab_results')) as tab_results:
            results_html = HTML(pages.results_page(L0, ROOT / 'results'))
            figs = sorted((ROOT / 'results' / 'figs').glob('*.png')) if (ROOT / 'results' / 'figs').exists() else []
            if figs:
                gr.Gallery([(str(f), f.stem.replace('_', ' ')) for f in figs], show_label=False, columns=3, height='auto')
        with gr.Tab(t(L0, 'tab_about')) as tab_about:
            about_html = HTML(pages.about_page(L0, SITE))

    footer_left = f'&copy; {SITE["year"]} {ui.E(SITE["authors"])}' + (f' &middot; {ui.E(SITE["institution"])}' if SITE['institution'] else '')
    footer = HTML(ui.footer(footer_left, L0))

    # ---- events
    outs = [result, plist, details, picker, agreement, exp_out, download, result_state, doc_cache]
    tab_paste.select(lambda: 'paste', outputs=mode)
    tab_upload.select(lambda: 'upload', outputs=mode)
    go.click(analyze, [lang, mode, txt, file, model, doc_cache], outs)
    txt.submit(analyze, [lang, mode, txt, file, model, doc_cache], outs)
    txt.change(lambda s, lg: ui.word_count(len((s or '').split()), lg), [txt, lang], counter, show_progress='hidden')
    for i, b in enumerate(ex_buttons):   # one click: load the sample and analyze it
        b.click(lambda i=i: (EXAMPLES[i]['text'], 'paste'), outputs=[txt, mode]).then(
            analyze, [lang, mode, txt, file, model, doc_cache], outs)
    clear.click(lambda lg: ('', None, ui.empty_result(lg), '', gr.Column(visible=False), '',
                            gr.DownloadButton(visible=False), None, None),
                lang, [txt, file, result, plist, details, exp_out, download, result_state, doc_cache])
    picker.change(on_pick, [lang, result_state, picker], [agreement, exp_out])
    exp_btn.click(evidence, [lang, result_state, picker, exp_model], exp_out)

    def switch(choice, state, i, text):
        lg = LANGS.get(choice, 'en')
        static = [
            lg, ui.header(SITE, lg), ui.hero(lg),
            gr.Tab(label=t(lg, 'tab_check')), gr.Tab(label=t(lg, 'tab_method')), gr.Tab(label=t(lg, 'tab_results')),
            gr.Tab(label=t(lg, 'tab_about')), gr.Tab(label=t(lg, 'in_paste')), gr.Tab(label=t(lg, 'in_upload')),
            gr.Textbox(placeholder=t(lg, 'placeholder')), ui.word_count(len((text or '').split()), lg),
            ui.section(t(lg, 'samples'), t(lg, 'samples_note')),
            gr.File(label=t(lg, 'upload_label')), f'<div class="rd-count">{t(lg, "upload_note")}</div>',
            gr.Dropdown(label=t(lg, 'primary')), gr.Button(t(lg, 'analyze')), gr.Button(t(lg, 'clear')),
            ui.section(t(lg, 'sec_details'), t(lg, 'threshold')),
            gr.Dropdown(label=t(lg, 'explain_with')), gr.Button(t(lg, 'show_evidence')),
            pages.method_page(lg, DETECTORS, HAS_TRACK_B, HAS_REWRITE),
            pages.results_page(lg, ROOT / 'results'), pages.about_page(lg, SITE),
            ui.footer(footer_left, lg)] + [gr.Button(sample_label(e, lg)) for e in EXAMPLES]
        if state:
            card, pl, det_col, pk, table, ev, dl = render_all(lg, state, int(i or 0))
        else:
            card, pl, det_col, pk, table, ev, dl = (ui.empty_result(lg), '', gr.Column(visible=False),
                                                    gr.Dropdown(label=t(lg, 'pick')), '', '',
                                                    gr.DownloadButton(t(lg, 'download'), visible=False))
        return static + [card, pl, det_col, pk, table, ev, dl]

    lang_pick.change(switch, [lang_pick, result_state, picker, txt],
                     [lang, header, hero, tab_check, tab_method, tab_results, tab_about, tab_paste, tab_upload,
                      txt, counter, samples_h, file, upload_note, model, go, clear, details_h, exp_model, exp_btn,
                      method_html, results_html, about_html, footer] + ex_buttons +
                     [result, plist, details, picker, agreement, exp_out, download])


if __name__ == '__main__':
    demo.launch(theme=ui.THEME, css=ui.CSS, head=ui.HEAD, footer_links=[],
                inbrowser=not os.environ.get("SPACE_ID"))
