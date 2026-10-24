#!/usr/bin/env python3
"""Assemble multi-page TPT preview PDF from cover + wide preview images."""
from __future__ import annotations

from pathlib import Path

from fpdf import FPDF
from PIL import Image

from product import PRODUCT


def _image_path(name: str) -> Path | None:
    try:
        path = Path(PRODUCT.output_path(name))
    except Exception:
        return None
    return path if path.is_file() else None


def build_preview_pages_pdf() -> Path | None:
    """Write output/TPT_Preview_Pages.pdf when cover + wide preview exist."""
    cover = _image_path("thumbnail_square")
    wide = _image_path("thumbnail_preview")
    if not cover or not wide:
        print("Skip preview PDF — missing cover or wide preview PNG")
        return None

    out = Path(PRODUCT.output_dir) / "TPT_Preview_Pages.pdf"
    pdf = FPDF(orientation="L", unit="pt", format="Letter")
    pdf.set_auto_page_break(auto=False)

    for img_path, label in ((cover, "Cover"), (wide, "Preview")):
        with Image.open(img_path) as im:
            w, h = im.size
        pdf.add_page()
        page_w = pdf.w - pdf.l_margin - pdf.r_margin
        page_h = pdf.h - pdf.t_margin - pdf.b_margin - 24
        scale = min(page_w / w, page_h / h)
        draw_w = w * scale
        draw_h = h * scale
        x = pdf.l_margin + (page_w - draw_w) / 2
        y = pdf.t_margin + 20
        pdf.set_font("Helvetica", size=12)
        pdf.text(pdf.l_margin, pdf.t_margin, label)
        pdf.image(str(img_path), x=x, y=y, w=draw_w, h=draw_h)

    pdf.output(str(out))
    print(f"Saved: {out}")
    return out


def main() -> int:
    build_preview_pages_pdf()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
