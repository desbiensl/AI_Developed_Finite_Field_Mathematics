#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Build editable native-equation DOCX, LaTeX source, and PDF from the Markdown.

Requires Pandoc, python-docx, and a working LibreOffice/soffice for PDF.
Use --docx-only when a separate renderer performs the DOCX-to-PDF conversion.
"""
from pathlib import Path
import argparse
import shutil
import re
import subprocess
import tempfile
import unicodedata
from docx import Document
from docx.shared import Mm, Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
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
    "pandoc", "INDIVIDUAL_AND_HIGHER_MOMENTS.md",
    "--from=markdown+tex_math_dollars+tex_math_single_backslash",
    "--to=latex", "--standalone", "--number-sections",
    "--include-in-header=report_header.tex",
    "-V", "papersize=a4", "-V", "geometry=margin=24mm",
    "-V", "fontsize=11pt", "-V", "mainfont=Latin Modern Roman",
    "-V", "mathfont=Latin Modern Math", "-o", "INDIVIDUAL_AND_HIGHER_MOMENTS.tex",
], cwd=root, check=True)
source = (root/"INDIVIDUAL_AND_HIGHER_MOMENTS.md").read_text().replace(
    "(individual_higher_moments.pdf)", "(individual_higher_moments.png)")
source = re.sub(r"\\tag\{(\d+)\}",
                lambda match: r"\quad\text{" + "\u2003(" + match.group(1) + ")}",
                source)
source = re.sub(r"(?<!\$)(\$(?!\$)[^\n$]+\$(?!\$))([.,;:])",
                lambda match: match.group(1) + "\u2060" + match.group(2),
                source)
# Fixed delimiters avoid LibreOffice changing some OMML closing fences.
source = re.sub(r"\\(?:left|right|bigl|bigr|Bigl|Bigr)\s*", "", source)
subprocess.run([
    "pandoc", "--from=markdown+tex_math_dollars+tex_math_single_backslash",
    "--to=docx", "--number-sections", "--resource-path="+str(root),
    "-o", str(root/"INDIVIDUAL_AND_HIGHER_MOMENTS.docx"),
], input=source, cwd=root, text=True, check=True)
doc = Document(root/"INDIVIDUAL_AND_HIGHER_MOMENTS.docx")
# Preserve mathematical alphabets in LibreOffice's OMML import. Its importer
# otherwise drops m:scr/m:sty distinctions, merging calligraphic sheaf names
# with ordinary variables. Unicode mathematical letters remain editable.
letter_exceptions = {
    "SCRIPT": dict(zip("BEFHILMRego",
                      "ℬℰℱℋℐℒℳℛℯℊℴ")),
    "DOUBLE-STRUCK": dict(zip("CHNPQRZ", "ℂℍℕℙℚℝℤ")),
    "FRAKTUR": dict(zip("CHIRZ", "ℭℌℑℜℨ")),
}
def mathematical_letter(char, alphabet):
    if char in letter_exceptions.get(alphabet, {}):
        return letter_exceptions[alphabet][char]
    if char.isascii() and char.isalpha():
        case = "CAPITAL" if char.isupper() else "SMALL"
        try:
            return unicodedata.lookup(f"MATHEMATICAL {alphabet} {case} {char.upper()}")
        except KeyError:
            pass
    if alphabet == "BOLD" and char in "0123456789":
        return chr(0x1D7CE + int(char))
    return char
for run in doc.element.xpath(".//m:r"):
    props = run.find(qn("m:rPr"))
    text_node = run.find(qn("m:t"))
    if props is None or text_node is None or not text_node.text:
        continue
    script = props.find(qn("m:scr"))
    style = props.find(qn("m:sty"))
    alphabet = None
    if script is not None:
        alphabet = script.get(qn("m:val"), "").upper()
    elif style is not None and style.get(qn("m:val")) == "b":
        alphabet = "BOLD"
    if alphabet:
        text_node.text = "".join(mathematical_letter(c, alphabet)
                                 for c in text_node.text)
        if script is not None:
            props.remove(script)
        if style is not None:
            style.set(qn("m:val"), "p")
math_props = doc.settings.element.find(qn("m:mathPr"))
if math_props is None:
    math_props = OxmlElement("m:mathPr")
    doc.settings.element.append(math_props)
math_font = math_props.find(qn("m:mathFont"))
if math_font is None:
    math_font = OxmlElement("m:mathFont")
    math_props.append(math_font)
math_font.set(qn("m:val"), "Latin Modern Math")
# LibreOffice can render a non-round OMML endChr as a closing parenthesis.
# Fixed literal runs preserve the actual delimiter glyphs in PDF and Word.
for delimiter in list(doc.element.xpath(".//m:d")):
    props = delimiter.find(qn("m:dPr"))
    def delimiter_char(name, default):
        item = None if props is None else props.find(qn("m:" + name))
        return default if item is None else item.get(qn("m:val"), default)
    opening = delimiter_char("begChr", "(")
    closing = delimiter_char("endChr", ")")
    if (opening, closing) == ("(", ")"):
        continue
    parent = delimiter.getparent()
    position = parent.index(delimiter)
    nodes = []
    def append_literal(value):
        if value:
            run = OxmlElement("m:r")
            text = OxmlElement("m:t")
            text.text = value
            run.append(text)
            nodes.append(run)
    append_literal(opening)
    expressions = delimiter.findall(qn("m:e"))
    for index, expression in enumerate(expressions):
        if index:
            append_literal(delimiter_char("sepChr", "|"))
        nodes.extend(list(expression))
    append_literal(closing)
    parent.remove(delimiter)
    for offset, node in enumerate(nodes):
        parent.insert(position + offset, node)
# Put equation labels in ordinary Word runs at a right-aligned tab stop.
# LibreOffice removes spacing inside imported OMML text runs; external labels
# keep the number separate without rasterizing the editable equation.
numbered_equations = set()
for paragraph in doc.paragraphs:
    displays = paragraph._p.findall(qn("m:oMathPara"))
    for display in displays:
        equation = display.find(qn("m:oMath"))
        if equation is None or not len(equation):
            continue
        last = equation[-1]
        label_node = last.find(qn("m:t"))
        if label_node is None or not re.fullmatch(r"\s*\(\d+\)", label_node.text or ""):
            continue
        label = label_node.text.strip()
        equation.remove(last)
        while len(equation):
            text_node = equation[-1].find(qn("m:t"))
            if text_node is not None and (text_node.text or "").isspace():
                equation.remove(equation[-1])
            else:
                break
        position = paragraph._p.index(display)
        display.remove(equation)
        paragraph._p.remove(display)
        leading_tab = OxmlElement("w:r")
        leading_tab.append(OxmlElement("w:tab"))
        trailing_tab = OxmlElement("w:r")
        trailing_tab.append(OxmlElement("w:tab"))
        number_run = OxmlElement("w:r")
        number_text = OxmlElement("w:t")
        number_text.text = label
        number_run.append(number_text)
        for offset, node in enumerate([leading_tab, equation, trailing_tab, number_run]):
            paragraph._p.insert(position + offset, node)
        paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
        paragraph.paragraph_format.tab_stops.add_tab_stop(Mm(81), WD_TAB_ALIGNMENT.CENTER)
        paragraph.paragraph_format.tab_stops.add_tab_stop(Mm(162), WD_TAB_ALIGNMENT.RIGHT)
        paragraph.paragraph_format.keep_together = True
        numbered_equations.add(paragraph._p)
for sec in doc.sections:
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.top_margin = sec.bottom_margin = Mm(22)
    sec.left_margin = sec.right_margin = Mm(24)
    sec.header_distance = sec.footer_distance = Mm(10)
for shape in doc.inline_shapes:
    if shape.width > Mm(162):
        ratio = Mm(162) / shape.width
        shape.width = int(shape.width * ratio)
        shape.height = int(shape.height * ratio)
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
for index, p in enumerate(doc.paragraphs):
    if p.style.name == "Title":
        p.text = "Individual moments and a proposed semicircle theorem"
    if p._p.xpath(".//m:oMathPara"):
        p.paragraph_format.keep_together = True
    p.paragraph_format.widow_control = True
    if index + 1 < len(doc.paragraphs):
        following = doc.paragraphs[index + 1]
        if (following._p.xpath(".//m:oMathPara")
                or following._p in numbered_equations
                or following.style.name == "Source Code"):
            p.paragraph_format.keep_with_next = True
for table in doc.tables:
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    ncols = len(table.columns)
    header = table.cell(0, 0).text
    if header.startswith("Frobenius"):
        widths = [2.45, 0.40, 3.50]
    elif header.startswith("Moment"):
        widths = [1.10, 0.65, 4.60]
    else:
        widths = {3:[1.50,2.40,2.45],2:[5.1,1.25]}[ncols]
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
    fld=OxmlElement("w:fldSimple");fld.set(qn("w:instr"),"PAGE")
    field_run=OxmlElement("w:r");field_text=OxmlElement("w:t");field_text.text="1"
    field_run.append(field_text);fld.append(field_run);p._p.append(fld)
doc.core_properties.title="Individual moments and a proposed semicircle theorem"
doc.core_properties.author="Louis Desbiens (human initiator and curator)"
doc.core_properties.subject="AI-developed mathematical research supplement with exact finite checks"
doc.save(root/"INDIVIDUAL_AND_HIGHER_MOMENTS.docx")
if not args.docx_only:
    with tempfile.TemporaryDirectory(prefix="finite-field-lo-") as tmp:
        profile=Path(tmp).as_uri()
        subprocess.run([
            "soffice","-env:UserInstallation="+profile,"--headless","--convert-to",
            "pdf","--outdir",str(build),str(root/"INDIVIDUAL_AND_HIGHER_MOMENTS.docx"),
        ],check=True)
    shutil.copy2(build/"INDIVIDUAL_AND_HIGHER_MOMENTS.pdf",root/"INDIVIDUAL_AND_HIGHER_MOMENTS.pdf")
print(root/"INDIVIDUAL_AND_HIGHER_MOMENTS.docx")
