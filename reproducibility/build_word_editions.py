#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Rebuild Word editions 04, 06 and 07 from their numbered Markdown mirrors.

The LaTeX manuscripts remain canonical. Synchronize the Markdown mirrors with
those sources before using this command. Native OMML equations, visible equation
numbers, section numbering, bibliography paragraphs and internal links are kept.
The shared supplement postprocessor handles Word/LibreOffice compatibility.

Usage: python reproducibility/build_word_editions.py [04 06 07]
Requires Pandoc 3 and python-docx. It does not build or replace any PDF.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research"))
from build_supplement import (MATH, PANDOC, RESEARCH, equation_label,
                              portable_markdown, style_word)

SUBTITLES = {
    "04": "The quadratic ordinate character, explicit elliptic trace models, and arithmetic components",
    "06": "Arithmetic normalization, geometric projector, and reproducibility dossier",
    "07": "A finite-field identity, cubic models, and spectral consequences",
}


def build(number):
    source = next((ROOT / "Markdown").glob(number + "_*.md"))
    title, body = source.read_text(encoding="utf-8").split("\n", 1)
    if not title.startswith("# "):
        raise ValueError(f"Missing document title in {source}")
    # Manuscript04 already has explicit section numbers. The companion sources
    # use unnumbered headings, so Pandoc supplies their ordinary section numbers.
    explicit_sections = bool(re.search(r"^##\s+1(?:\.|\s)", body, re.M))
    if explicit_sections:
        body = re.sub(r"^(#{2,}) ", lambda m: m[1][1:] + " ", body, flags=re.M)
    else:
        body = body.replace("\n## Abstract\n", "\n# Abstract\n")
    body = re.sub(r"^# (Abstract|References)$", r"# \1 {.unnumbered}", body, flags=re.M)
    metadata = {"title": title[2:], "subtitle": SUBTITLES[number],
                "lang": "en", "source-directory": "Markdown"}
    edition = re.search(r"\*\*Edition:\*\* ([^\n\\]+)", body)
    date = edition[1].strip() if edition else "Historical manuscript edition"
    labels = [equation_label(m[1]) for m in MATH.finditer(body) if m[1] is not None]
    destination = ROOT / "Word" / source.with_suffix(".docx").name
    build_dir = ROOT / "build" / "word-editions"
    build_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=number + "-", dir=build_dir) as temporary:
        stage = Path(temporary)
        meta = stage / "metadata.json"
        meta.write_text(json.dumps(metadata, ensure_ascii=False), encoding="utf-8")
        output = stage / destination.name
        command = [PANDOC, "--from=markdown+tex_math_dollars", "--standalone",
                   "--fail-if-warnings", "--metadata-file", str(meta),
                   "--lua-filter", str(RESEARCH / "supplement-layout.lua"),
                   "--resource-path", str(source.parent), "-t", "docx", "-o", str(output)]
        if not explicit_sections:
            command.append("--number-sections")
        subprocess.run(command, cwd=ROOT, check=True, text=True,
                       input=portable_markdown(body, True))
        style_word(output, {**metadata, "date": date}, labels)
        output.replace(destination)
    print(f"{destination.relative_to(ROOT)}: {len(labels)} native display equations; "
          f"{sum(x is not None for x in labels)} separately aligned equation labels")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("numbers", nargs="*", choices=tuple(SUBTITLES))
    args = parser.parse_args()
    for number in args.numbers or SUBTITLES:
        build(number)


if __name__ == "__main__":
    main()
