#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Build editable native-equation DOCX, LaTeX source, and PDF from the Markdown.

Requires Pandoc, python-docx, and a working LibreOffice/soffice for PDF.
Use --docx-only when a separate renderer performs the DOCX-to-PDF conversion.
"""
from pathlib import Path
import argparse
import shutil
import subprocess
import tempfile
from docx import Document
from docx.shared import Mm, Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

root = Path(__file__).resolve().parent
build = root / "build"
build.mkdir(exist_ok=True)
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--docx-only", action="store_true")
args = parser.parse_args()
subprocess.run([
    "pandoc", "RESEARCH_REVISION.md",
    "--from=markdown+tex_math_dollars+tex_math_single_backslash",
    "--to=latex", "--standalone", "--number-sections",
    "--include-in-header=report_header.tex",
    "-V", "papersize=a4", "-V", "geometry=margin=24mm",
    "-V", "fontsize=11pt", "-V", "mainfont=Latin Modern Roman",
    "-V", "mathfont=Latin Modern Math", "-o", "RESEARCH_REVISION.tex",
], cwd=root, check=True)
source = (root/"RESEARCH_REVISION.md").read_text().replace(
    "(twist_fourth_moment.pdf)", "(twist_fourth_moment.png)")
subprocess.run([
    "pandoc", "--from=markdown+tex_math_dollars+tex_math_single_backslash",
    "--to=docx", "--number-sections", "--resource-path="+str(root),
    "-o", str(root/"RESEARCH_REVISION.docx"),
], input=source, cwd=root, text=True, check=True)
doc = Document(root/"RESEARCH_REVISION.docx")
for sec in doc.sections:
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.top_margin = sec.bottom_margin = Mm(22)
    sec.left_margin = sec.right_margin = Mm(24)
    sec.header_distance = sec.footer_distance = Mm(10)
for style in doc.styles:
    if hasattr(style, "font"):
        style.font.color.rgb = RGBColor(0, 0, 0)
        for col in style.element.xpath(".//w:color"):
            col.attrib.pop(qn("w:themeColor"), None)
    if style.type == 1:
        style.paragraph_format.space_after = Pt(5)
normal = doc.styles["Normal"]
normal.font.name = "Latin Modern Roman"
normal.font.size = Pt(11)
normal.paragraph_format.line_spacing = 1.10
for name, size in [("Title",22),("Subtitle",12),("Heading 1",16),("Heading 2",12)]:
    # Pandoc's heading display names vary in case; Word's style ids are stable.
    wanted = name.replace(" ", "").lower()
    s = next(style for style in doc.styles
             if style.style_id.replace(" ", "").lower() == wanted)
    s.font.name = "DejaVu Sans"
    s.font.size = Pt(size)
    s.font.bold = name != "Subtitle"
    s.paragraph_format.space_before = Pt(12 if name.startswith("Heading") else 0)
    s.paragraph_format.space_after = Pt(7)
    s.paragraph_format.keep_with_next = True
for p in doc.paragraphs:
    if p.style.name == "Title":
        p.text = "Finite field mathematics research revision and new exact identities"
    if p._p.xpath(".//m:oMathPara"):
        p.paragraph_format.keep_together = True
    p.paragraph_format.widow_control = True
for table in doc.tables:
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    ncols = len(table.columns)
    widths = {3:[1.2,2.6,2.55],6:[2.0,.5,.8,1.0,1.15,.9],2:[4.8,1.55]}[ncols]
    for col, width in zip(table.columns,widths):
        col.width = Inches(width)
    for row_index,row in enumerate(table.rows):
        trpr = row._tr.get_or_add_trPr()
        no_split = OxmlElement("w:cantSplit"); trpr.append(no_split)
        if row_index == 0:
            repeat = OxmlElement("w:tblHeader"); trpr.append(repeat)
        for col_index,cell in enumerate(row.cells):
            cell.width = Inches(widths[col_index])
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            tcpr = cell._tc.get_or_add_tcPr()
            borders = OxmlElement("w:tcBorders")
            for side in ["top","left","bottom","right","insideH","insideV"]:
                elem=OxmlElement("w:"+side)
                for key,val in [("val","single"),("sz","4"),("color","D9D9D9")]:
                    elem.set(qn("w:"+key),val)
                borders.append(elem)
            tcpr.append(borders)
            margins=OxmlElement("w:tcMar")
            for side in ["top","left","bottom","right"]:
                elem=OxmlElement("w:"+side)
                elem.set(qn("w:w"),"85"); elem.set(qn("w:type"),"dxa")
                margins.append(elem)
            tcpr.append(margins)
            if row_index == 0:
                shade=OxmlElement("w:shd"); shade.set(qn("w:fill"),"E8EDF0");tcpr.append(shade)
            for p in cell.paragraphs:
                p.paragraph_format.space_after=Pt(2)
                p.paragraph_format.line_spacing=1.05
                if ncols in (2,6) and col_index>0:
                    p.alignment=WD_ALIGN_PARAGRAPH.CENTER
                for run in p.runs:
                    run.font.size=Pt(9)
                    run.font.color.rgb=RGBColor(0,0,0)
                    if row_index==0: run.font.bold=True
for sec in doc.sections:
    p=sec.footer.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    run=p.add_run(); run.font.size=Pt(9)
    fld=OxmlElement("w:fldSimple");fld.set(qn("w:instr"),"PAGE");run._r.append(fld)
doc.core_properties.title="Finite field mathematics research revision and new exact identities"
doc.core_properties.author="Louis Desbiens (human initiator and curator)"
doc.core_properties.subject="AI-developed mathematical research supplement with exact finite checks"
doc.save(root/"RESEARCH_REVISION.docx")
if not args.docx_only:
    with tempfile.TemporaryDirectory(prefix="finite-field-lo-") as tmp:
        profile=Path(tmp).as_uri()
        subprocess.run([
            "soffice","-env:UserInstallation="+profile,"--headless","--convert-to",
            "pdf","--outdir",str(build),str(root/"RESEARCH_REVISION.docx"),
        ],check=True)
    shutil.copy2(build/"RESEARCH_REVISION.pdf",root/"RESEARCH_REVISION.pdf")
print(root/"RESEARCH_REVISION.docx")
