#!/usr/bin/env python3
"""md2pdf - Converte file Markdown in PDF."""

import sys
import markdown
from weasyprint import HTML

CSS = """
@page { size: A4; margin: 2.5cm; }
body { font-family: sans-serif; font-size: 12pt; line-height: 1.6; color: #222; }
h1 { font-size: 24pt; border-bottom: 2px solid #333; padding-bottom: 6px; }
h2 { font-size: 18pt; color: #444; }
h3 { font-size: 14pt; color: #555; }
code { background: #f4f4f4; padding: 2px 5px; border-radius: 3px; font-size: 10pt; }
pre { background: #f4f4f4; padding: 12px; border-radius: 5px; overflow-x: auto; }
pre code { padding: 0; background: none; }
blockquote { border-left: 4px solid #ccc; margin-left: 0; padding-left: 16px; color: #666; }
table { border-collapse: collapse; width: 100%; margin: 1em 0; }
th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
th { background: #f0f0f0; font-weight: bold; }
img { max-width: 100%; }
a { color: #0066cc; }
"""

def convert(md_path: str, pdf_path: str):
    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()

    html_body = markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "codehilite", "toc", "smarty"],
    )

    full_html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body>{html_body}</body></html>"""

    HTML(string=full_html).write_pdf(pdf_path)
    print(f"✓ {pdf_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: md2pdf.py <file.md> [output.pdf]")
        sys.exit(1)
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else src.rsplit(".", 1)[0] + ".pdf"
    convert(src, dst)
