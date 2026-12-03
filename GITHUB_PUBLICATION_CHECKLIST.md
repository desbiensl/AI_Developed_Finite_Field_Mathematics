# Release verification checklist

## 2 December 2026 repository review

The current update is based on public commit `d5646a4bb3599291106c2847745d5e42af37a806`. Follow the [copy-over instructions](GITHUB_UPDATE_INSTRUCTIONS.md). The [audit report](reproducibility/AUDIT_2026-12-02.md) gives the evidence and its scope.

- [x] Preserve the eleven manuscript edition sets and the stated curator/contributor roles.
- [x] Repair GitHub math conversion and verify extracted TeX and native MathML separately.
- [x] Compile the maintained TeX sources and inspect every manuscript PDF page.
- [x] Repair the native Word equations, equation numbering, references and clipped table content; inspect the final Word editions.
- [x] Run all 16 Python checkers at their default scopes, with all optimization guards enabled and tested.
- [x] Build the pinned Lean project and audit all 24 maintained declarations and their axioms.
- [x] Add the new supplement10 Proposition7 to the verification register and state the formal/computational boundaries.
- [x] Keep historical computational outputs and preserve new evidence in a separate dated archive.
- [x] Verify local links, edition completeness and the SHA-256 inventory.
- [ ] After copying the overlay, review local changes, commit and push.
- [ ] Inspect the first hosted GitHub Actions run and the published06/07 pages after the push.

The last two steps belong to the local publishing workflow. Preparing the archive does not perform either action. The repository continues to present proposed mathematical results with scoped finite and formal evidence; independent specialist review of the advanced geometric proofs remains pending.

## Historical editions

The principal manuscripts retain their 31 October 2026 mathematical edition dates. Article04 and companions06/07 retain their 2 November dates, with the documented reference and convenience-format corrections in this review. Supplements08–11 keep their individual edition dates; supplement10 also records its 2 December mathematical revision. Earlier release details remain in [RELEASE_NOTES.md](RELEASE_NOTES.md) and Git history.
