#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Compare the repository's TeX expressions with GitHub's stateless Markdown preview."""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
PREVIEW = "https://api.github.com/markdown"
TOKEN = re.compile(
    r"^ {0,3}(?P<fence>`{3,}|~{3,})(?P<info>[^\n]*)\n"
    r"(?P<block>.*?)^ {0,3}(?P=fence)[ \t]*$"
    r"|\$\x60(?P<shielded>[^\x60]+?)\x60\$"
    r"|(?P<code>`+)(?P<verbatim>.*?)(?P=code)"
    r"|\$\$(?P<display>.+?)\$\$"
    r"|(?<![\\\w])\$(?P<inline>[^\s$](?:[^$\n]*?[^\s$])?)\$(?!\d)",
    re.M | re.S,
)


def source_math(source):
    for match in TOKEN.finditer(source):
        if match["fence"]:
            if match["info"].strip() == "math":
                yield "display", match["block"].strip()
        elif match["shielded"] is not None:
            yield "inline", match["shielded"]
        elif match["display"] is not None:
            yield "display", match["display"].strip()
        elif match["inline"] is not None:
            yield "inline", match["inline"]


class PreviewMath(HTMLParser):
    def __init__(self):
        super().__init__()
        self.expressions = []
        self.kind = None
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag == "math-renderer":
            classes = dict(attrs).get("class", "").split()
            self.kind = "display" if "js-display-math" in classes else "inline"
            self.parts = []

    def handle_data(self, data):
        if self.kind:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == "math-renderer" and self.kind:
            delimiter = "$$" if self.kind == "display" else "$"
            rendered = "".join(self.parts).strip()
            if not (rendered.startswith(delimiter) and rendered.endswith(delimiter)):
                raise ValueError("unexpected math delimiters in GitHub preview")
            self.expressions.append((self.kind, rendered[len(delimiter):-len(delimiter)]))
            self.kind = None


def github_preview(source):
    payload = {"text": source, "mode": "gfm",
               "context": "desbiensl/AI_Developed_Finite_Field_Mathematics"}
    request = Request(PREVIEW, data=json.dumps(payload).encode(),
                      headers={"Content-Type": "application/json",
                               "Accept": "application/vnd.github+json",
                               "User-Agent": "finite-field-reading-editions"})
    parser = PreviewMath()
    with urlopen(request, timeout=40) as response:
        parser.feed(response.read().decode("utf-8"))
    parser.close()
    return parser.expressions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--github", action="store_true",
                        help="send each tracked Markdown file to GitHub's preview API and compare the returned TeX")
    args = parser.parse_args()
    files = subprocess.check_output(["git", "ls-files", "-z", "--", "*.md"], cwd=ROOT)
    paths = [ROOT / p.decode("utf-8") for p in files.split(b"\0") if p]
    count = 0
    for path in paths:
        source = path.read_text(encoding="utf-8")
        expressions = list(source_math(source))
        for _, tex in expressions:
            if re.search(r"(?<!\\)#", tex):
                raise SystemExit(f"{path.name}: unescaped # in {tex!r}")
        if args.github:
            actual = github_preview(source)
            if actual != expressions:
                position = next((i for i, pair in enumerate(zip(actual, expressions))
                                 if pair[0] != pair[1]), min(len(actual), len(expressions)))
                raise SystemExit(f"{path.name}: expression {position + 1} differs\n"
                                 f"Source: {expressions[position:position + 1]}\n"
                                 f"GitHub: {actual[position:position + 1]}")
        count += len(expressions)
    print(f"{len(paths)} Markdown files, {count} TeX expressions"
          + (", all preserved by GitHub" if args.github else ""))


if __name__ == "__main__":
    main()
