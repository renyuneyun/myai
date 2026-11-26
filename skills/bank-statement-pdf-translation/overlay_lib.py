"""Helpers for in-place translation overlays on PDFs.

Core rule: to erase source text, cover it with the background color that is
*actually behind it* (sampled from the original render) — never assume white.
Then draw the translated text at the same anchor.

Requires: pdfplumber, pypdf, pypdfium2, reportlab, numpy.
"""
from io import BytesIO

import numpy as np
import pdfplumber
import pypdfium2 as pdfium
from pypdf import PdfReader, PdfWriter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


# ---------------------------------------------------------------- fonts ----
def register_cjk(path="/Library/Fonts/Arial Unicode.ttf", font="CJK", subfont=None):
    """Register a CJK-capable TTF/TTC. subfont picks a face inside a .ttc."""
    kwargs = {"subfontIndex": subfont} if subfont is not None else {}
    pdfmetrics.registerFont(TTFont(font, path, **kwargs))


def fit_size(text, font, max_width, start=11.5, minimum=6.0, step=0.5):
    """Largest size <= start whose rendered width fits max_width."""
    size = start
    while size > minimum and pdfmetrics.stringWidth(text, font, size) > max_width:
        size -= step
    return size


def wrap_text(text, font, size, max_width):
    """Greedy wrap: CJK breaks anywhere, ASCII words stay whole.

    Closing punctuation is kept off the start of a line and opening brackets
    off the end, as Chinese typography requires.
    """
    import re
    close = "。，、；：！？）】》」』”’…%"
    open_ = "（【《「『“‘"
    tokens = re.findall(r"[\u4e00-\u9fff]|[^\s\u4e00-\u9fff]+|\s+", text)
    lines, cur = [], ""
    for tok in tokens:
        if tok.isspace():
            if cur and not cur.endswith(" "):
                cur += " "
            continue
        cand = cur + tok
        if not cur or pdfmetrics.stringWidth(cand, font, size) <= max_width:
            cur = cand
        else:
            lines.append(cur.rstrip())
            cur = tok
    if cur:
        lines.append(cur.rstrip())

    for i in range(1, len(lines)):
        while lines[i] and lines[i][0] in close:
            lines[i - 1] += lines[i][0]
            lines[i] = lines[i][1:]
    for i in range(len(lines) - 1):
        while lines[i] and lines[i][-1] in open_:
            lines[i + 1] = lines[i][-1] + lines[i + 1]
            lines[i] = lines[i][:-1]
    return [l for l in lines if l]


# ---------------------------------------------------------------- layer ----
class Layer:
    """A transparent page-sized overlay; merge it onto the original page."""

    def __init__(self, width, height, font="CJK"):
        self.w, self.h = width, height
        self.font = font
        self.buf = BytesIO()
        self.c = canvas.Canvas(self.buf, pagesize=(width, height))

    def cover(self, x0, top, x1, bot, fill=(1, 1, 1), pad=0.5):
        """Paint background over a source text box.

        fill: (r, g, b) floats in 0..1, or ("gray", v) for a DeviceGray value.
        A neutral gray is written with the `g` operator on purpose: an
        equivalent RGB fill renders slightly differently in colour-managed
        viewers and shows up as a visible patch over gray rules.
        """
        if isinstance(fill, tuple) and len(fill) == 2 and fill[0] == "gray":
            self.c._code.append(f"{fill[1]:.5f} g")
        else:
            self.c.setFillColorRGB(*fill)
        self.c.rect(x0 - pad, self.h - bot - pad,
                    (x1 - x0) + 2 * pad, (bot - top) + 2 * pad,
                    fill=1, stroke=0)

    def text(self, x, top, s, size=9, align="left", font=None):
        self.c.setFont(font or self.font, size)
        self.c.setFillColorRGB(0, 0, 0)
        y = self.h - top - size * 0.82
        draw = {"left": self.c.drawString,
                "right": self.c.drawRightString,
                "center": self.c.drawCentredString}[align]
        draw(x, y, s)

    def done(self):
        self.c.save()
        self.buf.seek(0)
        return PdfReader(self.buf).pages[0]


# ---------------------------------------------------------- background ----
def render(path, index, scale=2):
    """Render one page to an HxWx3 RGB uint8 array (pixel = point * scale)."""
    pdf = pdfium.PdfDocument(path)
    return np.array(pdf[index].render(scale=scale).to_pil().convert("RGB"))


def horizontal_bands(arr, min_frac=0.5, tol=4, white=248):
    """Detect full-width, uniform, non-white horizontal bands.

    Returns [(top_px, bottom_px, (r, g, b))]. These are backgrounds (gray
    table-header rules, coloured bars) that a naive white cover would punch
    visible holes into.
    """
    h, w, _ = arr.shape
    med = np.median(arr, axis=1).astype(int)
    frac = np.array([np.mean(np.all(np.abs(arr[y] - med[y]) <= tol, axis=1))
                     for y in range(h)])
    ok = (frac >= min_frac) & ~np.all(med >= white, axis=1)
    bands, y = [], 0
    while y < h:
        if not ok[y]:
            y += 1
            continue
        y0, col = y, tuple(int(v) for v in med[y])
        while (y < h and ok[y]
               and max(abs(int(med[y][k]) - col[k]) for k in range(3)) <= 6):
            y += 1
        bands.append((y0, y - 1, col))
    return bands


def gray_fill(rgb):
    """Neutral RGB -> DeviceGray fill tuple, preserving the exact shade."""
    r, g, b = rgb
    return ("gray", round((r + g + b) / 3.0) / 255.0)


def make_bg_sampler(src, index, scale=2):
    """Return bg(x0, top, x1, bot) -> fill for a page, sampling its bands.

    White is returned outside any detected band; inside a neutral band the
    exact DeviceGray value is returned; inside a coloured band the RGB is
    returned.
    """
    bands = horizontal_bands(render(src, index, scale))

    def bg(x0, top, x1, bot):
        cy = (top + bot) / 2.0 * scale
        for y0, y1, col in bands:
            if y0 - 2 <= cy <= y1 + 2:
                if max(col) - min(col) <= 6 and max(col) < white_limit():
                    return gray_fill(col)
                return tuple(v / 255.0 for v in col)
        return (1, 1, 1)

    return bg


def white_limit():
    return 248


# ------------------------------------------------------- text geometry ----
def group_lines(chars, gap=2.5):
    """Group glyph dicts into visual lines by their top coordinate."""
    chars = sorted([c for c in chars if c["text"].strip()],
                   key=lambda c: (round(c["top"], 1), c["x0"]))
    lines, cur, last = [], [], None
    for c in chars:
        if last is None or abs(c["top"] - last) < gap:
            cur.append(c)
        else:
            lines.append(cur)
            cur = [c]
        last = c["top"]
    if cur:
        lines.append(cur)
    return lines


def split_cells(line, gap=8):
    """Split one line into cells (date / description / amount / balance)."""
    line = sorted(line, key=lambda c: c["x0"])
    cells, cur = [], [line[0]]
    for c in line[1:]:
        if c["x0"] - cur[-1]["x1"] > gap:
            cells.append(cur)
            cur = [c]
        else:
            cur.append(c)
    cells.append(cur)
    return cells


def cell_info(cell):
    return {
        "top": round(min(c["top"] for c in cell), 1),
        "bot": round(max(c["bottom"] for c in cell), 1),
        "x0": round(min(c["x0"] for c in cell), 1),
        "x1": round(max(c["x1"] for c in cell), 1),
        "size": round(max(c["size"] for c in cell), 1),
        "text": "".join(c["text"] for c in sorted(cell, key=lambda c: c["x0"])),
    }


def extract_cells(path, gap=8):
    """Return {page_no: [cell_info, ...]} including line/cell indices."""
    out = {}
    with pdfplumber.open(path) as pdf:
        for pi, page in enumerate(pdf.pages):
            cells = []
            for li, line in enumerate(group_lines(page.chars)):
                for ci, cell in enumerate(split_cells(line, gap)):
                    info = cell_info(cell)
                    info["line"], info["cell"] = li, ci
                    cells.append(info)
            out[pi + 1] = cells
    return out


# ------------------------------------------------------------- compose ----
def apply(src, out, editors, scale=2, auto_bg=True, drop_pages=()):
    """Merge a translated overlay onto every page of src and write out.

    editors: {page_no: fn(layer, page_no, bg, cells)}
      bg     - bg(x0, top, x1, bot) -> fill that matches the original background
      cells  - list of cell_info for that page
    drop_pages: page numbers to remove from the output (1-based), e.g. a
      trailing page that only held footer text spilled across a page break.
    """
    cells_by_page = extract_cells(src)
    drop = set(drop_pages)
    writer = PdfWriter(clone_from=src)
    for i, page in enumerate(writer.pages):
        pno = i + 1
        if pno in drop:
            continue
        w = float(page.mediabox.width)
        h = float(page.mediabox.height)
        bg = make_bg_sampler(src, i, scale) if auto_bg else (lambda *a: (1, 1, 1))
        layer = Layer(w, h)
        fn = editors.get(pno)
        if fn:
            fn(layer, pno, bg, cells_by_page.get(pno, []))
        page.merge_page(layer.done())
    for pno in sorted(drop, reverse=True):
        del writer.pages[pno - 1]
    with open(out, "wb") as fh:
        writer.write(fh)