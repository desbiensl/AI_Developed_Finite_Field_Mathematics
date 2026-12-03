#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Build the pinned Lean project and reject missing or nonstandard theorem axioms.

Run after the dependency-cache command documented in README.md.  This checks
the declarations listed in Audit.lean, and requires that every theorem in the
two maintained Ordinate source modules is listed there.  It does not assert
that the interfaces' hypotheses have been proved for every geometric object.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import time


ROOT = Path(__file__).resolve().parent
ALLOWED = {'propext', 'Classical.choice', 'Quot.sound'}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lake', default='lake', help='Lake executable from the pinned Lean toolchain.')
    parser.add_argument('--output', type=Path, default=ROOT.parent/'build'/'lean-audit')
    args = parser.parse_args()
    output = args.output.resolve()
    if output.exists() and any(output.iterdir()):
        parser.error('Output directory must be absent or empty to preserve previous evidence.')
    output.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    expected = re.findall(r'^#print axioms (\S+)\s*$', (ROOT/'Audit.lean').read_text(), re.MULTILINE)
    sources = [('Ordinate.lean', 'Ordinate'), ('Ordinate/Examples.lean', 'Ordinate.Seven')]
    declarations = [prefix+'.'+name for path, prefix in sources
                    for name in re.findall(r'^theorem\s+(\w+)', (ROOT/path).read_text(), re.MULTILINE)]
    if len(expected) != len(set(expected)) or set(declarations) != set(expected):
        parser.error('Audit.lean must list each maintained theorem exactly once.')
    commands = [[args.lake, 'env', 'lean', '--version'], [args.lake, 'build'],
                [args.lake, 'env', 'lean', 'Audit.lean']]
    runs = []
    texts = []
    for name, command in zip(('version', 'build', 'axioms'), commands):
        t0 = time.monotonic()
        proc = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
        text = proc.stdout+proc.stderr
        path = output/(name+'.log')
        path.write_text(text, encoding='utf-8')
        runs.append(dict(command=['lake', *command[1:]], exit_code=proc.returncode,
                         elapsed_seconds=round(time.monotonic()-t0, 3),
                         log=path.name, log_sha256=digest(path)))
        texts.append(text)
        if proc.returncode:
            break
    axioms = {}
    if len(texts) == 3 and all(row['exit_code'] == 0 for row in runs):
        for name, values in re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", texts[-1]):
            axioms[name] = [v.strip() for v in values.split(',') if v.strip()]
        for name in re.findall(r"'([^']+)' does not depend on any axioms", texts[-1]):
            axioms[name] = []
    expected_version = (ROOT/'lean-toolchain').read_text().strip().split(':v')[-1]
    version_matches = bool(texts and f'version {expected_version},' in texts[0])
    manifest = json.loads((ROOT/'lake-manifest.json').read_text())
    expected_mathlib = next(p['rev'] for p in manifest['packages'] if p['name'] == 'mathlib')
    git = subprocess.run(['git', '-C', str(ROOT/'.lake/packages/mathlib'), 'rev-parse', 'HEAD'],
                         capture_output=True, text=True)
    actual_mathlib = git.stdout.strip() if git.returncode == 0 else None
    disallowed = {name: sorted(set(values)-ALLOWED) for name, values in axioms.items()
                  if set(values)-ALLOWED}
    passed = (version_matches and actual_mathlib == expected_mathlib and
              len(runs) == 3 and all(row['exit_code'] == 0 for row in runs) and
              set(axioms) == set(expected) and not disallowed)
    files = [ROOT/path for path, _ in sources]+[ROOT/'Audit.lean', ROOT/'lean-toolchain',
            ROOT/'lake-manifest.json', ROOT/'lakefile.toml']
    report = dict(all_passed=passed, checked_utc=datetime.now(timezone.utc).isoformat(),
                  expected_lean_version=expected_version, version_matches=version_matches,
                  expected_mathlib_revision=expected_mathlib, actual_mathlib_revision=actual_mathlib,
                  theorem_count=len(expected), axiom_whitelist=sorted(ALLOWED), axioms=axioms,
                  missing_declarations=sorted(set(expected)-set(axioms)), disallowed_axioms=disallowed,
                  source_sha256={str(p.relative_to(ROOT)):digest(p) for p in files}, commands=runs,
                  elapsed_seconds=round(time.monotonic()-started, 3),
                  scope='Kernel checks of the stated declarations and explicit hypotheses, not the unformalized geometry.')
    (output/'REPORT.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(f"{'PASS' if passed else 'FAIL'}: {len(axioms)}/{len(expected)} theorem axiom reports; {output/'REPORT.json'}")
    return 0 if passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
