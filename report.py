"""PDF report (WeasyPrint renders Bangla correctly; the font is bundled in assets/fonts)."""
import datetime as dt
import html
import tempfile
import time
import uuid
from pathlib import Path

from i18n import num, t

FONTS = Path(__file__).resolve().parent / 'assets' / 'fonts'
OUT_DIR = Path(tempfile.gettempdir()) / 'banglaraidar_reports'
KEEP_SECONDS = 1800          # reports are deleted after 30 minutes


def _purge():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for f in OUT_DIR.glob('*.pdf'):
        try:
            if time.time() - f.stat().st_mtime > KEEP_SECONDS:
                f.unlink()
        except Exception:
            pass


E = html.escape
COL = {'ai': '#b5461d', 'mid': '#8a6d1f', 'hu': '#1f5fa8'}
BG = {'ai': 'rgba(197,84,38,.10)', 'mid': 'rgba(160,125,30,.08)', 'hu': '#ffffff'}


def _band(p):
    return 'ai' if p >= 0.6 else 'hu' if p <= 0.4 else 'mid'


def build_pdf(lang, source, model_name, passages, probs, shares, mean_p, notes):
    """Returns the path of a PDF file, or None if WeasyPrint is not available."""
    try:
        from weasyprint import HTML
    except Exception:
        return None
    p100 = lambda x: num(lang, f'{x * 100:.0f}')
    words = sum(len(p.split()) for p in passages)
    bar = ''.join(f'<span style="width:{shares[k] * 100:.2f}%;background:{COL[k]}"></span>' for k in ('ai', 'mid', 'hu'))
    legend = ' &nbsp; '.join(f'<b style="color:{COL[k]}">&#9632;</b> {t(lang, "leg_" + k)} {p100(shares[k])}%'
                             for k in ('ai', 'mid', 'hu'))
    rows = ''.join(
        f'<div class="p" style="border-left-color:{COL[_band(pr)]};background:{BG[_band(pr)]}">'
        f'<div class="ph"><span>{t(lang, "r_passage", i=i)}</span><span style="color:{COL[_band(pr)]}">{p100(pr)}% {t(lang, "ai")}</span></div>'
        f'{E(txt)}</div>' for i, (txt, pr) in enumerate(zip(passages, probs), 1))
    note_html = ''.join(f'<li>{E(n)}</li>' for n in notes)
    doc = f"""<html><head><meta charset="utf-8"><style>
@font-face{{font-family:H;src:url('{(FONTS / "HindSiliguri-400.ttf").as_uri()}');font-weight:400}}
@font-face{{font-family:H;src:url('{(FONTS / "HindSiliguri-600.ttf").as_uri()}');font-weight:600}}
@page{{size:A4;margin:18mm 16mm 18mm 16mm;@bottom-center{{content:counter(page);font:9pt H;color:#777}}}}
body{{font-family:H;font-size:10.5pt;color:#16181d;line-height:1.6}}
h1{{font-size:18pt;margin:0 0 2mm;font-weight:600}} .meta{{color:#5d636f;font-size:9.5pt}}
.box{{border:1px solid #e2dfd8;border-radius:3mm;padding:5mm 6mm;margin:6mm 0}}
.big{{font-size:30pt;font-weight:600;line-height:1}} .bar{{display:flex;height:3mm;border-radius:1.5mm;overflow:hidden;margin:4mm 0 2mm;background:#e2dfd8}}
.bar span{{display:block;height:100%}} .p{{border:1px solid #e2dfd8;border-left:1.2mm solid;border-radius:2mm;padding:3mm 4mm;margin:0 0 3mm;page-break-inside:avoid}}
.ph{{display:flex;justify-content:space-between;font-size:9pt;font-weight:600;color:#5d636f;margin-bottom:1mm}}
ul{{margin:2mm 0 0;padding-left:5mm;font-size:9.5pt}} .small{{font-size:8.5pt;color:#5d636f}}
</style></head><body>
<h1>{t(lang, 'r_title')}</h1>
<div class="meta">{t(lang, 'r_file')}: {E(source)} &nbsp;·&nbsp; {t(lang, 'r_date')}: {num(lang, dt.date.today().isoformat())}
 &nbsp;·&nbsp; {t(lang, 'r_detector')}: {E(model_name)}</div>
<div class="box"><span class="big">{p100(shares['ai'])}%</span> {t(lang, 'doc_headline')}
 <div class="bar">{bar}</div><div class="small">{legend}</div>
 <div class="small" style="margin-top:2mm">{t(lang, 'doc_meta', p=len(passages), w=words, d=E(model_name))} · {t(lang, 'mean_p', m=p100(mean_p))}</div>
 {f'<ul>{note_html}</ul>' if notes else ''}</div>
{rows}
<p class="small" style="margin-top:6mm">{t(lang, 'r_method')}</p>
<p class="small"><b>{t(lang, 'r_disclaimer')}</b></p>
</body></html>"""
    _purge()
    out = OUT_DIR / f'BanglaRAiDAR-report-{uuid.uuid4().hex[:8]}.pdf'
    HTML(string=doc).write_pdf(out)
    return str(out)
