# Updating a local checkout

## 2 December 2026 reading editions

The update ZIP is based on commit `b3bbcf0`. With your local work committed and your branch up to date, extract the ZIP outside your checkout. Copy the **contents of `overlay/`** into the existing repository root, alongside `README.md`. Merge folders and replace the matching files. Every change in this edition is an addition or replacement.

Review the changes in GitHub Desktop or with `git status` and `git diff --stat`. Commit the changes and push your branch. The ZIP also contains a Git patch for readers who prefer `git apply`. Use one application method. The [catalogue](README.md) links to the four typeset supplements and the [verification register](VERIFICATION.md) links to their numbered results.

## Archived instructions for the 2 November 2026 edition

If you already uploaded the 31 October edition, **use the update overlay ZIP**: extract it on your computer and copy files into the GitHub repository root, keeping folder names. Files with the same name in `PDF/`, `LaTeX/`, `Word/`, and `Markdown/` replace the prior **04** versions. All **06** and **07** files are additions. Root README, verification register, contributor notes, and Makefile are updated; do not erase the original license texts or original seven checking programs.

If you have not created the GitHub repository yet, use the **complete seven-manuscript ZIP** instead. Upload its extracted contents rather than merely the ZIP. Keep the sources `.tex` alongside PDFs, including the original 01/02/03/05 files. `LaTeX` is authoritative; Word and Markdown are editable convenience copies.

For a reproducible history, create a commit explaining that 2 November updates only Article IV and adds companions and checks. Consider a GitHub release tag `v2026.11.02`. Confirm your GitHub user and commit email metadata before making the repository public. Licenses remain CC BY 4.0 (manuscripts) and MIT (code). No independent specialist proof audit is claimed.
