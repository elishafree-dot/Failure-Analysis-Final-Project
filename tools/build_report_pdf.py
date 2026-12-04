"""Render the 5S final report Markdown to PDF with embedded output figures."""
from pathlib import Path
import re
import markdown
from weasyprint import HTML

ROOT = Path(__file__).resolve().parents[1]
md_path = ROOT / "report" / "Final_Project_Report_5S.md"
pdf_path = ROOT / "report" / "Final_Project_Report_5S.pdf"

raw = md_path.read_text(encoding="utf-8")
front = {}
if raw.startswith("---\n"):
    _, meta, raw = raw.split("---\n", 2)
    for line in meta.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            front[k.strip()] = v.strip().strip('"')

content = markdown.markdown(
    raw,
    extensions=["tables", "fenced_code", "toc", "sane_lists", "attr_list"],
    output_format="html5",
)
content = re.sub(
    r"<a href=[\"']([^\\"']+)[\"']",
    lambda m: '<a href="' + m.group(1) + '"',
    content,
)
title = front.get("title", "Fatigue Crack Growth and Residual Stress")
author = front.get("author", "MECH 509/698")
date = front.get("date", "")
css = """
@page {size: letter; margin: 0.8in 0.8in 0.75in;}
body {font-family: 'DejaVu Sans', sans-serif; color: #1e293b; font-size: 9pt; line-height: 1.48;}
h1 {font-size: 17pt; color: #12345b; margin-top: 22pt; border-bottom: 2px solid #178ca0; padding-bottom: 6pt; page-break-after: avoid;}
h2 {font-size: 13pt; color: #155777; margin-top: 15pt; page-break-after: avoid;}
h3 {font-size: 10.5pt; color: #266380; page-break-after: avoid;}
p {margin: 5pt 0 8pt;} li {margin: 2pt 0;}
table {border-collapse: collapse; width: 100%; margin: 8pt 0 12pt; font-size: 8pt; page-break-inside: avoid;}
td,th {border: 1px solid #d7dee4; padding: 5pt 6pt; vertical-align: top;}
th {background: #eaf2f6; color: #14354c; font-weight: bold;}
img {max-width: 100%; max-height: 3.5in; object-fit: contain; display: block; margin: 8pt auto;}
pre {white-space: pre-wrap; overflow-wrap: anywhere; background: #f5f7f9; font: 7.5pt 'DejaVu Sans Mono', monospace; padding: 7pt;}
code {overflow-wrap: anywhere; font-family: 'DejaVu Sans Mono', monospace; font-size: 8pt;}
blockquote {border-left: 3px solid #178ca0; padding-left: 10pt; color:#42536c;}
.cover {height: 2.1in; padding-top: .5in; border-bottom: 3px solid #178ca0; margin-bottom: .25in;}
.cover h1 {border: none; font-size: 25pt; margin-top: 0; line-height: 1.2;}
.cover .sub {font-size: 13pt; color:#475569;}
"""
html = (
    '<!doctype html><html><head><meta charset="utf-8"><style>'
    + css
    + '</style></head><body>'
    + '<div class="cover"><h1>' + title + '</h1>'
    + '<p class="sub">Final Project Report | MECH 509/698 | 5S Framework</p>'
    + '<p>' + author + ' | ' + date + '</p></div>'
    + content
    + '</body></html>'
)
pdf_path.parent.mkdir(parents=True, exist_ok=True)
HTML(string=html, base_url=str(md_path.parent.resolve())).write_pdf(str(pdf_path))
print("Wrote", pdf_path, "bytes", pdf_path.stat().st_size)
