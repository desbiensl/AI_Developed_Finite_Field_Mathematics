#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Refresh the release checksums after an intentional repository change.

Run check_repository.py --checksums to verify a release without rewriting it.
The inventory includes tracked and new unignored files, excluding dependencies,
build output and the checksum manifest itself. Review git status first.
"""
from hashlib import sha256

from check_repository import ROOT, public_files


def main():
    manifest = ROOT / "SHA256SUMS.txt"
    files = [path for path in public_files() if path != manifest]
    records = [f"{sha256(path.read_bytes()).hexdigest()}  {path.relative_to(ROOT).as_posix()}"
               for path in files]
    manifest.write_text("\n".join(records) + "\n", encoding="utf-8")
    print(f"Recorded SHA-256 checksums for {len(records)} public files.")


if __name__ == "__main__":
    main()
