#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Repair native-equation reader defects and Word glyph fallbacks.

Run from the repository root:
    python reproducibility/repair_word_math.py --check
    python reproducibility/repair_word_math.py Word/03_EDS_Kummer_and_Cyclic_Sequences.docx

Only native OMML and a trailing QED square glyph in word/document.xml are
normalized. Every other ZIP member, prose word, paragraph style and document
metadata is preserved. The inclusion-arrow and QED replacements use equivalent
mathematical text glyphs to avoid colored emoji font fallbacks. The shared
supplement builder applies the same normalization on generation. Requires the
document-build dependencies (python-docx and lxml), not a Microsoft Word install.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from zipfile import ZipFile

from lxml import etree

REPOSITORY = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("supplement_build", REPOSITORY / "research/build_supplement.py")
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)
MATH = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"


def repair(path, check=False):
    path = Path(path)
    if path.suffix.lower() != ".docx":
        raise ValueError(f"Expected a .docx file: {path}")
    before = hashlib.sha256(path.read_bytes()).hexdigest()
    with ZipFile(path) as archive:
        parts = [(info, archive.read(info.filename)) for info in archive.infolist()]
    index = next(i for i, (info, _) in enumerate(parts) if info.filename == "word/document.xml")
    root = etree.fromstring(parts[index][1])
    equations = len(list(root.iter(MATH + "oMath")))
    changes = build.normalize_word_reader_compatibility(root)
    if len(list(root.iter(MATH + "oMath"))) != equations:
        raise ValueError("Native equation count changed during normalization")
    changed = any(changes.values())
    if changed and not check:
        parts[index] = (parts[index][0], etree.tostring(
            root, encoding="UTF-8", xml_declaration=True, standalone=True))
        temporary = path.with_suffix(".docx.tmp")
        with ZipFile(temporary, "w") as archive:
            for info, data in parts:
                archive.writestr(info, data)
        temporary.replace(path)
    return {"path": str(path), "changes": changes, "native_equations": equations,
            "needs_repair" if check else "repaired": changed,
            "before_sha256": before, "after_sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path,
                        help="Word files (default: the seven historical editions)")
    parser.add_argument("--check", action="store_true", help="inspect without modifying files; fail if repair is needed")
    args = parser.parse_args()
    paths = args.paths or sorted((REPOSITORY / "Word").glob("*.docx"))
    results = [repair(path, args.check) for path in paths]
    print(json.dumps({"files": results}, indent=2))
    return int(args.check and any(result["needs_repair"] for result in results))


if __name__ == "__main__":
    raise SystemExit(main())
