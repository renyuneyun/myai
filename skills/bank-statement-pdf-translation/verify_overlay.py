"""Verify an in-place translated PDF against its original.

Checks that catch the usual overlay failures:
  * page count changed
  * no translated text (empty overlay)
  * English currency codes still visible
  * white holes punched into gray/coloured background bands
  * a logo crop was altered

Usage:
  .venv/bin/python verify_overlay.py ORIG.pdf TRANSLATED.pdf [--logo page:x0,top,x1,bot ...]
"""
import re
import sys

import numpy as np
import pdfplumber

from overlay_lib import horizontal_bands, render

CURRENCY = re.compile(r"\b(EUR|GBP|USD|TRY|CNY)\b")


def verify(orig, trans, scale=3, logo_boxes=(), expected_pages=None):
    ok = True

    with pdfplumber.open(orig) as a, pdfplumber.open(trans) as b:
        n1, n2 = len(a.pages), len(b.pages)
        text = "".join((p.extract_text() or "") for p in b.pages)
    if expected_pages is not None:
        print(f"pages: {n1} -> {n2} (expected {expected_pages})",
              "OK" if n2 == expected_pages else "FAIL")
        ok &= n2 == expected_pages
    else:
        print(f"pages: {n1} -> {n2}",
              "OK" if n1 == n2 else "WARN (differs; pass --pages N if intentional)")

    zh = sum(1 for ch in text if "\u4e00" <= ch <= "\u9fff")
    print(f"Chinese chars in translated text: {zh}", "OK" if zh else "FAIL")
    ok &= zh > 0

    codes = sorted(set(CURRENCY.findall(text)))
    print(f"leftover currency codes in text: {codes or 'none'}",
          "OK" if not codes else "WARN")
    print("  (vector sources keep source text under opaque covers; "
          "this text-layer check is not conclusive — use rendered OCR)")

    for i in range(min(n1, n2)):
        o = render(orig, i, scale).astype(int)
        t = render(trans, i, scale).astype(int)
        bands = horizontal_bands(o)
        holes = 0
        for y0, y1, col in bands:
            region = o[y0:y1 + 1]
            painted = np.all(np.abs(region - np.array(col)) <= 4, axis=2)
            holes += int(np.sum(painted & np.all(t[y0:y1 + 1] >= 250, axis=2)))
        print(f"p{i+1}: background bands={len(bands)} "
              f"band->white holes={holes}px", "OK" if holes < 500 else "FAIL")
        ok &= holes < 500

        # dominant colours should still be present
        def top_colors(arr):
            flat = arr.reshape(-1, 3)
            uniq, cnt = np.unique(flat, axis=0, return_counts=True)
            return {tuple(u): int(c) for u, c in zip(uniq, cnt)}

        oc, tc = top_colors(o), top_colors(t)
        missing = [c for c, n in oc.items()
                   if n > 2000 and tc.get(c, 0) < n * 0.5 and c != (0, 0, 0)]
        if missing:
            print(f"    dominant colours lost: {missing[:4]}")

    for spec in logo_boxes:
        pg, box = spec.split(":")
        x0, top, x1, bot = map(float, box.split(","))
        pno = int(pg) - 1
        sc = 2
        a = render(orig, pno, sc)[int(top*sc):int(bot*sc), int(x0*sc):int(x1*sc)]
        b = render(trans, pno, sc)[int(top*sc):int(bot*sc), int(x0*sc):int(x1*sc)]
        same = a.shape == b.shape and np.array_equal(a, b)
        print(f"logo p{pg} {box}: {'identical' if same else 'DIFFERS'}")
        ok &= same

    print("RESULT:", "PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    args = sys.argv[1:]
    pages = None
    if "--pages" in args:
        i = args.index("--pages")
        pages = int(args[i + 1])
        del args[i:i + 2]
    orig, trans = args[0], args[1]
    logos = [a for a in args[2:] if not a.startswith("--")]
    raise SystemExit(0 if verify(orig, trans, logo_boxes=logos,
                                 expected_pages=pages) else 1)