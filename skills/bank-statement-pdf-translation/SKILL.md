---
name: bank-statement-pdf-translation
description: Use when translating a bank, credit-card, or account statement PDF into another language (e.g. English to Chinese) and the result must keep the original layout, logos, table rules and artwork — or when a translated statement shows white patches, "weird gray", erased logos, shifted content, or leftover currency codes.
---

# Bank Statement PDF Translation

## Overview
Translate statements **in place**: keep the original PDF as the base and paint
translated text where the source text was. Never rebuild a page from scratch —
that moves content, drops logos, and breaks table alignment.

**Core rule:** to erase source text, cover it with the background colour that is
*actually behind it*, sampled from the original — never assume white.

## When to Use
- Translating HSBC / Monzo / other bank or card statements to Chinese (or any language).
- The user wants a PDF (not Markdown) that looks like the original.
- Symptom: white boxes on a gray or coloured area, "weird gray", erased
  logos/lines, English currency codes left in a translated PDF.

## Workflow
1. **Diagnose** the file.
2. **Map** text into lines and cells.
3. **Decide** translate vs preserve.
4. **Overlay**: cover the source, draw the translation.
5. **Verify** with two renderers.

### 1. Diagnose
```python
import pdfplumber
with pdfplumber.open(src) as pdf:
    print(len(pdf.pages))
    p = pdf.pages[0]
    print(len(p.chars), len(p.images), len(p.rects))  # chars≈0 → text is images
```
- **Vector text** (`chars` > 0): read line/cell positions directly.
- **Text-as-images** (`chars` ≈ 0, many small images): text is baked into bitmaps.
  OCR it (tesseract), and cover only the small text images. Skip large images
  near the top (logos).
- **Backgrounds:** render the page and detect full-width non-white rows with
  `overlay_lib.horizontal_bands`. Inspect rect/stroke colours too. Gray table
  bands and coloured bars are the usual source of "weird gray".

### 2. Map text
- `group_lines(chars)` groups glyphs into visual lines by `top`.
- `split_cells(line)` splits a line into date / description / amount / balance
  by x-gaps (usually > 8pt). Process cells independently so a translated note
  never overwrites the amount or balance beside it.

### 3. Translate vs Preserve
**Translate:** UI labels, section and column headers, date phrases
("Opening balance"), legal / FSCS boilerplate, currency names,
"This relates to a previous transaction".

**Preserve verbatim:** merchant and payee names, transaction descriptions,
account-holder name and address, bank/sort/account codes, BIC/IBAN,
abbreviations, amounts, card numbers, logos, QR/barcodes.

- Currency codes → target language: `EUR→欧元`, `GBP→英镑`, `USD→美元`,
  `TRY→土耳其里拉`, `CNY→人民币`. Keep symbols (`£`, `€`) unless asked. Drop the
  code from titles that carried it (`英镑 (GBP)` → `英镑`).
- Keep the original anchor (x, top) and alignment; let the width, not the
  position, absorb a longer/shorter translation.

### 4. Overlay
Use `overlay_lib.py`:
```python
from overlay_lib import register_cjk, apply, fit_size

register_cjk("/Library/Fonts/Arial Unicode.ttf")

def editor(lay, pno, bg, cells):
    for c in cells:
        if c["text"] == "Total outgoings":
            lay.cover(c["x0"], c["top"], c["x1"], c["bot"], fill=bg(c["x0"], c["top"], c["x1"], c["bot"]))
            lay.text(c["x0"], c["top"], "总支出", size=c["size"])

apply("in.pdf", "out.pdf", {1: editor})
```
- **Gray backgrounds: fill with a DeviceGray operator (`v g`), not RGB.** The same
  gray written as RGB (`rg`) renders a slightly different shade in colour-managed
  viewers and appears as a visible patch. `bg()` + `gray_fill()` already do this.
- Keep covers tight. Padding that escapes the band punches white slivers; a cover
  straddling a band edge bleeds gray onto white.
- Keep translated text inside the page and its column. Shrink with `fit_size`
  (or reword) when a translation is longer than the source.

**Footers that spill across a page break.** Some source PDFs place the first
footer lines at the bottom of one page and the rest at the top of the next. A
faithful overlay reproduces that split and reads as "overflow". Instead,
consolidate the whole footer on the page where it belongs (the content page, at
the same footer baseline as the other pages), then remove the trailing orphan
page with `apply(src, out, editors, drop_pages={6})`.

### 5. Verify
Run `verify_overlay.py ORIG TRANSLATED [page:x0,top,x1,bot ...]`. It checks:
- page count unchanged; Chinese text present; no leftover `EUR/GBP/USD/TRY/CNY`;
- zero gray/colour-band → white holes; dominant colours preserved;
- optional logo crops pixel-identical.

Also render with a **second** engine (pdfium *and* MuPDF) — a shade mismatch can
show in one and not the other. Add a rendered OCR pass when text is image-based.

For **vector** sources the original text stays in the text layer under the opaque
covers, so `extract_text` shows both languages interleaved and its currency check
is not conclusive. Confirm the *visible* result with a rendered OCR pass instead.

## Common Mistakes
| Symptom | Cause | Fix |
|---|---|---|
| White rectangles on a gray band | covered with white | use `bg()` / DeviceGray fill |
| Faint gray patches | RGB gray over a DeviceGray rule | write `v g` via `gray_fill()` |
| Logo/wordmark erased | cover too large | skip large top images; tight pad |
| Graphic beside a paragraph erased | one big block cover over the text area | cover each source line by its own box; keep the margin clear |
| Amount/balance erased | covered the whole line | `split_cells` first |
| English codes left | missed a currency | map codes; verify rendered OCR |
| Text overflows column | same size, longer string | `fit_size` or reword |
| Content moved | rebuilt the page | overlay the original instead |
| Footnote continues on next page | mirrored the source's page-break split | consolidate the footer on one page; drop the orphan page with `apply(drop_pages=...)` |

## Files
- `overlay_lib.py` — Layer, background-band sampling, line/cell grouping, `apply`.
- `verify_overlay.py` — two-renderer verification and logo crop check.