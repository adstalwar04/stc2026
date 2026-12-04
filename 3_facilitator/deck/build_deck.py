#!/usr/bin/env python3
"""Build workshop_deck.html: the facilitator's slide deck for the 2-hour workshop.

One self-contained file (mascots and logo embedded). Needs Python 3 and Pillow.
Mascots and logo come from the public repo's gh-pages branch, folder
0_promo/_build/. Point MASCOT_DIR at the mascots folder and LOGO at the SVG:

    MASCOT_DIR=/path/to/mascots LOGO=/path/to/stc_india_logo.svg python3 build_deck.py

Slide content lives in slides.py. It follows WORKSHOP_2HR.md. Change that file
first, then slides.py, then rebuild.
"""
import base64, html, io, json, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from slides import BLOCKS, SLIDES  # noqa: E402

MASCOT_DIR = os.environ.get("MASCOT_DIR") or os.path.join(HERE, "mascots")
LOGO = os.environ.get("LOGO") or os.path.join(HERE, "stc_india_logo.svg")
NAMES = ["presenting", "reading", "idea", "explaining", "laptop", "confused", "happy", "thinking"]


def encode(name):
    im = Image.open(os.path.join(MASCOT_DIR, f"mascot_{name}.png")).convert("RGBA")
    im.thumbnail((520, 650))
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=84, method=6)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    return t


def render(i, s, imgs):
    kind = s.get("kind", "do")
    parts = [f'<section class="slide k-{kind}" data-block="{s["block"]}" data-title="{html.escape(s.get("nav", s["h"]), quote=True)}">']
    parts.append('<div class="main">')
    if s.get("kicker"):
        parts.append(f'<div class="kicker">{inline(s["kicker"])}</div>')
    parts.append(f'<h1>{inline(s["h"])}</h1>')
    if s.get("lead"):
        parts.append(f'<p class="lead">{inline(s["lead"])}</p>')
    if s.get("steps"):
        parts.append('<ol class="steps">')
        for st in s["steps"]:
            if isinstance(st, str):
                st = {"t": st}
            parts.append('<li class="frag">')
            parts.append(f'<div class="t">{inline(st["t"])}</div>')
            if st.get("code"):
                parts.append(f'<div class="codebox"><button class="copy" title="Copy">Copy</button><pre>{html.escape(st["code"])}</pre></div>')
            if st.get("expect"):
                parts.append(f'<div class="expect">{inline(st["expect"])}</div>')
            parts.append("</li>")
        parts.append("</ol>")
    if s.get("bullets"):
        parts.append('<ul class="bul">' + "".join(f'<li class="frag">{inline(b)}</li>' for b in s["bullets"]) + "</ul>")
    if s.get("table"):
        head, *rows = s["table"]
        parts.append('<table class="tbl"><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>")
        for r in rows:
            parts.append('<tr class="frag">' + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
        parts.append("</tbody></table>")
    if s.get("cards"):
        parts.append('<div class="cards">' + "".join(
            f'<div class="card frag"><div class="ct">{inline(a)}</div><div class="cb">{inline(b)}</div></div>' for a, b in s["cards"]) + "</div>")
    if s.get("code"):
        parts.append(f'<div class="codebox big"><button class="copy">Copy</button><pre>{html.escape(s["code"])}</pre></div>')
    if s.get("check"):
        parts.append(f'<div class="check frag"><span class="tick">&#10003;</span><div><b>Check.</b> {inline(s["check"])}<div class="hands">Thumbs up when your pair is done.</div></div></div>')
    if s.get("warn"):
        parts.append(f'<div class="warn frag">{inline(s["warn"])}</div>')
    parts.append("</div>")
    if s.get("img"):
        parts.append(f'<div class="mascot m-{kind}"><img alt="" src="{imgs[s["img"]]}"></div>')
    if s.get("notes"):
        parts.append(f'<aside class="notes">{"".join("<p>" + inline(n) + "</p>" for n in s["notes"])}</aside>')
    parts.append("</section>")
    return "\n".join(parts)


def main():
    imgs = {n: encode(n) for n in NAMES}
    logo = "data:image/svg+xml;base64," + base64.b64encode(open(LOGO, "rb").read()).decode()
    body = "\n".join(render(i, s, imgs) for i, s in enumerate(SLIDES))
    tpl = open(os.path.join(HERE, "deck_template.html"), encoding="utf-8").read()
    out = (tpl.replace("__SLIDES__", body).replace("__LOGO__", logo)
              .replace("__BLOCKS__", json.dumps(BLOCKS)))
    dest = os.path.join(HERE, "..", "workshop_deck.html")
    open(dest, "w", encoding="utf-8").write(out)
    print(f"Wrote {os.path.abspath(dest)} ({len(out)//1024} KB, {len(SLIDES)} slides)")


if __name__ == "__main__":
    main()
