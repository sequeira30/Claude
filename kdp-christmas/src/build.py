"""Builds KDP-ready interiors, wrap-around covers and eBook covers (EN + PT).

Usage:  python3 build.py            (all books, both languages)
        AUTHOR="Pen Name" python3 build.py
"""
import os
import subprocess
import sys
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, white, Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER

import engine
from engine import set_lineart, snowfall, stars_bg, sky, sparkle, snowflake_char, star_char, glow, hx
from stories import BOOKS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "fonts")
OUT = os.path.join(ROOT, "output")
AUTHOR = os.environ.get("AUTHOR", "Luis Sequeira")
YEAR = 2026

pdfmetrics.registerFont(TTFont("Body", os.path.join(FONTS, "Andika-Regular.ttf")))
pdfmetrics.registerFont(TTFont("BodyB", os.path.join(FONTS, "Andika-Bold.ttf")))
pdfmetrics.registerFont(TTFont("Title", os.path.join(FONTS, "Sniglet-ExtraBold.ttf")))
pdfmetrics.registerFont(TTFont("TitleR", os.path.join(FONTS, "Sniglet-Regular.ttf")))

# ---- KDP geometry: 8.5 x 8.5 in trim, with bleed (+0.125 outside, +0.125 top & bottom)
TRIM = 8.5 * inch
BLEED = 0.125 * inch
W = TRIM + BLEED
H = TRIM + 2 * BLEED
U = W / 100.0
PAPER = 0.002347  # inches per page, premium colour paper (KDP)
INK = HexColor("#1d2440")

SERIES = {"en": "Little Christmas Tales", "pt": "Pequenos Contos de Natal"}
TXT = {
    "en": dict(belongs="This book belongs to", book="Book", end="The End", talk="Let’s talk about the story",
               color="Color me in!", collect="Collect all 5 books in the collection!",
               lesson="The heart of the story", by="Written and illustrated by",
               rights=("Text and illustrations copyright © {y} {a}. All rights reserved.\n"
                       "No part of this book may be reproduced, stored or transmitted in any form without "
                       "written permission from the author, except for brief quotations in reviews.\n"
                       "First edition, {y}."),
               dedic="For every child who believes that kindness is the brightest light of Christmas.",
               review="Did you enjoy this story? A short review on Amazon helps other families find it. Thank you!"),
    "pt": dict(belongs="Este livro pertence a", book="Livro", end="Fim", talk="Vamos conversar sobre a história",
               color="Pinta-me!", collect="Colecciona os 5 livros da coleção!",
               lesson="O coração da história", by="Escrito e ilustrado por",
               rights=("Texto e ilustrações © {y} {a}. Todos os direitos reservados.\n"
                       "Nenhuma parte deste livro pode ser reproduzida, armazenada ou transmitida por qualquer "
                       "forma sem autorização escrita do autor, exceto breves citações em críticas.\n"
                       "Primeira edição, {y}."),
               dedic="Para todas as crianças que acreditam que a bondade é a luz mais bonita do Natal.",
               review="Gostaste desta história? Uma pequena avaliação na Amazon ajuda outras famílias a "
                      "encontrá-la. Obrigado!"),
}
TXT["pt"]["collect"] = "Coleciona os 5 livros da coleção!"
ACCENT = ["#22356e", "#b5523b", "#6a4c93", "#c9822b", "#0e3b4a"]

BODY = ParagraphStyle("body", fontName="Body", fontSize=20, leading=27, alignment=TA_CENTER, textColor=INK)


# ------------------------------------------------------------------ helpers
def panel(c, text, top=True, style=BODY, pad=16):
    x0, x1 = 0.62 * inch, W - 0.62 * inch
    p = Paragraph(text, style)
    w, h = p.wrap(x1 - x0 - 2 * pad, H)
    ph = h + 2 * pad
    y = H - 0.62 * inch - ph if top else 0.62 * inch
    c.saveState()
    c.setFillColor(Color(0, 0, 0))
    c.setFillAlpha(0.12)
    c.roundRect(x0 + 3, y - 4, x1 - x0, ph, 22, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFillAlpha(0.9)
    c.roundRect(x0, y, x1 - x0, ph, 22, stroke=0, fill=1)
    c.restoreState()
    p.drawOn(c, x0 + pad, y + pad)
    return y


def centered(c, text, y, font, size, col=INK, maxw=None, leading=None):
    maxw = maxw or W - 1.4 * inch
    lines = simpleSplit(text, font, size, maxw)
    c.setFont(font, size)
    c.setFillColor(hx(col) if isinstance(col, str) else col)
    lead = leading or size * 1.2
    for i, ln in enumerate(lines):
        c.drawCentredString(W / 2, y - i * lead, ln)
    return y - len(lines) * lead


def outlined(c, text, x, y, font, size, fill="#ffffff", stroke="#1d2440", sw=None):
    c.saveState()
    t = c.beginText(x, y)
    t.setFont(font, size)
    t.setTextRenderMode(2)
    c.setLineJoin(1)
    c.setStrokeColor(hx(stroke))
    c.setFillColor(hx(fill))
    c.setLineWidth(sw or size * 0.14)
    tw = pdfmetrics.stringWidth(text, font, size)
    t = c.beginText(x - tw / 2, y)
    t.setFont(font, size)
    t.setTextRenderMode(1)
    t.textLine(text)
    c.drawText(t)
    t = c.beginText(x - tw / 2, y)
    t.setFont(font, size)
    t.setTextRenderMode(1)
    t.setTextRenderMode(0)  # force an explicit "0 Tr" (render mode persists across BT/ET)
    t.textLine(text)
    c.drawText(t)
    c.restoreState()


def title_block(c, title, cx, ytop, maxw, size=50, fill="#ffffff", stroke="#1d2440"):
    while True:
        lines = simpleSplit(title, "Title", size, maxw)
        if len(lines) <= 3 or size < 30:
            break
        size -= 2
    for i, ln in enumerate(lines):
        outlined(c, ln, cx, ytop - size - i * size * 1.05, "Title", size, fill, stroke)
    return ytop - size - (len(lines) - 1) * size * 1.05


def soft_bg(c, col1="#eaf4ff", col2="#fff7ec"):
    c.linearGradient(0, H, 0, 0, [hx(col1), hx(col2)], (0, 1), extend=True)


def deco_flakes(c, seed=1):
    import random
    rnd = random.Random(seed)
    for _ in range(14):
        x, y = rnd.uniform(4, 96), rnd.uniform(4, 98)
        if 18 < x < 82 and 30 < y < 75:
            continue
        sparkle(c, x, y, rnd.uniform(0.6, 1.3), U, rnd.choice(["#ffd166", "#8ecae6", "#ff8fa3"]))


# ------------------------------------------------------------------ pages
def page_belongs(c, book, lang):
    soft_bg(c)
    deco_flakes(c, book["num"])
    snowflake_char(c, 50, 64, 0.9, U)
    y = centered(c, TXT[lang]["belongs"], H * 0.42, "Title", 34, ACCENT[book["num"] - 1])
    c.setStrokeColor(hx("#9aa5c4"))
    c.setLineWidth(1.4)
    c.setDash(4, 5)
    c.line(W * 0.2, H * 0.3, W * 0.8, H * 0.3)
    c.setDash()


def page_title(c, book, lang):
    book["cover"](c, W, H, U)
    c.saveState()
    c.setFillColor(Color(0, 0, 0))
    c.setFillAlpha(0.25)
    c.rect(0, H * 0.62, W, H * 0.38, stroke=0, fill=1)
    c.restoreState()
    y = title_block(c, book["title"][lang], W / 2, H - 0.75 * inch, W - 1.6 * inch, 44)
    c.setFont("TitleR", 16)
    c.setFillColor(white)
    c.drawCentredString(W / 2, y - 30, f"{SERIES[lang]} • {TXT[lang]['book']} {book['num']}")
    c.drawCentredString(W / 2, 0.75 * inch, AUTHOR)


def page_copyright(c, book, lang):
    soft_bg(c, "#fffaf2", "#fffaf2")
    centered(c, TXT[lang]["dedic"], H * 0.72, "Body", 17, ACCENT[book["num"] - 1], W - 2.4 * inch, 24)
    for k, x in enumerate((40, 50, 60)):
        sparkle(c, x, 60, 0.8, U, ["#ffd166", "#8ecae6", "#ff8fa3"][k])
    y = H * 0.36
    c.setFillColor(hx("#5a607a"))
    for para in TXT[lang]["rights"].format(y=YEAR, a=AUTHOR).split("\n") + [
            f"{SERIES[lang]} • {TXT[lang]['book']} {book['num']}: {book['title'][lang]}"]:
        y = centered(c, para, y, "Body", 10.5, "#5a607a", W - 2.6 * inch, 14) - 8


def page_end(c, book, lang):
    soft_bg(c, "#eef3ff", "#fff3e6")
    deco_flakes(c, 40 + book["num"])
    outlined(c, TXT[lang]["end"], W / 2, H * 0.8, "Title", 64, "#ffffff", ACCENT[book["num"] - 1])
    y = centered(c, TXT[lang]["lesson"], H * 0.68, "BodyB", 15, "#5a607a")
    y = centered(c, "“" + book["theme"][lang] + "”", y - 6, "Body", 20, ACCENT[book["num"] - 1],
                 W - 2.2 * inch, 26)
    y = centered(c, TXT[lang]["talk"], y - 34, "Title", 22, INK)
    for i, q in enumerate(book["questions"][lang]):
        y = centered(c, f"{i + 1}. {q}", y - 14, "Body", 16, INK, W - 2.4 * inch, 21)
    centered(c, TXT[lang]["review"], 0.95 * inch, "Body", 11, "#7a809a", W - 2.6 * inch, 14)


def page_coloring(c, book, lang):
    c.setFillColor(white)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    set_lineart(True)
    try:
        c.saveState()
        c.translate(W * 0.06, H * 0.02)
        c.scale(0.88, 0.8)
        book["coloring"](c, W, H, U)
        c.restoreState()
    finally:
        set_lineart(False)
    outlined(c, TXT[lang]["color"], W / 2, H - 1.05 * inch, "Title", 36, "#ffffff", "#1d2440")


def page_series(c, book, lang):
    soft_bg(c, "#1d2440", "#3d4f8f")
    stars_bg(c, W, H, 77, 60, 0)
    snowfall(c, W, H, 78, 40)
    outlined(c, SERIES[lang], W / 2, H - 1.2 * inch, "Title", 36, "#ffd166", "#1d2440")
    centered(c, TXT[lang]["collect"], H - 1.7 * inch, "Body", 17, white)
    top = H - 2.4 * inch
    for i, b in enumerate(BOOKS):
        y = top - i * 1.05 * inch
        cur = b["num"] == book["num"]
        c.saveState()
        c.setFillColor(hx("#ffd166") if cur else white)
        c.setFillAlpha(0.95 if cur else 0.14)
        c.roundRect(1.1 * inch, y - 0.62 * inch, W - 2.2 * inch, 0.82 * inch, 16, stroke=0, fill=1)
        c.restoreState()
        c.setFillColor(hx(ACCENT[i]))
        c.circle(1.6 * inch, y - 0.21 * inch, 0.28 * inch, stroke=0, fill=1)
        c.setFont("Title", 20)
        c.setFillColor(white)
        c.drawCentredString(1.6 * inch, y - 0.29 * inch, str(i + 1))
        c.setFont("Title", 19)
        c.setFillColor(INK if cur else white)
        tt = b["title"][lang]
        size = 19
        while pdfmetrics.stringWidth(tt, "Title", size) > W - 3.6 * inch and size > 12:
            size -= 1
        c.setFont("Title", size)
        c.drawString(2.1 * inch, y - 0.29 * inch, tt)


def page_story(c, scene, text, idx):
    scene(c, W, H, U)
    panel(c, text, top=True)


def build_interior(book, lang, path):
    engine.LANG = lang
    c = canvas.Canvas(path, pagesize=(W, H), initialFontName="Body")
    c.setTitle(f"{book['title'][lang]} - {SERIES[lang]} {book['num']}")
    c.setAuthor(AUTHOR)
    seq = [lambda: page_belongs(c, book, lang), lambda: page_title(c, book, lang),
           lambda: page_copyright(c, book, lang)]
    for i, (scene, en, pt) in enumerate(book["pages"]):
        txt = en if lang == "en" else pt
        seq.append(lambda s=scene, t=txt, i=i: page_story(c, s, t, i))
    seq += [lambda: page_end(c, book, lang), lambda: page_coloring(c, book, lang),
            lambda: page_series(c, book, lang)]
    for k, fn in enumerate(seq):
        # mirror pages: left (even) pages have bleed on the left, right (odd) on the right.
        c.saveState()
        if (k + 1) % 2 == 0:
            pass  # artwork is full-bleed and text centred, so no shift is needed
        fn()
        c.restoreState()
        c.showPage()
    c.save()
    return len(seq)


# ------------------------------------------------------------------ covers
def draw_front(c, book, lang, ox, oy, fw, fh):
    """Front cover art within (ox,oy,fw,fh). fw/fh include bleed where applicable."""
    c.saveState()
    p = c.beginPath()
    p.rect(ox, oy, fw, fh)
    c.clipPath(p, stroke=0, fill=0)
    c.translate(ox, oy)
    sx, sy = fw / W, fh / H
    c.scale(sx, sy)
    book["cover"](c, W, H, U)
    # title band
    c.saveState()
    c.linearGradient(0, H, 0, H * 0.55, [Color(0.05, 0.07, 0.15, 0.75), Color(0.05, 0.07, 0.15, 0)], (0, 1),
                     extend=False)
    c.restoreState()
    c.saveState()
    c.setFillColor(hx("#ffd166"))
    c.roundRect(W / 2 - 1.55 * inch, H - 0.86 * inch, 3.1 * inch, 0.38 * inch, 10, stroke=0, fill=1)
    c.setFillColor(INK)
    c.setFont("Title", 13)
    c.drawCentredString(W / 2, H - 0.76 * inch, f"{SERIES[lang]} • {book['num']}")
    c.restoreState()
    title_block(c, book["title"][lang], W / 2, H - 0.95 * inch, W - 1.4 * inch, 54)
    # author pill
    c.saveState()
    c.setFillColor(Color(1, 1, 1))
    c.setFillAlpha(0.88)
    aw = pdfmetrics.stringWidth(AUTHOR, "Title", 17) + 0.6 * inch
    c.roundRect(W / 2 - aw / 2, 0.55 * inch, aw, 0.45 * inch, 12, stroke=0, fill=1)
    c.restoreState()
    c.setFillColor(INK)
    c.setFont("Title", 17)
    c.drawCentredString(W / 2, 0.69 * inch, AUTHOR)
    c.restoreState()


def build_cover(book, lang, pages, path):
    engine.LANG = lang
    spine = pages * PAPER * inch
    CW = 2 * BLEED + 2 * TRIM + spine
    CH = H
    c = canvas.Canvas(path, pagesize=(CW, CH), initialFontName="Body")
    c.setTitle(f"Cover - {book['title'][lang]}")
    acc = ACCENT[book["num"] - 1]
    # back cover
    c.saveState()
    p = c.beginPath()
    p.rect(0, 0, BLEED + TRIM, CH)
    c.clipPath(p, stroke=0, fill=0)
    c.linearGradient(0, CH, 0, 0, [hx(acc), engine.darken(acc, 0.45)], (0, 1), extend=True)
    stars_bg(c, BLEED + TRIM, CH, 90 + book["num"], 50, 0)
    snowfall(c, BLEED + TRIM, CH, 91 + book["num"], 60)
    bw = BLEED + TRIM
    st = ParagraphStyle("blurb", fontName="Body", fontSize=15.5, leading=22, alignment=TA_CENTER, textColor=INK)
    x0, x1 = BLEED + 0.7 * inch, bw - 0.7 * inch
    para = Paragraph(book["blurb"][lang], st)
    w, h = para.wrap(x1 - x0 - 36, CH)
    ytop = CH - BLEED - 0.8 * inch
    c.setFillColor(white)
    c.saveState()
    c.setFillAlpha(0.92)
    c.roundRect(x0, ytop - h - 36, x1 - x0, h + 36, 20, stroke=0, fill=1)
    c.restoreState()
    para.drawOn(c, x0 + 18, ytop - h - 18)
    yq = ytop - h - 36 - 0.45 * inch
    c.setFillColor(hx("#ffd166"))
    c.setFont("Title", 17)
    for i, ln in enumerate(simpleSplit("“" + book["theme"][lang] + "”", "Title", 17, x1 - x0)):
        c.drawCentredString(bw / 2 + BLEED / 2, yq - i * 22, ln)
    c.setFillColor(white)
    c.setFont("Body", 12)
    c.drawString(BLEED + 0.55 * inch, BLEED + 0.85 * inch, f"{SERIES[lang]} • {TXT[lang]['book']} {book['num']}")
    c.drawString(BLEED + 0.55 * inch, BLEED + 0.6 * inch, "Ages 3–8" if lang == "en" else "Dos 3 aos 8 anos")
    # barcode safe area (KDP prints its barcode here) - keep clear
    c.setFillColor(white)
    c.rect(bw - 0.25 * inch - 2 * inch, BLEED + 0.25 * inch, 2 * inch, 1.2 * inch, stroke=0, fill=1)
    c.restoreState()
    # spine
    c.setFillColor(engine.darken(acc, 0.2))
    c.rect(BLEED + TRIM, 0, spine, CH, stroke=0, fill=1)
    # front cover
    draw_front(c, book, lang, BLEED + TRIM + spine, 0, TRIM + BLEED, CH)
    c.showPage()
    c.save()
    return CW / inch, CH / inch, spine / inch


def build_ebook_cover(book, lang, pdf_path, jpg_path):
    engine.LANG = lang
    c = canvas.Canvas(pdf_path, pagesize=(TRIM, TRIM), initialFontName="Body")
    draw_front(c, book, lang, 0, 0, TRIM, TRIM)
    c.showPage()
    c.save()
    base = jpg_path[:-4]
    subprocess.run(["pdftoppm", "-jpeg", "-jpegopt", "quality=92", "-r", str(int(2560 / 8.5) + 1),
                    "-singlefile", pdf_path, base], check=True)
    os.remove(pdf_path)


def main():
    only = sys.argv[1:] or None
    report = []
    for lang in ("en", "pt"):
        d = os.path.join(OUT, lang)
        os.makedirs(d, exist_ok=True)
        for book in BOOKS:
            if only and book["slug"][:2] not in only:
                continue
            base = os.path.join(d, book["slug"] + ("" if lang == "en" else "-pt"))
            n = build_interior(book, lang, base + "_interior.pdf")
            cw, ch, sp = build_cover(book, lang, n, base + "_cover-paperback.pdf")
            build_ebook_cover(book, lang, base + "_tmp.pdf", base + "_cover-ebook.jpg")
            report.append(f"{lang} {book['slug']}: {n} pages, cover {cw:.3f} x {ch:.3f} in, spine {sp:.4f} in")
    print("\n".join(report))


if __name__ == "__main__":
    main()
