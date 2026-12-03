#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Rebuild this supplement with the shared typesetting and Word pipeline."""
from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    subprocess.run([sys.executable, str(folder.parent / "build_supplement.py"),
                    str(folder / "INDIVIDUAL_AND_HIGHER_MOMENTS.md"), *sys.argv[1:]], check=True)
