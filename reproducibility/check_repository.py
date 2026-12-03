#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check local Markdown links, anchors and the eleven document-edition sets.

This is a structural publication check. It does not certify mathematical proofs
or replace native MathML and PDF visual review. Run from any working directory.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit
import zipfile
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
IGNORED = {".git", ".lake", ".venv", "node_modules", "build", "__pycache__"}
FENCE = re.compile(r"(?ms)^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1[ \t]*(?:\n|$)")
SHIELDED = re.compile(r"\$`[^`]+`\$")
INLINE = re.compile(r"(?<!\\)\$[^$\n]+\$")
LINK = re.compile(r"!?\[[^\]\n]*\]\(([^()\s]+)(?:\s+\"[^\"]*\")?\)")
OMML = "{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath"


def public_files():
    """Include new files, while keeping build and dependency trees out."""
    try:
        raw = subprocess.check_output(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            cwd=ROOT, stderr=subprocess.DEVNULL)
        paths = [ROOT / p.decode() for p in raw.split(b"\0") if p]
    except (FileNotFoundError, subprocess.CalledProcessError):
        paths = ROOT.rglob("*")
    return sorted(p for p in set(paths) if p.is_file()
                  and not IGNORED.intersection(p.relative_to(ROOT).parts))


def prose(text):
    # Mathematical expressions such as E[2](k) are not Markdown hyperlinks.
    text = FENCE.sub("", text)
    text = SHIELDED.sub("", text)
    text = INLINE.sub("", text)
    return text


def anchors(text):
    values = set(re.findall(r'<a\s+(?:id|name)=[\"\']([^\"\']+)[\"\']', text))
    seen = {}
    for line in FENCE.sub("", text).splitlines():
        match = re.match(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
        if not match:
            continue
        title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", match[1])
        title = re.sub(r"<[^>]*>", "", title).lower()
        slug = re.sub(r"[^\w\- ]", "", title).replace(" ", "-")
        occurrence = seen.get(slug, 0)
        seen[slug] = occurrence + 1
        values.add(slug if occurrence == 0 else f"{slug}-{occurrence}")
    return values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write the structural audit as JSON")
    parser.add_argument("--checksums", action="store_true", help="verify SHA256SUMS.txt")
    args = parser.parse_args()
    files = public_files()
    markdown = [p for p in files if p.suffix == ".md"]
    anchor_map = {p.resolve(): anchors(p.read_text(encoding="utf-8")) for p in markdown}
    errors = []
    local_links = 0
    for path in markdown:
        for link in LINK.finditer(prose(path.read_text(encoding="utf-8"))):
            target = urlsplit(link[1].strip("<>"))
            if target.scheme or target.netloc:
                continue
            local_links += 1
            dest = (path.parent / unquote(target.path)).resolve() if target.path else path.resolve()
            if not dest.is_relative_to(ROOT):
                errors.append(f"{path.relative_to(ROOT)}: link leaves repository: {link[1]}")
            elif not dest.exists():
                errors.append(f"{path.relative_to(ROOT)}: missing target: {link[1]}")
            elif target.fragment and dest.suffix == ".md":
                fragment = unquote(target.fragment)
                if fragment not in anchor_map.get(dest, set()):
                    errors.append(f"{path.relative_to(ROOT)}: missing anchor: {link[1]}")

    editions = []
    for tex in sorted((ROOT / "LaTeX").glob("*.tex")):
        editions.append({"source": tex, "markdown": ROOT / "Markdown" / (tex.stem + ".md"),
                         "pdf": ROOT / "PDF" / (tex.stem + ".pdf"),
                         "word": ROOT / "Word" / (tex.stem + ".docx")})
    for directory in sorted((ROOT / "research").glob("20*")):
        for md in sorted(directory.glob("*.md")):
            editions.append({"source": md, "latex": md.with_suffix(".tex"),
                             "pdf": md.with_suffix(".pdf"), "word": md.with_suffix(".docx")})
    native_equations = {}
    for edition in editions:
        for kind, path in edition.items():
            if not path.is_file():
                errors.append(f"Missing {kind} edition: {path.relative_to(ROOT)}")
            elif kind == "pdf" and not path.read_bytes().startswith(b"%PDF-"):
                errors.append(f"Invalid PDF signature: {path.relative_to(ROOT)}")
            elif kind == "word":
                try:
                    with zipfile.ZipFile(path) as archive:
                        xml = ElementTree.fromstring(archive.read("word/document.xml"))
                    count = sum(1 for _ in xml.iter(OMML))
                    native_equations[path.relative_to(ROOT).as_posix()] = count
                    if not count:
                        errors.append(f"No native equations in {path.relative_to(ROOT)}")
                except (zipfile.BadZipFile, KeyError, ElementTree.ParseError) as exc:
                    errors.append(f"Invalid Word file {path.relative_to(ROOT)}: {exc}")
    if len(editions) != 11:
        errors.append(f"Expected eleven edition sets, found {len(editions)}")

    checked_hashes = 0
    if args.checksums:
        recorded = set()
        for line in (ROOT / "SHA256SUMS.txt").read_text().splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            match = re.fullmatch(r"([0-9a-f]{64}) [ *](.+)", line)
            if not match:
                errors.append(f"Malformed checksum record: {line}")
                continue
            path = ROOT / match[2]
            if match[2] in recorded:
                errors.append(f"Duplicate checksum record: {match[2]}")
            recorded.add(match[2])
            if not path.resolve().is_relative_to(ROOT):
                errors.append(f"Checksum path leaves repository: {match[2]}")
                continue
            if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != match[1]:
                errors.append(f"Checksum mismatch: {match[2]}")
            checked_hashes += 1
        expected = {p.relative_to(ROOT).as_posix() for p in files
                    if p.name != "SHA256SUMS.txt"}
        for name in sorted(expected - recorded):
            errors.append(f"Missing checksum record: {name}")
        for name in sorted(recorded - expected):
            errors.append(f"Unexpected checksum record: {name}")

    result = {"status": "PASS" if not errors else "FAIL", "markdown_files": len(markdown),
              "local_links": local_links, "edition_sets": len(editions),
              "word_native_equations": native_equations,
              "checksums_verified": checked_hashes, "errors": errors,
              "scope": "Repository structure, local Markdown link targets and native Word equation presence; not a proof or visual certification."}
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    raise SystemExit(1 if errors else 0)


if __name__ == "__main__":
    main()
