#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Run the full finite-check suite without overwriting the archived evidence.

The runner copies the checker sources and input certificate into the output
directory, executes all default scopes, checks that optimized Python is rejected,
and records commands, versions, hashes, exit codes, and archive differences.
No network access or proof assistant is used. Lean verification runs separately.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parents[1]
CHECKERS = (
    ("verify_prime_certificate.py", None, None),
    ("verify_cm_eds.py", "cm_eds_results.json", None),
    ("verify_osculation.py", "validation_results.json", "--output"),
    ("verify_mumford.py", "mumford_results.json", None),
    ("check_finite_algebra.py", None, None),
    ("verify_small_fourier.py", "small_fourier_results.json", None),
    ("verify_revision_identities.py", "revision_identity_results.json", None),
    ("verify_rank_two_model.py", "rank_two_results.json", "--output"),
    ("verify_frobenius_extensions.py", "extension_results.json", "--output"),
    ("verify_autocorrelation_spectral.py", "autocorrelation_spectral_results.json", "--output"),
    ("verify_research_extensions.py", "../research/2026-11-review/extension_results.json", "--output"),
    ("verify_twist_torsion.py", "../research/2026-11-28-twist-torsion/twist_torsion_results.json", "--output"),
    ("verify_individual_fourth.py", "../research/2026-11-29-individual-higher-moments/individual_fourth_results.json", "--output"),
    ("verify_higher_moments.py", "../research/2026-11-29-individual-higher-moments/higher_moments_results.json", "--output"),
    ("verify_ordinate_laws.py", "../research/2026-12-01-ordinate-laws/finite_checks.json", "--output"),
    ("verify_all_degree_congruences.py", "../research/2026-11-29-individual-higher-moments/all_degree_congruences_results.json", "--output"),
)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def differences(old, new, path="$", result=None):
    """Report every changed JSON path, including metadata and floating point."""
    if result is None:
        result = []
    if type(old) is not type(new):
        result.append(path)
    elif isinstance(old, dict):
        for key in sorted(old.keys() | new.keys()):
            if key not in old or key not in new:
                result.append(path + "." + key)
            else:
                differences(old[key], new[key], path + "." + key, result)
    elif isinstance(old, list):
        if len(old) != len(new):
            result.append(path + ".length")
        for i, (a, b) in enumerate(zip(old, new)):
            differences(a, b, f"{path}[{i}]", result)
    elif old != new:
        result.append(path)
    return result


def main() -> int:
    if not __debug__:
        raise RuntimeError("Run without -O or -OO: assertions must remain enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "build" / "finite-checks")
    parser.add_argument("--jobs", type=int, default=1, choices=range(1, 5),
                        help="Independent checker processes (default: 1).")
    args = parser.parse_args()
    output = args.output.resolve()
    if output.exists() and any(output.iterdir()):
        parser.error("Output directory must be absent or empty; existing evidence is never overwritten.")
    source = output / "source"
    source.mkdir(parents=True)
    logs = output / "logs"
    logs.mkdir()
    reports = output / "results"
    reports.mkdir()
    originals = ROOT / "computational-checks"
    inputs = [p for p in originals.glob("*.py") if p.name != Path(__file__).name]
    inputs.append(originals / "prime_certificate.json")
    for path in inputs:
        shutil.copy2(path, source / path.name)
    source_hashes = {p.name: digest(p) for p in sorted(inputs)}
    env = dict(os.environ)
    env.pop("PYTHONOPTIMIZE", None)
    started = time.monotonic()
    started_utc = datetime.now(timezone.utc).isoformat()

    def run_one(spec):
        name, archive, option = spec
        command = [sys.executable, name]
        result_path = None
        if archive:
            result_path = source / Path(archive).name
            if option:
                result_path = reports / (Path(name).stem + ".json")
                command += [option, str(result_path)]
        guard = subprocess.run([sys.executable, "-O", name], cwd=source,
                               env=env, capture_output=True, text=True)
        guard_log = logs / (Path(name).stem + ".optimized.log")
        guard_log.write_text(guard.stdout + guard.stderr, encoding="utf-8")
        guard_message = guard.stderr.lower()
        rejected_optimization = (guard.returncode != 0 and
                                 "assertions" in guard_message and
                                 ("enabled" in guard_message or "requires" in guard_message
                                  or "without -o" in guard_message))
        log = logs / (Path(name).stem + ".log")
        t0 = time.monotonic()
        with log.open("w", encoding="utf-8") as stream:
            proc = subprocess.run(command, cwd=source, env=env,
                                  stdout=stream, stderr=subprocess.STDOUT)
        entry = {"script": name, "command": ["python", *command[1:]],
                 "working_directory": "source", "exit_code": proc.returncode,
                 "elapsed_seconds": round(time.monotonic() - t0, 3),
                 "optimized_python_rejected": rejected_optimization,
                 "optimized_exit_code": guard.returncode,
                 "log": str(log.relative_to(output)), "log_sha256": digest(log),
                 "passed": proc.returncode == 0 and rejected_optimization}
        # Make commands usable after the output directory has been moved.
        if option:
            entry["command"][-1] = "../" + str(result_path.relative_to(output))
        if result_path and result_path.exists():
            if result_path.parent == source:
                target = reports / result_path.name
                shutil.copy2(result_path, target)
                result_path = target
            actual = json.loads(result_path.read_text(encoding="utf-8"))
            archived = (originals / archive).resolve()
            entry.update(result=str(result_path.relative_to(output)),
                         result_sha256=digest(result_path),
                         archive=str(archived.relative_to(ROOT)))
            if archived.exists():
                entry["byte_identical_to_archive"] = digest(archived) == digest(result_path)
                entry["json_differences_from_archive"] = differences(
                    json.loads(archived.read_text(encoding="utf-8")), actual)
            for key in ("status", "all_passed", "all_assertions_passed", "totals", "counts",
                        "models", "model_count", "extension_cases", "quadratic_models",
                        "cubic_newton_models", "cubic_newton_characters", "joint_models"):
                if key in actual:
                    entry[key] = actual[key]
        elif result_path:
            entry["passed"] = False
            entry["missing_result"] = True
        print(f"{'PASS' if entry['passed'] else 'FAIL'} {name} "
              f"({entry['elapsed_seconds']:.3f} s)", flush=True)
        return entry

    entries = []
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futures = {pool.submit(run_one, spec): spec[0] for spec in CHECKERS}
        for future in as_completed(futures):
            try:
                entries.append(future.result())
            except Exception as exc:
                entries.append({"script": futures[future], "passed": False,
                                "runner_error": repr(exc)})
    order = {spec[0]: i for i, spec in enumerate(CHECKERS)}
    entries.sort(key=lambda row: order[row["script"]])
    passed = len(entries) == len(CHECKERS) and all(row["passed"] for row in entries)
    report = {"scope": f"All {len(CHECKERS)} default finite-check scopes; no Lean or general-proof certification.",
              "started_utc": started_utc,
              "python": platform.python_version(), "numpy": version("numpy"),
              "sympy": version("sympy"), "assertions_enabled": __debug__,
              "jobs": args.jobs, "source_sha256": source_hashes,
              "elapsed_seconds": round(time.monotonic() - started, 3),
              "all_passed": passed, "checks": entries,
              "archive_comparison_note": "All changed JSON paths are reported; Python/version, source hash, "
              "elapsed time, path metadata and floating-point changes are not silently discarded."}
    (output / "REPORT.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Report: {output / 'REPORT.json'}", flush=True)
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
