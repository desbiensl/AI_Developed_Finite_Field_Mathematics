#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Build a supplement's standalone LaTeX, typeset PDF and editable Word edition."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unicodedata

RESEARCH = Path(__file__).resolve().parent
REPOSITORY = RESEARCH.parent
MATH = re.compile(r"(?ms)^```math\n(.*?)\n```(?=\n|$)|\$\x60([^\x60]+)\x60\$")
PANDOC = os.environ.get("PANDOC", "pandoc")


def read_source(source):
    text = source.read_text(encoding="utf-8")
    top, rest = text.split("\n\n## Abstract\n\n", 1)
    abstract, rest = rest.split("\n\n**Keywords** ", 1)
    keywords, body = rest.split("\n\n", 1)
    title, subtitle, edition, credits = top.split("\n\n", 3)
    metadata = {
        "title": title.removeprefix("# "),
        "subtitle": subtitle.strip("*"),
        "date": edition.replace("**", ""),
        "lang": "en",
    }
    # The document title occupies level one on GitHub. Print sections start at one.
    body = re.sub(r"^(#{2,}) (?:\d+\. )?", lambda m: m[1][1:] + " ", body, flags=re.M)
    body = re.sub(r"^# (Conventions|References(?: and provenance)?|Provenance and reuse)$",
                  r"# \1 {.unnumbered}", body, flags=re.M)
    return metadata, credits, abstract, keywords, body


def portable_markdown(text, word):
    def mathematics(match):
        display = match[1] is not None
        value = match[1] if display else match[2]
        value = re.sub(r"\\lt\b\s*", "<", value)
        value = re.sub(r"\\gt\b\s*", ">", value)
        if word:
            # OMML has no TeX equation tag. Preserve the printed number as math text.
            value = re.sub(r"\\tag\{([^{}]+)\}", r"\\qquad\\text{(\1)}", value)
            value = value.replace(r"\\[0pt]", r"\\")
        delim = "$$" if display else "$"
        return delim + ("\n" if display else "") + value + ("\n" if display else "") + delim

    text = MATH.sub(mathematics, text)
    text = re.sub(r'^<a id="([\w-]+)"></a>$', r'[]{#\1}', text, flags=re.M)

    return text


def word_math(doc, labels):
    """Preserve mathematical alphabets, non-round delimiters and numbered equations in Word readers."""
    from docx.enum.text import WD_TAB_ALIGNMENT
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Mm
    from docx.text.paragraph import Paragraph

    exceptions = {
        "SCRIPT": dict(zip("BEFHILMRego", "ℬℰℱℋℐℒℳℛℯℊℴ")),
        "DOUBLE-STRUCK": dict(zip("CHNPQRZ", "ℂℍℕℙℚℝℤ")),
        "FRAKTUR": dict(zip("CHIRZ", "ℭℌℑℜℨ")),
    }

    def letter(char, alphabet):
        if char in exceptions.get(alphabet, {}):
            return exceptions[alphabet][char]
        if alphabet == "BOLD" and char in "0123456789":
            return chr(0x1D7CE + int(char))
        if char.isascii() and char.isalpha():
            case = "CAPITAL" if char.isupper() else "SMALL"
            try:
                return unicodedata.lookup(f"MATHEMATICAL {alphabet} {case} {char.upper()}")
            except KeyError:
                return char
        return char

    # Some readers drop the OMML script property, conflating a sheaf and an ordinary variable.
    for props in doc.element.xpath('.//m:r/m:rPr[m:scr or m:sty[@m:val="b"]]'):
        script = props.find(qn("m:scr"))
        alphabet = script.get(qn("m:val"), "").upper() if script is not None else "BOLD"
        text = props.getparent().find(qn("m:t"))
        if text is not None and text.text:
            converted = "".join(letter(c, alphabet) for c in text.text)
            if converted == text.text:
                continue
            text.text = converted
            if script is not None:
                props.remove(script)
            style = props.find(qn("m:sty"))
            if style is None:
                style = OxmlElement("m:sty")
                props.append(style)
            style.set(qn("m:val"), "p")

    def literal(value):
        run = OxmlElement("m:r")
        text = OxmlElement("m:t")
        text.text = value
        run.append(text)
        return run

    # Use literal glyphs for non-round fences. LibreOffice substitutes a closing
    # parenthesis for some OMML endChr values when importing native equations.
    for fence in reversed(doc.element.xpath(".//m:d")):
        props = fence.find(qn("m:dPr"))
        def character(name, default):
            item = props.find(qn("m:" + name)) if props is not None else None
            return default if item is None else item.get(qn("m:val"), default)
        start, end = character("begChr", "("), character("endChr", ")")
        if (start, end) == ("(", ")"):
            continue
        replacement = [literal(start)] if start else []
        for i, expr in enumerate(fence.findall(qn("m:e"))):
            if i:
                replacement.append(literal(character("sepChr", "|")))
            replacement.extend(list(expr))
        if end:
            replacement.append(literal(end))
        parent = fence.getparent()
        index = parent.index(fence)
        parent.remove(fence)
        for i, node in enumerate(replacement):
            parent.insert(index + i, node)

    # Keep equation numbers outside the native math runs so they right-align.
    displays = doc.element.xpath(".//m:oMathPara")
    if len(displays) != len(labels):
        raise ValueError("Word display equation count differs from the Markdown source")
    for display, label in zip(displays, labels):
        if label is None:
            continue
        equation = display.find(qn("m:oMath"))
        last = equation[-1]
        number = last.find(qn("m:t"))
        if number is None or (number.text or "").strip() != f"({label})":
            raise ValueError(f"Equation tag {label} was lost in Word conversion")
        equation.remove(last)
        paragraph = display.getparent()
        index = paragraph.index(display)
        paragraph.remove(display)
        leading, trailing, tag = (OxmlElement("w:r") for _ in range(3))
        leading.append(OxmlElement("w:tab"))
        trailing.append(OxmlElement("w:tab"))
        number = OxmlElement("w:t")
        number.text = f"({label})"
        tag.append(number)
        for offset, node in enumerate((leading, equation, trailing, tag)):
            paragraph.insert(index + offset, node)
        layout = Paragraph(paragraph, doc).paragraph_format
        layout.tab_stops.add_tab_stop(Mm(78), WD_TAB_ALIGNMENT.CENTER)
        layout.tab_stops.add_tab_stop(Mm(156), WD_TAB_ALIGNMENT.RIGHT)
        layout.keep_together = True


def style_word(path, metadata, labels):
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Mm, Pt, RGBColor

    doc = Document(path)
    word_math(doc, labels)
    doc.core_properties.title = metadata["title"]
    doc.core_properties.author = ""
    doc.core_properties.last_modified_by = ""
    doc.core_properties.subject = metadata["date"] + ". Curated by Louis Desbiens."
    for section in doc.sections:
        section.page_width, section.page_height = Mm(210), Mm(297)
        section.top_margin, section.bottom_margin = Mm(25), Mm(24)
        section.left_margin = section.right_margin = Mm(27)
        footer = section.footer.paragraphs[0]
        footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
        page = OxmlElement("w:fldSimple")
        page.set(qn("w:instr"), "PAGE")
        footer._p.append(page)
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = "Latin Modern Roman", Pt(11)
    normal.paragraph_format.line_spacing = 1.12
    normal.paragraph_format.space_after = Pt(3)
    for style in doc.styles:
        if style.style_id in ("Title", "Subtitle") or style.style_id.startswith("Heading"):
            style.font.name = "Latin Modern Roman"
            style.font.color.rgb = RGBColor(0, 0, 0)
            for element in style.element.xpath(".//w:rFonts"):
                for attrib in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
                    element.attrib.pop(qn("w:" + attrib), None)
    math_props = doc.settings.element.find(qn("m:mathPr"))
    if math_props is None:
        math_props = OxmlElement("m:mathPr")
        doc.settings.element.append(math_props)
    math_font = math_props.find(qn("m:mathFont"))
    if math_font is None:
        math_font = OxmlElement("m:mathFont")
        math_props.insert(0, math_font)
    math_font.set(qn("m:val"), "Latin Modern Math")
    for shape in doc.inline_shapes:
        if shape.width > Mm(156):
            shape.height = int(shape.height * Mm(156) / shape.width)
            shape.width = Mm(156)
    for table in doc.tables:
        for i, row in enumerate(table.rows):
            prop = row._tr.get_or_add_trPr()
            prop.append(OxmlElement("w:cantSplit"))
            if i == 0:
                prop.append(OxmlElement("w:tblHeader"))
    doc.save(path)


def build(source, *, tex_only=False, docx_only=False, pdf_only=False):
    source = Path(source).resolve()
    data, credits, abstract, keywords, body = read_source(source)
    folder = source.parent
    data["source-directory"] = folder.relative_to(REPOSITORY).as_posix()
    header = folder / "report_header.tex"
    if not header.exists():
        header = folder / "print-header.tex"
    build_dir = folder / "build"
    build_dir.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="supplement-", dir=build_dir) as working:
        stage = Path(working)
        meta = stage / "metadata.json"
        meta.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        common = [PANDOC, "--from=markdown+tex_math_dollars", "--standalone",
                  "--number-sections", "--resource-path=.", "--metadata-file", str(meta),
                  "--lua-filter", str(RESEARCH / "supplement-layout.lua")]
        tex = stage / source.with_suffix(".tex").name
        # Raw TeX fences affect only the LaTeX edition; Pandoc still parses the abstract's math.
        front = (credits + "\n\n```{=latex}\n\\begin{abstract}\n```\n\n" + abstract +
                 "\n\n```{=latex}\n\\end{abstract}\n```\n\n**Keywords** " + keywords)
        latex_args = ["-t", "latex", "--include-in-header", str(RESEARCH / "supplement-style.tex"),
                      "--include-in-header", str(header), "-V", "documentclass=article",
                      "-V", "papersize=a4", "-V", "fontsize=11pt",
                      "-V", "geometry=top=25mm,bottom=24mm,left=27mm,right=27mm",
                      "-V", "mainfont=Latin Modern Roman", "-V", "mathfont=Latin Modern Math",
                      "-V", "indent=true", "-o", str(tex)]
        subprocess.run(common + latex_args, cwd=folder, check=True, text=True,
                       input=portable_markdown(front + "\n\n" + body, False))
        outputs = [tex]
        if not tex_only and not pdf_only:
            docx = tex.with_suffix(".docx")
            front = credits + "\n\n# Abstract {.unnumbered}\n\n" + abstract + "\n\n**Keywords** " + keywords
            subprocess.run(common + ["--fail-if-warnings", "-t", "docx", "-o", str(docx)], cwd=folder, check=True,
                           text=True, input=portable_markdown(front + "\n\n" + body, True))
            labels = [re.search(r"\\tag\{([^{}]+)\}", match[1])
                      for match in MATH.finditer(front + "\n\n" + body) if match[1] is not None]
            style_word(docx, data, [label[1] if label else None for label in labels])
            outputs.append(docx)
        if not tex_only and not docx_only:
            command = [os.environ.get("XELATEX", "xelatex"), "-interaction=nonstopmode",
                       "-halt-on-error", "-file-line-error", "-output-directory", str(stage), str(tex)]
            for _ in range(2):
                run = subprocess.run(command, cwd=folder, stdout=subprocess.PIPE,
                                     stderr=subprocess.STDOUT, text=True)
                if run.returncode:
                    raise RuntimeError(f"{tex.name} failed to compile\n" + run.stdout[-4500:])
            outputs.append(tex.with_suffix(".pdf"))
        for output in outputs:
            output.replace(folder / output.name)
            print((folder / output.name).relative_to(REPOSITORY), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sources", nargs="+", type=Path)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--tex-only", action="store_true")
    group.add_argument("--docx-only", action="store_true", help="write TeX and Word, skipping PDF")
    group.add_argument("--pdf-only", action="store_true", help="write TeX and PDF, skipping Word")
    args = parser.parse_args()
    for source in args.sources:
        build(source, tex_only=args.tex_only, docx_only=args.docx_only, pdf_only=args.pdf_only)


if __name__ == "__main__":
    main()
