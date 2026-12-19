"""Carousel builder in the Night Desk Coral style: one HTML file per post, into build/.

Run from the repo that holds the posts:
    python3 <this folder>/carousel.py source/pages.py
    node <this folder>/render.js

The pages file defines AUTHOR, TITLE, SERIES (the label on top of each page, for example "field notes") and POSTS:
a list of (file name, title, pages), each page a pair (top-right label, HTML body). It can import the helpers below
with `from carousel import rows, dots, flow_steps, LIME`.
"""
import importlib.util
import pathlib
import sys

# Night Desk Coral: lime carries the headline message, coral marks 1 to 2 supporting words per page.
# Night Desk Coral: lime carries the headline message, coral marks 1 to 2 supporting words per page.
CORAL_CSS = """
.hl, .ul { color: #C8F03C; background: none; box-shadow: none; padding: 0; }
.lime, .tag.lime, .soft { color: #FF8A65; }
.tag.lime { font-weight: 600; }
"""
CORAL_CARD = "#B0563C"  # coral dark: kanban Done cards


def apply_theme(html):
    html = html.replace('background: #C8F03C"></div>', f'background: {CORAL_CARD}"></div>')
    return html.replace("</style>", CORAL_CSS + "</style>")

LIME = "#C8F03C"

HEAD = """<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;1,9..144,400&family=JetBrains+Mono:wght@400;600&display=swap">
<style>
@page {{ size: 1080px 1350px; margin: 0; }}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; background: #0F110E; }}
.s {{ width: 1080px; height: 1350px; padding: 88px 88px 72px; background: #0F110E; color: #ECEAE2;
     font-family: 'JetBrains Mono', monospace; display: flex; flex-direction: column; page-break-after: always;
     break-after: page; overflow: hidden; position: relative; }}
.top {{ display: flex; justify-content: space-between; font-size: 26px; color: #8A8C82; }}
.body {{ flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 48px; }}
.foot {{ display: flex; justify-content: space-between; align-items: baseline; border-top: 2px solid #3A3D36;
        padding-top: 22px; font-size: 22px; color: #8A8C82; }}
h1 {{ margin: 0; font-family: 'Fraunces', serif; font-weight: 600; font-size: 104px; line-height: 1.02; letter-spacing: -0.01em; }}
h2 {{ margin: 0; font-family: 'Fraunces', serif; font-weight: 600; font-size: 80px; line-height: 1.05; letter-spacing: -0.005em; }}
p {{ margin: 0; font-family: 'Fraunces', serif; font-size: 40px; line-height: 1.35; }}
i.q {{ font-family: 'Fraunces', serif; font-style: italic; }}
.mark {{ background: {lime}; color: #0F110E; padding: 0 10px; }}
.ul {{ box-shadow: inset 0 -14px 0 {lime}; color: #ECEAE2; }}
.panel {{ background: #1B1E19; padding: 36px 40px; display: flex; flex-direction: column; gap: 22px; font-size: 30px; }}
.dots {{ display: flex; gap: 14px; }}
.dots .l {{ white-space: nowrap; }}
.dots .d {{ flex: 1; overflow: hidden; white-space: nowrap; color: #5C5F56; }}
.rule {{ border-top: 2px solid #3A3D36; }}
.ash {{ color: #8A8C82; }}
.lime {{ color: {lime}; }}
.row {{ display: grid; grid-template-columns: 250px 1fr; gap: 28px; align-items: baseline; padding: 26px 0; border-top: 2px solid #2C3029; }}
.row:last-child {{ border-bottom: 2px solid #2C3029; }}
.g {{ display: inline-block; width: 64px; color: #A9AB9F; font-weight: 600; font-size: 30px; }}
.tag.lime .g {{ color: inherit; }}
.tag {{ font-size: 26px; font-weight: 600; letter-spacing: 0.04em; }}
.row p {{ font-size: 37px; }}
.chip {{ display: inline-block; font-size: 24px; font-weight: 600; padding: 8px 14px; border: 2px solid #ECEAE2; letter-spacing: 0.03em; }}
.chip.on {{ background: {lime}; color: #0F110E; border-color: {lime}; }}
.chip.dash {{ border-style: dashed; border-color: #8A8C82; color: #8A8C82; }}
.swipe {{ font-size: 26px; color: #8A8C82; }}
</style></head><body>
"""

def slide(series, no, n, body, top_right="", author="", title="", label="field notes"):
    return f"""<section class="s">
  <div class="top"><span>// {label} · no. {series:02d}</span><span>{top_right}</span></div>
  <div class="body">{body}</div>
  <div class="foot"><span><span style="font-family: 'Fraunces', serif; font-size: 28px; color: #ECEAE2">{author}</span> &nbsp;·&nbsp; {title}</span><span>{no:02d} / {n:02d}</span></div>
</section>
"""

def dots(label, value, value_cls=""):
    return f'<div class="dots"><span class="l">{label}</span><span class="d">{"." * 80}</span><span class="{value_cls}">{value}</span></div>'

# Terminal symbols before each row label. All are in JetBrains Mono.
GLYPH = {"CHECK": "?", "BUILD": "{}", "REVIEW": "✓✓", "DECIDE": "▸",
         "PLAN": "#", "RESET": "×", "STATE": "◆", "HANDOFF": "-&gt;", "START": "$",
         "FEATURE": "#", "CARD": "[]", "ROLES": "@",
         "FIX NOW": "!", "SORT": "&gt;&gt;", "WAIT": "…", "LOG": "//",
         "RESUME": "-&gt;", "SHARE": "@"}


def rows(items):
    return "".join(f'<div class="row"><span class="tag {c}"><span class="g">{GLYPH[t]}</span>{t}</span><p>{x}</p></div>'
                   for t, x, c in items)

def flow_steps(steps):
    """Boxes joined by ->. kind: "key" = coral border, "done" = white border."""
    out = []
    for i, (g, label, kind) in enumerate(steps):
        border = "#FF8A65" if kind == "key" else ("#ECEAE2" if kind == "done" else "#5C5F56")
        out.append(f'<div style="flex: 1; border: 2px solid {border}; padding: 22px 8px; display: flex; flex-direction: column; '
                   f'align-items: center; gap: 8px; text-align: center"><span style="font-size: 36px; color: #A9AB9F; font-weight: 600">{g}</span>'
                   f'<span style="font-size: 24px; line-height: 1.25">{label}</span></div>')
        if i < len(steps) - 1:
            out.append('<span style="font-size: 26px; color: #8A8C82">-&gt;</span>')
    return f'<div style="display: flex; align-items: center; gap: 10px">{"".join(out)}</div>'


def build(pages_file, out_dir):
    spec = importlib.util.spec_from_file_location("pages", pages_file)
    pages = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pages)
    out_dir.mkdir(exist_ok=True)
    names = {fname for fname, _, _ in pages.POSTS}
    for old in out_dir.glob("*.html"):  # a renamed post leaves its old page behind; render.js would print it again
        if old.stem not in names:
            old.unlink()
    label = getattr(pages, "SERIES", "field notes")
    for series, (fname, title, slides) in enumerate(pages.POSTS, start=1):
        html = HEAD.format(title=title, lime=LIME)
        for i, (top, body) in enumerate(slides, start=1):
            html += slide(series, i, len(slides), body, top, pages.AUTHOR, pages.TITLE, label)
        html += "</body></html>\n"
        html = apply_theme(html)
        (out_dir / f"{fname}.html").write_text(html)
        print("wrote", fname)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python3 carousel.py <pages file>")
    sys.modules.setdefault("carousel", sys.modules[__name__])
    build(pathlib.Path(sys.argv[1]).resolve(), pathlib.Path.cwd() / "build")
