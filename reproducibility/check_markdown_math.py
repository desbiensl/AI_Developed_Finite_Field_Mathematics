#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check Markdown extraction, GitHub restrictions and native MathML compatibility.

The default check is local and dependency-free. --render parses all expressions
with pinned MathJax 4.1.3 (run npm ci --prefix reproducibility first). --github
also compares TeX extraction against GitHub's stateless Markdown preview API;
that API does not itself typeset the expressions. --preview-dir writes local,
network-free HTML galleries using the generated native MathML.
"""
import argparse
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
from html import escape
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
PREVIEW = "https://api.github.com/markdown"
# Observed in GitHub's public renderer on 2026-12-03 UTC. This list can change;
# a local pass is not a guarantee about future versions of the hosted service.
GITHUB_RENDERER = "https://github.githubassets.com/assets/chunk-lazy-element-math-renderer-31c2a838084b2b6d.js"
GITHUB_CONVERTER = "https://github.githubassets.com/assets/chunk-33520-a541a2141231fca6.js"
FORBIDDEN_MACROS = (
    "DeclareMathOperator", "DeclarePairedDelimiters", "renewtagform", "newtagform",
    "colorbox", "fcolorbox", "hphantom", "vphantom", "phantom", "operatorname",
    "Newextarrow", "definecolor", "mathchoice", "unicode", "mmlToken",
)
TOKEN = re.compile(
    r"^ {0,3}(?P<fence>`{3,}|~{3,})(?P<info>[^\n]*)\n"
    r"(?P<block>.*?)^ {0,3}(?P=fence)[ \t]*$"
    r"|\$\x60(?P<shielded>[^\x60]+?)\x60\$"
    r"|(?P<code>`+)(?P<verbatim>.*?)(?P=code)"
    r"|\$\$(?P<display>.+?)\$\$"
    r"|(?<![\\\w])\$(?P<inline>[^\s$](?:[^$\n]*?[^\s$])?)\$(?!\d)",
    re.M | re.S,
)


def math_records(source):
    """Retain locations, and never treat code examples as live mathematics."""
    for match in TOKEN.finditer(source):
        group = None
        kind = "inline"
        if match["fence"]:
            if match["info"].strip() == "math":
                group, kind = "block", "display"
        elif match["shielded"] is not None:
            group = "shielded"
        elif match["display"] is not None:
            group, kind = "display", "display"
        elif match["inline"] is not None:
            group = "inline"
        if group:
            yield {
                "kind": kind, "tex": match[group].strip(),
                "line": source.count("\n", 0, match.start(group)) + 1,
            }


def source_math(source):
    """The original public helper retained for callers and regression tests."""
    for record in math_records(source):
        yield record["kind"], record["tex"]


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
            self.expressions.append((self.kind, rendered[len(delimiter):-len(delimiter)].strip()))
            self.kind = None


def github_preview(source):
    # The public API returns transient HTML and does not create a commit, issue,
    # comment, or other published object. Only public repository text is sent.
    payload = {"text": source, "mode": "gfm",
               "context": "desbiensl/AI_Developed_Finite_Field_Mathematics"}
    request = Request(PREVIEW, data=json.dumps(payload).encode(),
                      headers={"Content-Type": "application/json",
                               "Accept": "application/vnd.github+json",
                               "User-Agent": "finite-field-presentation-check"})
    parser = PreviewMath()
    with urlopen(request, timeout=40) as response:
        parser.feed(response.read().decode("utf-8"))
    parser.close()
    return parser.expressions


def restrictions(tex):
    """Presentation rules justified by observed GitHub failures."""
    errors = []
    banned = [name for name in FORBIDDEN_MACROS if "\\" + name in tex]
    if banned:
        errors.append("GitHub forbids: " + ", ".join(banned))
    if re.search(r"(?<!\\)#", tex):
        errors.append("unescaped # in mathematics")
    if re.search(r"\\tag\*?\s*\{", tex):
        errors.append("use a visible equation number instead of tag (native MathML labelled-row defect)")
    if re.search(r"\\begin\{align\*?\}", tex):
        errors.append("use aligned with visible row numbers instead of align")
    if re.search(r"\\\\[ \t]*(?:\r\n|\r|\n)", tex):
        errors.append("terminate math rows with [0pt] to preserve backslashes in GitHub extraction")
    if re.search(r"\\(?:newcommand|renewcommand|def|gdef|require)\b", tex):
        errors.append("custom macro definitions/packages are not portable between independent expressions")
    if re.search(r"\\(?:eqref|ref)\{", tex):
        errors.append("use a Markdown anchor link instead of an unresolved TeX cross-reference")
    if tex.count("{") + 1 > 1000:
        errors.append("exceeds GitHub's observed per-expression brace budget")
    return errors


def markdown_files(selected):
    excluded = {".git", "node_modules", "build", ".lake", "__pycache__"}
    if selected:
        return sorted({p.resolve() for p in selected})
    try:
        # Include newly added files: a release check must not silently omit them.
        raw = subprocess.check_output(
            ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z", "--", "*.md"],
            cwd=ROOT, stderr=subprocess.DEVNULL)
        return sorted({ROOT / p.decode("utf-8") for p in raw.split(b"\0") if p and (ROOT / p.decode("utf-8")).is_file()
                       and not excluded.intersection(Path(p.decode("utf-8")).parts)})
    except (OSError, subprocess.CalledProcessError):
        return sorted(p for p in ROOT.rglob("*.md") if not excluded.intersection(p.relative_to(ROOT).parts))


def render(expressions, include_mathml):
    command = [os.environ.get("NODE", "node"), str(ROOT / "reproducibility/render_markdown_math.cjs")]
    run = subprocess.run(command, input=json.dumps({"expressions": expressions, "include_mathml": include_mathml}),
                         text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if run.returncode:
        raise RuntimeError("MathJax renderer failed. Install dependencies with "
                           "npm ci --prefix reproducibility.\n" + run.stderr[-3000:])
    result = json.loads(run.stdout)
    if len(result["results"]) != len(expressions):
        raise RuntimeError("MathJax did not return one result for every expression")
    return result


def write_previews(folder, records, rendered):
    folder.mkdir(parents=True, exist_ok=True)
    files = {}
    for record, result in zip(records, rendered):
        files.setdefault(record["file"], []).append((record, result))
    links = []
    for file, equations in files.items():
        name = file.replace("/", "__").removesuffix(".md") + ".html"
        blocks = []
        for record, result in equations:
            blocks.append(f'<section><p class="location">Line {record["line"]} · {escape(record["kind"])}</p>'
                          f'<div class="equation">{result.get("mathml", "")}</div>'
                          f'<details><summary>TeX source</summary><pre>{escape(record["tex"])}</pre></details></section>')
        page = ('<!doctype html><html lang="en"><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width, initial-scale=1">'
                f'<title>{escape(file)} — native MathML inspection</title>'
                '<style>body{max-width:1050px;margin:40px auto;padding:0 24px;color:#17212b;font:17px/1.55 Georgia,serif}'
                'h1{font:600 25px/1.3 system-ui;overflow-wrap:anywhere}section{padding:18px 0;border-top:1px solid #d8dee4}'
                '.location,summary{font:13px system-ui;color:#52606d}.equation{overflow-x:auto;padding:16px 0}'
                'math{font-size:20px}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:13px/1.5 monospace}'
                '</style>'
                f'<h1>{escape(file)}</h1><p>Local MathJax 4.1.3 output, displayed as native MathML. '
                'This gallery is an inspection aid, not a hosted GitHub screenshot.</p>' + "".join(blocks) + '</html>')
        (folder / name).write_text(page, encoding="utf-8")
        links.append(f'<li><a href="{escape(name)}">{escape(file)}</a> ({len(equations)} expressions)</li>')
    (folder / "index.html").write_text('<!doctype html><html lang="en"><meta charset="utf-8">'
                                       '<title>Native MathML inspection</title><h1>Native MathML inspection</h1><ul>'
                                       + "".join(links) + '</ul></html>', encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path, help="Markdown files; default: all repository Markdown")
    parser.add_argument("--github", action="store_true", help="compare math extraction with GitHub's transient preview API")
    parser.add_argument("--render", action="store_true", help="compile every expression to native MathML with pinned MathJax")
    parser.add_argument("--preview-dir", type=Path, help="write local native-MathML HTML galleries (implies --render)")
    parser.add_argument("--json-output", type=Path, help="write machine-readable evidence, including failures")
    args = parser.parse_args()
    paths = markdown_files(args.paths)
    errors, records, file_results = [], [], []
    for path in paths:
        source = path.read_text(encoding="utf-8")
        try:
            name = path.relative_to(ROOT).as_posix()
        except ValueError:
            name = str(path)
        expressions = list(math_records(source))
        for record in expressions:
            record["file"] = name
            for error in restrictions(record["tex"]):
                errors.append({"file": name, "line": record["line"], "error": error})
        budget = sum(record["tex"].count("{") + 1 for record in expressions)
        if budget > 2000:
            errors.append({"file": name, "error": "exceeds GitHub's observed per-document brace budget"})
        extracted = None
        if args.github:
            expected = [(record["kind"], record["tex"]) for record in expressions]
            try:
                actual = github_preview(source)
                extracted = actual == expected
                if not extracted:
                    index = next((i for i, pair in enumerate(zip(actual, expected)) if pair[0] != pair[1]),
                                 min(len(actual), len(expected)))
                    errors.append({"file": name, "error": "GitHub TeX extraction differs", "expression": index + 1,
                                   "expected": expected[index:index + 1], "actual": actual[index:index + 1]})
            except (HTTPError, URLError, TimeoutError, ValueError) as error:
                extracted = False
                errors.append({"file": name, "error": "GitHub preview unavailable: " + str(error)})
        records.extend(expressions)
        file_results.append({"file": name, "sha256": sha256(source.encode()).hexdigest(),
                             "expressions": len(expressions), "github_brace_budget": budget,
                             "github_extraction_passed": extracted})
    rendering = None
    if args.render or args.preview_dir:
        try:
            rendered = render(records, bool(args.preview_dir))
            rendering = {key: rendered[key] for key in ("engine", "version", "output")}
            rendering["expressions_compiled"] = len(rendered["results"])
            for record, result in zip(records, rendered["results"]):
                for error in result["errors"]:
                    errors.append({"file": record["file"], "line": record["line"], "error": error,
                                   "tex": record["tex"], "mathml": result.get("mathml")})
            if args.preview_dir:
                write_previews(args.preview_dir, records, rendered["results"])
        except (OSError, RuntimeError, ValueError) as error:
            errors.append({"error": str(error)})
    report = {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "Markdown source restrictions, optional GitHub extraction and local native-MathML compilation",
        "github_renderer_observed": GITHUB_RENDERER,
        "github_converter_observed": GITHUB_CONVERTER,
        "github_observed_mathjax_version": "4.1.3",
        "files_checked": len(paths), "expressions_checked": len(records),
        "kinds": dict(Counter(record["kind"] for record in records)),
        "github_preview_requested": args.github, "rendering": rendering,
        "files": file_results, "passed": not errors, "errors": errors,
        "limitations": [
            "The preview API verifies Markdown-to-TeX preservation; it does not typeset equations.",
            "The local parser and native MathML compatibility checks are not a guarantee for every browser or future GitHub deployment.",
            "Presentation checks do not establish mathematical correctness.",
        ],
    }
    if args.json_output:
        args.json_output.parent.mkdir(parents=True, exist_ok=True)
        args.json_output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if errors:
        for error in errors[:20]:
            print(f'{error.get("file", "renderer")}:{error.get("line", "-")}: {error["error"]}')
        if len(errors) > 20:
            print(f"... {len(errors) - 20} further errors; see --json-output for the full report.")
        raise SystemExit(1)
    stages = ["source restrictions passed"]
    if args.github:
        stages.append("GitHub extraction preserved")
    if rendering:
        stages.append("all expressions compiled to native MathML")
    print(f'{len(paths)} Markdown files, {len(records)} TeX expressions: ' + "; ".join(stages))


if __name__ == "__main__":
    main()
