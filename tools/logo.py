"""Logo / favicon (since 2026-12-12 evening): sharp monogram instead of the laurel wreath ("looked like a game").

The letters are the website font (Public Sans, variable) converted to outlines, so the SVG needs no font file.
Rendered with headless Chrome via linkedin_thumbnail.render, no extra installs.

    python tools/logo.py sheet OUT_DIR      # compare variants A/B/C, green + night blue, large + small
    python tools/logo.py final A            # assets/favicon.svg, favicon-48.png, apple-touch-icon.png, logo-night.svg
"""
import pathlib
import sys

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from linkedin_thumbnail import render  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT = ROOT / "assets" / "fonts" / "publicsans-latin.woff2"

THEMES = {
    "green": {"tile": "#143d32", "ink": "#ffffff", "signal": "#8ad6b4", "page": "#fbfbf9", "page_ink": "#0e1512"},
    "night": {"tile": "#5fb4ff", "ink": "#070b14", "signal": "#070b14", "page": "#070b14", "page_ink": "#e6edf7"},
}


def letters(text, weight, size, x, baseline, tracking=-0.02):
    """Outline path of `text` in Public Sans at `weight`, cap height scaled to `size` px."""
    font = instantiateVariableFont(TTFont(FONT), {"wght": weight})
    gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
    cap = font["OS/2"].sCapHeight
    k = size / cap
    pen = SVGPathPen(gs)
    for ch in text:
        name = cmap[ord(ch)]
        gs[name].draw(TransformPen(pen, (k, 0, 0, -k, x, baseline)))
        x += hmtx[name][0] * k + tracking * size * 1.4
    return pen.getCommands(), x


def width_of(text, weight, size, tracking=-0.02):
    _, end = letters(text, weight, size, 0, 0, tracking)
    return end - tracking * size * 1.4


def mark(variant, t):
    """512x512 SVG body. A = monogram on a square tile, B = monogram in crop marks, C = monogram + signal bar."""
    th = THEMES[t]
    if variant == "A":
        cap = 196
        w = width_of("ES", 760, cap)
        d, _ = letters("ES", 760, cap, (512 - w) / 2, 256 + cap / 2)
        return (f'<rect width="512" height="512" rx="56" fill="{th["tile"]}"/>'
                f'<path d="{d}" fill="{th["ink"]}"/>')
    if variant == "B":
        cap = 188
        w = width_of("ES", 700, cap)
        d, _ = letters("ES", 700, cap, (512 - w) / 2, 256 + cap / 2)
        s, a, m = 26, 112, 40   # stroke, arm length, margin: the "Fig." corner marks of the website
        corners = "".join(
            f'<path d="M{x0} {y0 + dy * a} V{y0} H{x0 + dx * a}" fill="none" stroke="{th["ink"]}" stroke-width="{s}"/>'
            for x0, y0, dx, dy in ((m, m, 1, 1), (512 - m, m, -1, 1), (m, 512 - m, 1, -1), (512 - m, 512 - m, -1, -1)))
        return (f'<rect width="512" height="512" rx="56" fill="{th["tile"]}"/>{corners}'
                f'<path d="{d}" fill="{th["ink"]}"/>')
    cap = 196
    w = width_of("ES", 760, cap)
    x0 = (512 - w) / 2
    d, _ = letters("ES", 760, cap, x0, 236 + cap / 2)
    bar = f'<rect x="{x0:.1f}" y="{236 + cap / 2 + 34:.1f}" width="{w:.1f}" height="22" fill="{th["signal"]}"/>'
    if t == "green":
        bar = bar.replace(th["signal"], "#8ad6b4")
    return (f'<rect width="512" height="512" rx="56" fill="{th["tile"]}"/>'
            f'<path d="{d}" fill="{th["ink"]}"/>{bar}')


def svg(variant, t):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{mark(variant, t)}</svg>\n'


def sized(variant, t, px):
    return svg(variant, t).replace("<svg ", f'<svg width="{px}" height="{px}" ', 1)


def sheet(out_dir):
    names = {"A": "Monogramm", "B": "Monogramm im Rahmen", "C": "Monogramm mit Signalbalken"}
    rows = []
    for v in "ABC":
        cells = []
        for t in ("green", "night"):
            th = THEMES[t]
            cells.append(
                f"<div style='background:{th['page']};color:{th['page_ink']};padding:22px 26px;display:flex;gap:22px;align-items:center;flex:1'>"
                f"{sized(v, t, 150)}{sized(v, t, 64)}{sized(v, t, 32)}{sized(v, t, 16)}"
                f"<div style='display:flex;align-items:center;gap:10px;font:600 19px Segoe UI'>{sized(v, t, 26)}Ephraim Stiefel</div></div>")
        rows.append(f"<div style='display:flex;align-items:stretch'><div style='width:150px;padding:22px;font:600 20px Segoe UI'>"
                    f"{v}<br><span style='font-weight:400;font-size:15px'>{names[v]}</span></div>{''.join(cells)}</div>")
    html = "<html><body style='margin:0;background:#fff'>" + "".join(rows) + "</body></html>"
    render(html, str(pathlib.Path(out_dir) / "logo-varianten.png"), 1700, 3 * 194)


def final(variant):
    a = ROOT / "assets"
    (a / "favicon.svg").write_text(svg(variant, "green"), encoding="utf-8")
    (a / "logo-night.svg").write_text(svg(variant, "night"), encoding="utf-8")
    for name, px in (("favicon-48.png", 48), ("apple-touch-icon.png", 180)):
        render(f"<html><body style='margin:0;background:transparent'>{sized(variant, 'green', px)}</body></html>",
               str(a / name), px, px)
    print("favicon.svg, logo-night.svg, favicon-48.png, apple-touch-icon.png")


if __name__ == "__main__":
    if sys.argv[1] == "sheet":
        sheet(sys.argv[2])
    else:
        final(sys.argv[2])
