"""Look and feel: theme, CSS and the small HTML views used by app.py. No model logic here."""
import html

import gradio as gr

# ------------------------------------------------------------------ theme
FONT = [gr.themes.GoogleFont('Inter'), gr.themes.GoogleFont('Hind Siliguri'), 'system-ui', 'sans-serif']
MONO = [gr.themes.GoogleFont('JetBrains Mono'), 'ui-monospace', 'monospace']

INK, INK_D = '#16181d', '#e8e7e3'
MUTED, MUTED_D = '#5d636f', '#9da2ac'
LINE, LINE_D = '#e2dfd8', '#2a2e35'
PAPER, PAPER_D = '#f6f5f1', '#111316'
CARD, CARD_D = '#ffffff', '#181b20'

THEME = gr.themes.Base(font=FONT, font_mono=MONO, radius_size=gr.themes.sizes.radius_sm,
                       text_size=gr.themes.sizes.text_md, neutral_hue='stone').set(
    body_background_fill=PAPER, body_background_fill_dark=PAPER_D,
    body_text_color=INK, body_text_color_dark=INK_D,
    body_text_color_subdued=MUTED, body_text_color_subdued_dark=MUTED_D,
    background_fill_primary=CARD, background_fill_primary_dark=CARD_D,
    background_fill_secondary=PAPER, background_fill_secondary_dark=PAPER_D,
    border_color_primary=LINE, border_color_primary_dark=LINE_D,
    block_background_fill=CARD, block_background_fill_dark=CARD_D,
    block_border_color=LINE, block_border_color_dark=LINE_D,
    block_border_width='1px', block_shadow='none', block_shadow_dark='none', block_radius='10px',
    block_label_background_fill='transparent', block_label_background_fill_dark='transparent',
    block_label_text_color=MUTED, block_label_text_color_dark=MUTED_D, block_label_border_width='0',
    block_label_text_weight='500', block_title_text_color=MUTED, block_title_text_color_dark=MUTED_D,
    block_title_text_weight='500',
    input_background_fill=CARD, input_background_fill_dark='#14171b',
    input_border_color=LINE, input_border_color_dark=LINE_D,
    input_border_color_focus=INK, input_border_color_focus_dark=INK_D,
    input_shadow='none', input_shadow_dark='none', input_shadow_focus='none', input_shadow_focus_dark='none',
    button_primary_background_fill=INK, button_primary_background_fill_dark=INK_D,
    button_primary_background_fill_hover='#2c3039', button_primary_background_fill_hover_dark='#ffffff',
    button_primary_text_color='#ffffff', button_primary_text_color_dark='#111316',
    button_primary_border_color=INK, button_primary_border_color_dark=INK_D,
    button_secondary_background_fill=CARD, button_secondary_background_fill_dark=CARD_D,
    button_secondary_background_fill_hover=PAPER, button_secondary_background_fill_hover_dark='#20242a',
    button_secondary_border_color=LINE, button_secondary_border_color_dark=LINE_D,
    button_secondary_text_color=INK, button_secondary_text_color_dark=INK_D,
    button_primary_shadow='none', button_secondary_shadow='none', button_border_width='1px',
    color_accent=INK, color_accent_soft='#ecebe6', color_accent_soft_dark='#22262c',
    slider_color=INK, slider_color_dark=INK_D, loader_color=INK, loader_color_dark=INK_D,
    link_text_color='#1f5fa8', link_text_color_dark='#79a8e6',
)

HEAD = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,500;8..60,600'
        '&display=swap" rel="stylesheet">'
        # Gradio prefixes rules in `css` with its own container class, so rules for its outer layout go here
        '<style>@media (max-width:640px){.gradio-container .main.fillable{padding-left:0!important;'
        'padding-right:0!important}}</style>')

CSS = """
:root{--rd-ink:#16181d;--rd-muted:#5d636f;--rd-line:#e2dfd8;--rd-paper:#f6f5f1;--rd-card:#fff;
 --rd-ai:#b5461d;--rd-ai-soft:rgba(197,84,38,.13);--rd-hu:#1f5fa8;--rd-hu-soft:rgba(43,108,176,.13);
 --rd-mid:#8a6d1f;--rd-mid-soft:rgba(160,125,30,.14)}
.dark{--rd-ink:#e8e7e3;--rd-muted:#9da2ac;--rd-line:#2a2e35;--rd-paper:#111316;--rd-card:#181b20;
 --rd-ai:#ef8b5f;--rd-ai-soft:rgba(239,139,95,.16);--rd-hu:#7eacea;--rd-hu-soft:rgba(126,172,234,.16);
 --rd-mid:#d9b45a;--rd-mid-soft:rgba(217,180,90,.15)}
.gradio-container{width:100%!important;max-width:1160px!important;margin:0 auto!important;padding:0 16px!important}
.rd-act{align-self:flex-end!important;height:46px!important;max-height:46px!important;margin-bottom:1px}
.rd-controls{align-items:flex-end!important}
.rd-serif{font-family:'Source Serif 4',Georgia,'Hind Siliguri',serif}

/* header */
.rd-top{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:20px 0 14px;border-bottom:1px solid var(--rd-line)}
.rd-brand{display:flex;align-items:center;gap:12px}
.rd-logo{width:34px;height:34px;color:var(--rd-ink)}
.rd-name{font-weight:650;font-size:1.12rem;letter-spacing:-.01em}
.rd-tagline{font-size:.82rem;color:var(--rd-muted)}
.rd-badge{font-size:.72rem;letter-spacing:.06em;text-transform:uppercase;color:var(--rd-muted);border:1px solid var(--rd-line);border-radius:999px;padding:4px 10px;white-space:nowrap}
.rd-hero{padding:34px 0 22px;max-width:760px}
.rd-hero h1{font-family:'Source Serif 4',Georgia,'Hind Siliguri',serif;font-weight:600;font-size:2.2rem;line-height:1.15;letter-spacing:-.015em;margin:0 0 12px}
.rd-hero p{color:var(--rd-muted);font-size:1.02rem;line-height:1.6;margin:0}
.rd-hero .rd-bn{margin-top:8px;font-size:.98rem}

/* tabs */
[role="tablist"]{border-bottom:1px solid var(--rd-line)!important;gap:4px}
button[role="tab"]{font-weight:500!important;color:var(--rd-muted)!important;padding:10px 14px!important;border:0!important;background:transparent!important}
button[role="tab"][aria-selected="true"]{color:var(--rd-ink)!important;box-shadow:inset 0 -2px 0 var(--rd-ink)!important}

/* section labels */
.rd-h{display:flex;align-items:baseline;justify-content:space-between;gap:12px;margin:6px 0 2px}
.rd-h h3{font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;color:var(--rd-muted);font-weight:600;margin:0}
.rd-h span{font-size:.82rem;color:var(--rd-muted)}
.rd-count{font-size:.82rem;color:var(--rd-muted);padding:2px 2px 0}
.rd-count b{color:var(--rd-ink);font-weight:600}
.rd-count .rd-warn{color:var(--rd-mid)}
#rd-input textarea{font-size:1.02rem!important;line-height:1.75!important}

/* sample buttons */
.rd-samples{gap:8px!important;flex-wrap:wrap!important}
.rd-samples button{flex:0 0 auto!important;min-width:0!important;font-weight:500!important;font-size:.84rem!important;padding:6px 12px!important;border-radius:999px!important}

/* result card */
.rd-result{border:1px solid var(--rd-line);border-radius:10px;background:var(--rd-card);padding:22px 22px 18px;min-height:340px}
.rd-empty{display:flex;flex-direction:column;justify-content:center;min-height:300px;color:var(--rd-muted);gap:10px}
.rd-empty svg{width:40px;height:40px;opacity:.5}
.rd-err svg{color:var(--rd-ai);opacity:.9} .rd-err .rd-eyebrow{color:var(--rd-ai)}
.rd-eyebrow{font-size:.74rem;letter-spacing:.08em;text-transform:uppercase;color:var(--rd-muted);font-weight:600}
.rd-verdict{font-family:'Source Serif 4',Georgia,'Hind Siliguri',serif;font-size:1.9rem;font-weight:600;line-height:1.15;margin:8px 0 2px}
.rd-verdict-bn{font-size:1rem;color:var(--rd-muted)}
.rd-prob{display:flex;align-items:baseline;gap:6px;margin:20px 0 8px}
.rd-num{font-size:2.6rem;font-weight:650;letter-spacing:-.03em;line-height:1;font-variant-numeric:tabular-nums}
.rd-pct{font-size:1.2rem;font-weight:600}
.rd-prob-l{font-size:.85rem;color:var(--rd-muted);margin-left:6px}
.rd-meter{position:relative;height:8px;border-radius:4px;background:var(--rd-line);overflow:hidden}
.rd-meter i{position:absolute;left:0;top:0;bottom:0;border-radius:4px}
.rd-meter b{position:absolute;left:50%;top:-3px;bottom:-3px;width:2px;background:var(--rd-card)}
.rd-scale{display:flex;justify-content:space-between;font-size:.75rem;color:var(--rd-muted);margin-top:6px}
.rd-agree{margin-top:18px;padding-top:14px;border-top:1px solid var(--rd-line);font-size:.9rem}
.rd-notes{margin:12px 0 0;padding:0;list-style:none;display:flex;flex-direction:column;gap:6px}
.rd-notes li{font-size:.84rem;line-height:1.45;padding:8px 10px;border-radius:6px;background:var(--rd-mid-soft);color:var(--rd-ink)}
.rd-is-ai .rd-verdict{color:var(--rd-ai)} .rd-is-ai .rd-meter i{background:var(--rd-ai)}
.rd-is-hu .rd-verdict{color:var(--rd-hu)} .rd-is-hu .rd-meter i{background:var(--rd-hu)}
.rd-is-mid .rd-verdict{color:var(--rd-mid)} .rd-is-mid .rd-meter i{background:var(--rd-mid)}

/* tables */
.rd-tablewrap{overflow-x:auto;border:1px solid var(--rd-line);border-radius:10px;background:var(--rd-card)}
.rd-table{width:100%;border-collapse:collapse;font-size:.9rem}
.rd-table th{text-align:left;font-weight:600;font-size:.74rem;letter-spacing:.06em;text-transform:uppercase;color:var(--rd-muted);padding:11px 14px;border-bottom:1px solid var(--rd-line);white-space:nowrap}
.rd-table td{padding:11px 14px;border-bottom:1px solid var(--rd-line);vertical-align:middle}
.rd-table tr:last-child td{border-bottom:0}
.rd-table,.rd-table th,.rd-table td{border-left:0!important;border-right:0!important;border-top:0!important;background:transparent!important}
.rd-table{border:0!important;margin:0!important}
.rd-table tr{border:0!important}
.html-container{padding:0!important}
.rd-table th,.rd-table td{border-bottom:1px solid var(--rd-line)!important}
.rd-table tr:last-child td{border-bottom:0!important}
.gradio-container .prose,.gradio-container .html-container{min-width:0;max-width:100%}
.rd-tablewrap{max-width:100%}
@media (max-width:640px){
 .rd-table th,.rd-table td{padding:10px 10px}.rd-result{min-height:0}
 .rd-bar{min-width:0}.rd-bar span{display:none}.rd-bar em{width:auto}.rd-table{font-size:.86rem}}
.gradio-container .block:has(.rd-tablewrap){min-width:0;max-width:100%;overflow:hidden}
.rd-table .num{font-variant-numeric:tabular-nums;text-align:right;white-space:nowrap}
.rd-table .best{font-weight:650}
.rd-sub{display:block;font-size:.76rem;color:var(--rd-muted);margin-top:2px}
.rd-bar{display:flex;align-items:center;gap:10px;min-width:150px}
.rd-bar span{flex:1;height:6px;border-radius:3px;background:var(--rd-line);position:relative;overflow:hidden}
.rd-bar span i{position:absolute;left:0;top:0;bottom:0;border-radius:3px}
.rd-bar em{font-style:normal;font-variant-numeric:tabular-nums;width:40px;text-align:right;font-size:.86rem}
.rd-pill{display:inline-block;font-size:.76rem;font-weight:600;padding:3px 9px;border-radius:999px;white-space:nowrap}
.rd-pill.ai{color:var(--rd-ai);background:var(--rd-ai-soft)} .rd-pill.hu{color:var(--rd-hu);background:var(--rd-hu-soft)}
.rd-pill.na{color:var(--rd-muted);background:var(--rd-line)}
.rd-row-muted td{color:var(--rd-muted)}
@media (max-width:640px){.rd-hide-sm{display:none}.rd-hero h1{font-size:1.65rem}.rd-badge{display:none}}

/* explanation */
.rd-ev-head{display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px;font-size:.82rem;color:var(--rd-muted);margin-bottom:12px}
.rd-key{display:flex;gap:14px;align-items:center}
.rd-key i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:5px;vertical-align:-1px}
.rd-reading{border:1px solid var(--rd-line);border-radius:10px;background:var(--rd-card);padding:18px 20px;font-size:1.04rem;line-height:2.05}
.rd-reading mark{color:inherit;border-radius:3px;padding:1px 2px}
.rd-ev-cols{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}
@media (max-width:640px){.rd-ev-cols{grid-template-columns:1fr}}
.rd-ev-col{border:1px solid var(--rd-line);border-radius:10px;background:var(--rd-card);padding:14px 16px}
.rd-ev-col h4{margin:0 0 8px;font-size:.78rem;letter-spacing:.06em;text-transform:uppercase;font-weight:600}
.rd-ev-col ol{margin:0;padding-left:20px;font-size:.92rem;line-height:1.85}
.rd-ev-col li span{float:right;font-variant-numeric:tabular-nums;color:var(--rd-muted);font-size:.84rem}

/* prose pages */
.rd-page{max-width:820px;padding:8px 0 24px}
.rd-page h2{font-family:'Source Serif 4',Georgia,'Hind Siliguri',serif;font-weight:600;font-size:1.55rem;margin:28px 0 10px;letter-spacing:-.01em}
.rd-page h3{font-size:1rem;margin:22px 0 6px}
.rd-page p,.rd-page li{line-height:1.65;color:var(--rd-ink)}
.rd-page .rd-lede{color:var(--rd-muted);font-size:1.02rem}
.rd-steps{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:18px 0}
@media (max-width:760px){.rd-steps{grid-template-columns:1fr 1fr}}
.rd-step{border:1px solid var(--rd-line);border-radius:10px;background:var(--rd-card);padding:14px}
.rd-step b{display:block;font-size:.72rem;letter-spacing:.08em;color:var(--rd-muted);margin-bottom:6px}
.rd-step div{font-weight:600;margin-bottom:4px}
.rd-step p{font-size:.85rem;color:var(--rd-muted)!important;margin:0;line-height:1.5!important}
.rd-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}
@media (max-width:760px){.rd-cards{grid-template-columns:1fr}}
.rd-card2{border:1px solid var(--rd-line);border-radius:10px;background:var(--rd-card);padding:16px 18px}
.rd-card2 h3{margin:0 0 6px!important}
.rd-status{white-space:nowrap;display:inline-block;font-size:.72rem;font-weight:600;letter-spacing:.05em;text-transform:uppercase;padding:2px 8px;border-radius:999px;margin-left:8px;vertical-align:2px}
.rd-status.on{color:var(--rd-hu);background:var(--rd-hu-soft)} .rd-status.off{color:var(--rd-mid);background:var(--rd-mid-soft)}
.rd-cite{font-family:'JetBrains Mono',ui-monospace,monospace;font-size:.8rem;white-space:pre-wrap;border:1px solid var(--rd-line);border-radius:10px;background:var(--rd-card);padding:14px 16px;line-height:1.55}
.rd-foot{border-top:1px solid var(--rd-line);margin-top:36px;padding:18px 0 28px;font-size:.8rem;color:var(--rd-muted);display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px}
/* document report */
.rd-stack{display:flex;height:10px;border-radius:5px;overflow:hidden;background:var(--rd-line);margin-top:14px}
.rd-stack i{display:block;height:100%}
.rd-seg-ai{background:var(--rd-ai)} .rd-seg-mid{background:var(--rd-mid)} .rd-seg-hu{background:var(--rd-hu)}
.rd-legend2{display:flex;flex-wrap:wrap;gap:14px;font-size:.82rem;color:var(--rd-muted);margin-top:10px}
.rd-legend2 i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:6px;vertical-align:-1px}
.rd-pass{border:1px solid var(--rd-line);border-left:4px solid var(--rd-line);border-radius:8px;background:var(--rd-card);padding:12px 16px;margin-bottom:10px}
.rd-pass-ai{border-left-color:var(--rd-ai);background:linear-gradient(90deg,var(--rd-ai-soft),transparent 60%),var(--rd-card)}
.rd-pass-mid{border-left-color:var(--rd-mid)}
.rd-pass-hu{border-left-color:var(--rd-hu)}
.rd-pass-h{display:flex;justify-content:space-between;align-items:center;font-size:.8rem;color:var(--rd-muted);margin-bottom:6px;font-weight:600}
.rd-pass-t{font-size:1rem;line-height:1.85}
.rd-pill.mid{color:var(--rd-mid);background:var(--rd-mid-soft)}
#rd-upload{min-height:180px}
/* language switch (segmented control) */
.rd-toprow{border-bottom:1px solid var(--rd-line);align-items:center!important;flex-wrap:nowrap!important}
.rd-toprow .rd-top{border-bottom:0}
.rd-lang{flex-grow:0!important;margin-left:auto!important;background:transparent!important;padding:0!important}
.rd-lang .wrap{display:inline-flex!important;flex-wrap:nowrap!important;gap:2px!important;border:1px solid var(--rd-line);border-radius:999px;padding:3px;background:var(--rd-card)}
.rd-lang label{border:0!important;background:transparent!important;box-shadow:none!important;border-radius:999px!important;padding:5px 14px!important;font-size:.84rem!important;color:var(--rd-muted)!important;cursor:pointer;white-space:nowrap}
.rd-lang label.selected{background:var(--rd-ink)!important;color:var(--rd-paper)!important}
.rd-lang input{display:none!important}
@media (max-width:640px){.rd-toprow .rd-tagline{display:none}.rd-lang label{padding:4px 10px!important}}
"""

LOGO = ('<svg class="rd-logo" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">'
        '<circle cx="16" cy="16" r="14"/><circle cx="16" cy="16" r="9" opacity=".55"/><circle cx="16" cy="16" r="4" opacity=".35"/>'
        '<path d="M16 16 L27 8.5" stroke-width="2"/><circle cx="22.5" cy="11.6" r="1.8" fill="currentColor" stroke="none"/></svg>')

E = html.escape

from i18n import num, t  # noqa: E402

FAMILY = {'Classical ML (lightweight)': 'fam_classic', 'Transformer': 'fam_tr', 'Rewrite-based': 'fam_rw',
          'Char-CNN (from scratch)': 'fam_cnn'}
TRACK = {'Track A': 'track_a', 'Track B': 'track_b'}


def fam(lang, f):
    return t(lang, FAMILY[f]) if f in FAMILY else f


def trk(lang, x):
    return t(lang, TRACK[x]) if x in TRACK else x


def pct(lang, p):
    return num(lang, f'{p * 100:.0f}')


# ------------------------------------------------------------------ views
def header(name, lang):
    return (f'<header class="rd-top"><div class="rd-brand">{LOGO}<div><div class="rd-name">{E(name)}</div>'
            f'<div class="rd-tagline">{E(t(lang, "tagline"))}</div></div></div>'
            f'<div class="rd-badge">{E(t(lang, "badge"))}</div></header>')


def hero(lang):
    return f'<section class="rd-hero"><h1>{E(t(lang, "hero_title"))}</h1><p>{E(t(lang, "hero_text"))}</p></section>'


def section(title, right=''):
    return f'<div class="rd-h"><h3>{E(title)}</h3><span>{E(right)}</span></div>'


def word_count(n, lang, short=100):
    if n == 0:
        return f'<div class="rd-count">{t(lang, "words_zero")}</div>'
    warn = f'<span class="rd-warn">{t(lang, "words_short")}</span>' if n < short else ''
    return f'<div class="rd-count"><b>{t(lang, "words_n", n=n)}</b>{warn}</div>'


def empty_result(lang):
    return ('<div class="rd-result rd-empty"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">'
            f'<path d="M4 6h16M4 12h10M4 18h7"/></svg><div class="rd-eyebrow">{t(lang, "result")}</div>'
            f'<div>{t(lang, "empty")}</div></div>')


def error_card(message, lang):
    title = 'Could not check this text' if lang == 'en' else 'লেখাটি যাচাই করা যায়নি'
    return ('<div class="rd-result rd-empty rd-err"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">'
            '<circle cx="12" cy="12" r="9"/><path d="M12 7v6M12 16.5v.5"/></svg>'
            f'<div class="rd-eyebrow">{title}</div><div>{E(message)}</div></div>')


def band(p):
    return 'ai' if p >= 0.6 else 'hu' if p <= 0.4 else 'mid'


BAND_LABEL = {'ai': 'likely_ai', 'hu': 'likely_hu', 'mid': 'inconclusive'}


def notes_html(notes):
    return f'<ul class="rd-notes">{"".join(f"<li>{E(n)}</li>" for n in notes)}</ul>' if notes else ''


def result(p, model_name, agree_text, notes, lang):
    kind = band(p)
    return f"""
<div class="rd-result rd-is-{kind}">
  <div class="rd-eyebrow">{t(lang, 'result')} &middot; {E(model_name)}</div>
  <div class="rd-verdict">{t(lang, BAND_LABEL[kind])}</div>
  <div class="rd-prob"><span class="rd-num">{pct(lang, p)}</span><span class="rd-pct">%</span>
    <span class="rd-prob-l">{t(lang, 'prob_label')}</span></div>
  <div class="rd-meter"><i style="width:{p * 100:.1f}%"></i><b></b></div>
  <div class="rd-scale"><span>{t(lang, 'human')}</span><span>{num(lang, 50)}%</span><span>{t(lang, 'ai')}</span></div>
  <div class="rd-agree">{agree_text}</div>
  {notes_html(notes)}
</div>"""


def doc_summary(shares, mean_p, n_pass, n_words, model_name, notes, lang):
    """shares: dict ai/mid/hu -> share of words."""
    kind = 'ai' if shares['ai'] >= 0.5 else 'mid' if shares['ai'] + shares['mid'] >= 0.5 else 'hu'
    bar = ''.join(f'<i class="rd-seg-{k}" style="width:{shares[k] * 100:.2f}%"></i>' for k in ('ai', 'mid', 'hu'))
    legend = ''.join(f'<span><i class="rd-seg-{k}"></i>{t(lang, "leg_" + k)} {pct(lang, shares[k])}%</span>'
                     for k in ('ai', 'mid', 'hu'))
    return f"""
<div class="rd-result rd-is-{kind}">
  <div class="rd-eyebrow">{t(lang, 'doc_report')}</div>
  <div class="rd-prob" style="margin-top:12px"><span class="rd-num">{pct(lang, shares['ai'])}</span><span class="rd-pct">%</span>
    <span class="rd-prob-l">{t(lang, 'doc_headline')}</span></div>
  <div class="rd-stack">{bar}</div>
  <div class="rd-legend2">{legend}</div>
  <div class="rd-agree">{t(lang, 'doc_meta', p=n_pass, w=n_words, d=E(model_name))}<br>
    <span class="rd-sub" style="display:inline">{t(lang, 'mean_p', m=pct(lang, mean_p))}</span></div>
  {notes_html(notes)}
</div>"""


def passages_view(passages, probs, lang):
    items = []
    for i, (txt, p) in enumerate(zip(passages, probs), 1):
        k = band(p)
        items.append(f'<div class="rd-pass rd-pass-{k}"><div class="rd-pass-h"><span>¶{num(lang, i)}</span>'
                     f'<span class="rd-pill {k}">{pct(lang, p)}% {t(lang, "ai")}</span></div>'
                     f'<div class="rd-pass-t">{E(txt)}</div></div>')
    return f'<div class="rd-count" style="margin-bottom:10px">{t(lang, "report_hint")}</div>' + ''.join(items)


def agreement_table(rows, lang):
    """rows: dicts with name, track, family, p (or None), status."""
    body = []
    for r in rows:
        name = t(lang, 'trackb_name') if r['track'] == 'Track B' and r['p'] is None else r['name']
        first = f'<td>{E(name)}<span class="rd-sub">{E(trk(lang, r["track"]))}</span></td>'
        second = f'<td class="rd-hide-sm">{E(fam(lang, r["family"]))}</td>'
        if r['p'] is None:
            status = t(lang, 'in_dev') if r['status'] == 'In development' else r['status']
            body.append(f'<tr class="rd-row-muted">{first}{second}<td>&mdash;</td>'
                        f'<td><span class="rd-pill na">{E(status)}</span></td></tr>')
            continue
        ai = r['p'] >= 0.5
        color = 'var(--rd-ai)' if ai else 'var(--rd-hu)'
        body.append(
            f'<tr>{first}{second}<td><div class="rd-bar"><span><i style="width:{r["p"] * 100:.1f}%;background:{color}"></i></span>'
            f'<em>{pct(lang, r["p"])}%</em></div></td>'
            f'<td><span class="rd-pill {"ai" if ai else "hu"}">{t(lang, "v_ai" if ai else "v_hu")}</span></td></tr>')
    return (f'<div class="rd-tablewrap"><table class="rd-table"><thead><tr><th>{t(lang, "th_detector")}</th>'
            f'<th class="rd-hide-sm">{t(lang, "th_type")}</th><th>{t(lang, "th_p")}</th><th>{t(lang, "th_verdict")}</th>'
            '</tr></thead><tbody>' + ''.join(body) + '</tbody></table></div>')


def evidence(text, scores, method, lang):
    s = dict(scores)
    top = max((abs(v) for v in s.values()), default=0) or 1.0
    parts = []
    for w in text.split():
        v = s.get(w, 0.0)
        a = min(abs(v) / top, 1.0)
        if a < 0.06:
            parts.append(E(w))
            continue
        rgb = '197,84,38' if v > 0 else '43,108,176'
        parts.append(f'<mark style="background:rgba({rgb},{0.10 + 0.5 * a:.2f})" title="{v:+.3f}">{E(w)}</mark>')
    pos = [(w, v) for w, v in scores if v > 0][:10]
    neg = [(w, v) for w, v in scores if v < 0][:10]
    col = lambda title, items, var: (
        f'<div class="rd-ev-col"><h4 style="color:var({var})">{title}</h4><ol>'
        + ''.join(f'<li>{E(w)}<span>{v:+.3f}</span></li>' for w, v in items) + '</ol></div>')
    return (f'<div class="rd-ev-head"><span>{E(method)}</span><span class="rd-key">'
            f'<span><i style="background:rgba(197,84,38,.55)"></i>{t(lang, "to_ai")}</span>'
            f'<span><i style="background:rgba(43,108,176,.55)"></i>{t(lang, "to_hu")}</span></span></div>'
            f'<div class="rd-reading">{" ".join(parts)}</div>'
            f'<div class="rd-ev-cols">{col(t(lang, "ev_ai"), pos, "--rd-ai")}{col(t(lang, "ev_hu"), neg, "--rd-hu")}</div>')


def metric_table(df, best_cols=()):
    """A pandas table rendered in the page style; the best value of each best_cols column is bold."""
    head = ''.join(f'<th class="{"num" if i else ""}">{E(str(c))}</th>' for i, c in enumerate(df.columns))
    best = {c: df[c].max() for c in best_cols if c in df}
    rows = []
    for _, r in df.iterrows():
        cells = []
        for i, c in enumerate(df.columns):
            v = r[c]
            if i == 0:
                cells.append(f'<td>{E(str(v))}</td>')
            else:
                txt = '&mdash;' if v != v else f'{v:.3f}'
                cells.append(f'<td class="num{" best" if c in best and v == best[c] else ""}">{txt}</td>')
        rows.append('<tr>' + ''.join(cells) + '</tr>')
    return f'<div class="rd-tablewrap"><table class="rd-table"><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'


def footer(left, lang):
    return f'<div class="rd-foot"><span>{left}</span><span>{t(lang, "footer")}</span></div>'
