"""LinkedIn Featured thumbnail (1200x627) and emblem drafts for the website link.

The laurel wreath is copied from the PhysioLaurel logo (Physio/Anatomy/docs/marke/logo_pt_3.svg,
own drawing). The centre motif replaces the Aesculapian staff with a business symbol.
Rendered with headless Chrome, no extra installs.

    python tools/linkedin_thumbnail.py drafts OUT_DIR    # three emblem variants side by side
    python tools/linkedin_thumbnail.py final [ZOOM PAD]  # assets/linkedin-featured.png = screenshot of the real hero (index.html)
    python tools/linkedin_thumbnail.py favicon V         # assets/favicon.svg, favicon-48.png, apple-touch-icon.png
"""
import math
import pathlib
import subprocess
import sys
import tempfile

GREEN = "#143d32"   # website --accent
WHITE = "#ffffff"
MINT = "#5cc99a"    # light leaf green, the PT colour of the Physio logo lifted for the dark green ground
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
ROOT = pathlib.Path(__file__).resolve().parent.parent

WREATH = '<g transform="translate(-25.6 -25.6) scale(1.1)"><g fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"><path d="M274.6 388.7A134 134 0 0 1 201.5 133.6"/><path d="M237.4 388.7A134 134 0 0 0 310.5 133.6"/></g><g fill="{c}"><path d="M220.4 385.2C203.3 372.9 183.5 380.7 174 397.3C190.4 407.1 211.5 404.3 220.4 385.2Z"/><path d="M206.4 380.5C210.4 361.5 196.5 347.7 179 345.8C176.8 363.3 187 380 206.4 380.5Z"/><path d="M176.2 363.7C164.7 346 143.4 346.2 128.5 358.2C140.3 373.3 161 378.3 176.2 363.7Z"/><path d="M164.8 354.2C175.5 338 167.5 320.1 151.8 312C143.4 327.5 146.9 346.8 164.8 354.2Z"/><path d="M142.8 327.6C138.4 307 118.5 299.5 100.2 305.3C105.8 323.7 123.3 335.8 142.8 327.6Z"/><path d="M135.5 314.7C151.3 303.4 150.3 283.8 138.6 270.6C125.2 282.1 121.5 301.3 135.5 314.7Z"/><path d="M124.5 282C127.9 261.1 112.1 247 92.9 245.8C91.5 264.9 103.5 282.5 124.5 282Z"/><path d="M122.5 267.3C141.3 262.4 147.4 243.8 141.3 227.3C124.6 233.2 114.2 249.7 122.5 267.3Z"/><path d="M124 232.8C134.7 214.6 125 195.7 107.6 187.7C99.4 205 104.2 225.7 124 232.8Z"/><path d="M127.4 218.4C146.7 220.6 159.1 205.5 159.3 187.9C141.7 187.3 126 199 127.4 218.4Z"/><path d="M141.3 186.8C157.8 173.6 155.6 152.5 142.2 138.8C128.3 151.9 125.3 173 141.3 186.8Z"/><path d="M149.6 174.5C166.8 183.6 183.8 173.9 190.4 157.6C174.2 150.7 155.3 156 149.6 174.5Z"/><path d="M174 150C194.1 143.8 199.7 123.2 192.2 105.6C174.4 112.9 164 131.4 174 150Z"/><path d="M186.2 141.6C198.9 156.3 218.3 153.4 230.3 140.5C217.7 128.3 198.2 126.4 186.2 141.6Z"/><path d="M201.5 133.6C218.5 142 234.9 132.2 241 116C224.9 109.7 206.6 115.3 201.5 133.6Z"/><path d="M291.6 385.2C300.5 404.3 321.6 407.1 338 397.3C328.5 380.7 308.7 372.9 291.6 385.2Z"/><path d="M305.6 380.5C325 380 335.2 363.3 333 345.8C315.5 347.7 301.6 361.5 305.6 380.5Z"/><path d="M335.8 363.7C351 378.3 371.7 373.3 383.5 358.2C368.6 346.2 347.3 346 335.8 363.7Z"/><path d="M347.2 354.2C365.1 346.8 368.6 327.5 360.2 312C344.5 320.1 336.5 338 347.2 354.2Z"/><path d="M369.2 327.6C388.7 335.8 406.2 323.7 411.8 305.3C393.5 299.5 373.6 307 369.2 327.6Z"/><path d="M376.5 314.7C390.5 301.3 386.8 282.1 373.4 270.6C361.7 283.8 360.7 303.4 376.5 314.7Z"/><path d="M387.5 282C408.5 282.5 420.5 264.9 419.1 245.8C399.9 247 384.1 261.1 387.5 282Z"/><path d="M389.5 267.3C397.8 249.7 387.4 233.2 370.7 227.3C364.6 243.8 370.7 262.4 389.5 267.3Z"/><path d="M388 232.8C407.8 225.7 412.6 205 404.4 187.7C387 195.7 377.3 214.6 388 232.8Z"/><path d="M384.6 218.4C386 199 370.3 187.3 352.7 187.9C352.9 205.5 365.3 220.6 384.6 218.4Z"/><path d="M370.7 186.8C386.7 173 383.7 151.9 369.8 138.8C356.4 152.5 354.2 173.6 370.7 186.8Z"/><path d="M362.4 174.5C356.7 156 337.8 150.7 321.6 157.6C328.2 173.9 345.2 183.6 362.4 174.5Z"/><path d="M338 150C348 131.4 337.6 112.9 319.8 105.6C312.3 123.2 317.9 143.8 338 150Z"/><path d="M325.8 141.6C313.8 126.4 294.3 128.3 281.7 140.5C293.7 153.4 313.1 156.3 325.8 141.6Z"/><path d="M310.5 133.6C305.4 115.3 287.1 109.7 271 116C277.1 132.2 293.5 142 310.5 133.6Z"/></g></g>'


def r(n):
    return round(n, 1)


def centre_arrow():
    """V1: the staff becomes an arrow, the two snakes become circuit traces branching off it, ending in nodes."""
    out = [f'<path d="M256 340 L256 196" stroke="{MINT}" stroke-width="20" stroke-linecap="round"/>',
           f'<path d="M256 152 L288 202 L224 202 Z" fill="{MINT}" stroke="{MINT}" stroke-width="8" stroke-linejoin="round"/>']
    for s in (1, -1):
        for y in (324, 266):
            x = 256 + s * 36
            out.append(f'<path d="M256 {y} L{x} {y - 36} L{x} {y - 56}" fill="none" stroke="{WHITE}" '
                       f'stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
            out.append(f'<circle cx="{x}" cy="{y - 58}" r="10" fill="{WHITE}" stroke="{GREEN}" stroke-width="4"/>')
    return "".join(out)


def centre_pixels():
    """V2: scattered pixels (old way of working) turn into one rising line (transformation)."""
    out = []
    cells = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (2, 1), (1, 2), (3, 0)]
    size, gap, x0, y0 = 24, 9, 178, 312
    for i, (cx, cy) in enumerate(cells):
        s = size - i * 1.4
        x = x0 + cx * (size + gap)
        y = y0 - cy * (size + gap)
        out.append(f'<rect x="{r(x)}" y="{r(y)}" width="{r(s)}" height="{r(s)}" rx="3" fill="{WHITE}"/>')
    curve = "M206 300 C246 300 262 266 276 238 C286 218 294 206 306 198"
    out.append(f'<path d="{curve}" fill="none" stroke="{GREEN}" stroke-width="30" stroke-linecap="round"/>')
    out.append(f'<path d="{curve}" fill="none" stroke="{MINT}" stroke-width="18" stroke-linecap="round"/>')
    out.append(f'<path d="M328 182 L318 220 L292 192 Z" fill="{MINT}" stroke="{MINT}" stroke-width="8" stroke-linejoin="round"/>')
    return "".join(out)


def centre_star():
    """V3: guiding star (strategy) on a ring of connected nodes (AI, network)."""
    out = [f'<circle cx="256" cy="256" r="70" fill="none" stroke="{WHITE}" stroke-width="5"/>']
    nodes = [(256 + 70 * math.cos(math.radians(a)), 256 + 70 * math.sin(math.radians(a))) for a in (45, 135, 225, 315)]
    for x, y in nodes:
        out.append(f'<path d="M{r(x)} {r(y)} L256 256" stroke="{WHITE}" stroke-width="4"/>')
    for x, y in nodes:
        out.append(f'<circle cx="{r(x)}" cy="{r(y)}" r="11" fill="{WHITE}" stroke="{GREEN}" stroke-width="4"/>')
    L, S, k = 112, 78, 13   # long point, short point, waist
    star = (f"M256 {256 - L} Q{256 + k} {256 - k} {256 + S} 256 Q{256 + k} {256 + k} 256 {256 + L} "
            f"Q{256 - k} {256 + k} {256 - S} 256 Q{256 - k} {256 - k} 256 {256 - L} Z")
    out.append(f'<path d="{star}" fill="{MINT}" stroke="{GREEN}" stroke-width="7" stroke-linejoin="round"/>')
    return "".join(out)


CENTRES = {1: centre_arrow, 2: centre_pixels, 3: centre_star}


def emblem(v, size, x=0, y=0):
    return (f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="60 60 392 392" '
            f'xmlns="http://www.w3.org/2000/svg">{WREATH.format(c=WHITE)}{CENTRES[v]()}</svg>')


def render(html, out, w, h):
    with tempfile.TemporaryDirectory() as tmp:
        page = pathlib.Path(tmp) / "page.html"
        page.write_text(html, encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp}/p",
                        f"--window-size={w},{h}", f"--screenshot={out}", page.as_uri()], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(out)


BASE = f"<html><body style='margin:0;background:{GREEN};font-family:\"Segoe UI\",system-ui,sans-serif;color:{WHITE}'>"


def drafts(out_dir):
    names = {1: "Pfeil mit Leiterbahnen", 2: "Pixel werden zur Linie", 3: "Leitstern mit Netz"}
    body = []
    for v in (1, 2, 3):
        x = 40 + (v - 1) * 420
        body.append(f"<div style='position:absolute;left:{x}px;top:30px;width:380px'>"
                    f"<svg width='380' height='380'>{emblem(v, 380)}</svg>"
                    f"<div style='display:flex;gap:18px;align-items:center;margin-top:8px'>"
                    f"<svg width='96' height='96'>{emblem(v, 96)}</svg><svg width='48' height='48'>{emblem(v, 48)}</svg>"
                    f"<div style='font-size:22px;font-weight:600'>Variante {v}<br><span style='font-weight:400;font-size:17px;opacity:.8'>{names[v]}</span></div></div></div>")
    render(BASE + "".join(body) + "</body></html>", str(pathlib.Path(out_dir) / "emblem-varianten.png"), 1300, 560)


HERO_CSS = """<style>
header.top, .skip, main > section:not(.hero), footer { display: none !important; }
html { zoom: %s; }
body { overflow: hidden; }
.hero { min-height: 0 !important; padding-top: %spx !important; padding-bottom: 0 !important; }
.in, .line > span, .rv { animation: none !important; opacity: 1 !important; transform: none !important; clip-path: none !important; }
</style>
</head>"""


def final(zoom="0.76", pad="30"):
    """Since 2026-12-12 (evening): a photo of the real website hero, not a rebuild. Ephraim: "look at the website,
    looks better there". Takes index.html (night blue, no logo), hides the header, scales it to 1200x627.
    Served through a throwaway local web server so fonts and relative paths load like on the live site."""
    import functools, http.server, re, threading
    src = (ROOT / "index.html").read_text(encoding="utf-8")
    src = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n', "", src)  # CSP would block the extra <style>
    src = src.replace("</head>", HERO_CSS % (zoom, pad), 1)
    tmp = ROOT / "_linkedin_hero.html"
    tmp.write_text(src, encoding="utf-8")
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    handler.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    out = ROOT / "assets" / "linkedin-featured.png"
    try:
        with tempfile.TemporaryDirectory() as prof:
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={prof}",
                            "--virtual-time-budget=4000", "--window-size=1200,627", f"--screenshot={out}",
                            f"http://127.0.0.1:{srv.server_address[1]}/_linkedin_hero.html"],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        srv.shutdown()
        tmp.unlink()
    print(out)


def shoot(html, out, w, h):
    """Render html (served from the repo root, so assets/ paths and the site font load) to a w x h PNG."""
    import functools, http.server, threading
    tmp = ROOT / "_render_tmp.html"
    tmp.write_text(html, encoding="utf-8")
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    handler.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        with tempfile.TemporaryDirectory() as prof:
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={prof}",
                            "--virtual-time-budget=3000", f"--window-size={w},{h}", f"--screenshot={out}",
                            f"http://127.0.0.1:{srv.server_address[1]}/_render_tmp.html"],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        srv.shutdown()
        tmp.unlink()
    print(out)


def banner():
    """LinkedIn background banner 1584x396 (2026-12-12), same language as the website hero, no photo, no logo.
    LinkedIn lays the profile photo over the bottom left and crops the sides on phones, so the text sits
    centre-right and the left third stays quiet."""
    mono = "ui-monospace,'Cascadia Mono',Consolas,monospace"
    grid = "".join(f"<i style='left:{66 + k * 132}px'></i>" for k in range(12))
    corner = "position:absolute;width:18px;height:18px;border:0 solid #a8dcff;"
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'Public Sans'; font-weight: 100 900; src: url('assets/fonts/publicsans-latin.woff2') format('woff2'); }}
body {{ margin: 0; width: 1584px; height: 396px; position: relative; overflow: hidden; background: #070b14;
  font-family: 'Public Sans', sans-serif; color: #e6edf7; }}
.g i {{ position: absolute; top: 0; bottom: 0; width: 1px; background: rgba(110,165,235,.07); }}
.glow {{ position: absolute; right: -200px; top: -260px; width: 900px; height: 700px;
  background: radial-gradient(closest-side, rgba(15,34,68,.95), rgba(7,11,20,0)); }}
.m {{ font: 13px {mono}; letter-spacing: .1em; color: #9db0c9; text-transform: uppercase; }}
.t {{ position: absolute; left: 594px; top: 92px; }}
h1 {{ margin: 0; font-size: 70px; line-height: 1.02; letter-spacing: -.035em; font-weight: 800; white-space: nowrap; }}
h1 span {{ display: block; font-weight: 300; color: #5fb4ff; margin-top: 4px; }}
.rule {{ position: absolute; left: 594px; right: 66px; top: 286px; border-top: 1px solid rgba(150,195,245,.42); }}
</style></head><body>
<div class="glow"></div><div class="g">{grid}</div>
<div class="m" style="position:absolute;left:66px;top:40px"><b style="color:#5fb4ff;font-weight:400">01</b> &nbsp;Transformation</div>
<div class="m" style="position:absolute;right:66px;top:40px">GVA 46.2044&deg; N / 6.1432&deg; E</div>
<div class="t"><h1>Transformation partner.<span>Digital strategy and AI.</span></h1></div>
<div class="rule"></div>
<div class="m" style="position:absolute;left:594px;top:304px">Process optimization / Data / Margin and profit / AI</div>
<div class="m" style="position:absolute;right:66px;top:304px">ephraim-e-stiefel.github.io</div>
<div style="{corner}right:40px;top:76px;border-width:2px 2px 0 0"></div>
<div style="{corner}right:40px;bottom:40px;border-width:0 2px 2px 0"></div>
</body></html>"""
    shoot(html, str(ROOT / "assets" / "linkedin-banner.png"), 1584, 396)


def final_rebuild():
    """Old version (rebuilt hero, 2026-12-12 afternoon), Ephraim found it "not ideal". Kept for reference."""
    a = ROOT / "assets"
    font = (a / "fonts" / "publicsans-latin.woff2").as_uri()
    photo = (a / "ephraim-stiefel-portrait.jpg").as_uri()
    logo = (a / "favicon.svg").as_uri()
    mono = "ui-monospace,'Cascadia Mono',Consolas,monospace"
    grid = "".join(f"<div style='position:absolute;top:0;bottom:0;left:{60 + i * 120}px;width:1px;background:rgba(110,165,235,.07)'></div>" for i in range(10))
    corner = "position:absolute;width:22px;height:22px;border-color:#a8dcff;border-style:solid;"
    html = ("<html><head><style>@font-face{font-family:'Public Sans';font-weight:100 900;"
            f"src:url('{font}') format('woff2')}}</style></head>"
            f"<body style=\"margin:0;width:1200px;height:627px;position:relative;overflow:hidden;background:#070b14;font-family:'Public Sans',sans-serif;color:#e6edf7\">"
            f"{grid}"
            f"<div style='position:absolute;left:60px;top:52px;display:flex;align-items:center;gap:16px;font-size:30px;font-weight:700;letter-spacing:-.01em'>"
            f"Ephraim Stiefel</div>"
            f"<div style='position:absolute;left:60px;top:200px;font-size:76px;line-height:1.02;letter-spacing:-.035em'>"
            f"<div style='font-weight:800'>Transformation<br>partner.</div>"
            f"<div style='font-weight:300;color:#5fb4ff;margin-top:10px'>Digital strategy and AI.</div></div>"
            f"<div style='position:absolute;left:60px;right:60px;bottom:52px;border-top:1px solid rgba(157,176,201,.35);padding-top:18px;"
            f"display:flex;justify-content:space-between;font:15px {mono};letter-spacing:.06em;color:#9db0c9'>"
            "<span>FIRST CALL IS FREE / EN / FR / DE</span><span>GVA 46.2044&deg; N / 6.1432&deg; E</span></div>"
            "<div style='position:absolute;left:820px;top:120px;width:300px;height:340px'>"
            f"<img src='{photo}' style='position:absolute;inset:18px;width:264px;height:304px;object-fit:cover'>"
            f"<div style='{corner}left:0;top:0;border-width:2px 0 0 2px'></div><div style='{corner}right:0;top:0;border-width:2px 2px 0 0'></div>"
            f"<div style='{corner}left:0;bottom:0;border-width:0 0 2px 2px'></div><div style='{corner}right:0;bottom:0;border-width:0 2px 2px 0'></div>"
            f"<div style='position:absolute;left:18px;top:350px;font:13px {mono};letter-spacing:.08em;color:#9db0c9'>FIG. 01 &nbsp;EPHRAIM STIEFEL, GENEVA</div></div>"
            "</body></html>")
    render(html, str(a / "linkedin-featured.png"), 1200, 627)


def favicon_svg(v):
    """Emblem on a rounded green tile, enlarged so it still reads at 16-32 px."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">'
            f'<rect width="512" height="512" rx="96" fill="{GREEN}"/>'
            f'<g transform="translate(256 256) scale(1.3) translate(-256 -256)">{WREATH.format(c=WHITE)}{CENTRES[v]()}</g></svg>\n')


def favicon(v):
    svg = favicon_svg(v)
    (ROOT / "assets" / "favicon.svg").write_text(svg, encoding="utf-8")
    print(ROOT / "assets" / "favicon.svg")
    for name, px in (("favicon-48.png", 48), ("apple-touch-icon.png", 180)):
        html = f"<html><body style='margin:0;background:transparent'><svg width='{px}' height='{px}'" + svg[4:] + "</body></html>"
        render(html, str(ROOT / "assets" / name), px, px)


if __name__ == "__main__":
    if sys.argv[1] == "drafts":
        drafts(sys.argv[2])
    elif sys.argv[1] == "banner":
        banner()
    elif sys.argv[1] == "favicon":
        favicon(int(sys.argv[2]))
    else:
        final(*sys.argv[2:4])
