# Updating a local checkout

## 2 December 2026 repository review

The update ZIP is based on commit `d5646a4bb3599291106c2847745d5e42af37a806` from the public repository's `main` branch. Every change is an addition or replacement; no tracked file needs deletion.

1. Commit or back up any local edits you want to keep. If your checkout has moved beyond the base commit, compare overlapping changes before replacing them.
2. Extract the ZIP outside your checkout. Copy the **contents of `overlay/`** into the existing repository root, alongside `README.md`. Merge folders and replace matching files. Include `.github/` and the updated `.gitignore`; some file managers hide names beginning with a dot. Keep your existing `.git/` directory.
3. Review `git status` and `git diff --stat`, or use GitHub Desktop. The outer `CHANGE_MANIFEST.json` records each supplied file's path, before/after SHA-256 and change type.
4. From the repository root, run `python reproducibility/check_repository.py --checksums` to confirm the copied release files. The [README](README.md) gives the additional presentation, finite and formal commands.
5. Commit the reviewed update and push your branch. The included workflow will then run the three automated verification jobs on GitHub, if Actions is enabled for the repository.

Copy the files themselves, not the `overlay/` folder as a new child directory. The package contains no Git history, dependency caches, TeX intermediates or credentials. It does not push, publish or create a remote release. The [audit report](reproducibility/AUDIT_2026-12-02.md) explains the changes; the [verification register](VERIFICATION.md) links the new proposition and distinguishes the finite checks, Lean results and remaining proof obligations.

## Archived instructions for the 2 November 2026 edition

If you already uploaded the 31 October edition, **use the update overlay ZIP**: extract it on your computer and copy files into the GitHub repository root, keeping folder names. Files with the same name in `PDF/`, `LaTeX/`, `Word/`, and `Markdown/` replace the prior **04** versions. All **06** and **07** files are additions. Root README, verification register, contributor notes, and Makefile are updated; do not erase the original license texts or original seven checking programs.

If you have not created the GitHub repository yet, use the **complete seven-manuscript ZIP** instead. Upload its extracted contents rather than merely the ZIP. Keep the sources `.tex` alongside PDFs, including the original 01/02/03/05 files. `LaTeX` is authoritative; Word and Markdown are editable convenience copies.

For a reproducible history, create a commit explaining that 2 November updates only Article IV and adds companions and checks. Consider a GitHub release tag `v2026.11.02`. Confirm your GitHub user and commit email metadata before making the repository public. Licenses remain CC BY 4.0 (manuscripts) and MIT (code). No independent specialist proof audit is claimed.
