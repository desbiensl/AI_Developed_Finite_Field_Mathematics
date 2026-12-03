# Release notes

## 2 December 2026 · Reading editions and catalogue

The [catalogue](README.md) lists all eleven works in PDF, LaTeX, Word and Markdown. Supplements 08–11 now share the A4 article layout and Latin Modern fonts of the original print editions. The [verification register](VERIFICATION.md) links each numbered result in those supplements to its statement and argument. The GitHub editions preserve TeX delimiters, cardinalities, matrix rows and cross-references through Markdown rendering.

The [Markdown check](reproducibility/check_markdown_math.py) scans the tracked documents. Run `python reproducibility/check_markdown_math.py --github` to compare the source TeX with GitHub’s Markdown preview.

## 2 November 2026

This package updates manuscript 04 from the 31 October collection and adds two mathematically connected but separately readable companion research artifacts.

- **04 (revised)**: retains original Fourier bound, quaternion group, full proposed monodromy and semicircle sections; adds an explicit characterwise Lang-cover inversion pairing and determinant, characteristic polynomial and norm-extension recurrences; replaces autocorrelation envelope-only result by a proposed exact elliptic Frobenius trace; constructs a candidate geometric projector and explicit genus-two/elliptic quotients.
- **06 (new technical evidence)**: records detailed derivations, matrix and finite-field checks, exact counts, and the unresolved specialist-review dependencies.
- **07 (new standalone identity)**: elementary proposed proof of `C_E(T)=-chi_q(-1)(q+1-#H_T)`, cubic and j-invariant, exact Fourier-energy and trace-sum identities.
- **Code**: seven original verification programs remain unchanged; adds the two prior audit checkers and an additional exact spectral/group-ring checker. The first two produced byte-for-byte matching archived JSON. The new checker passed 512 model tests and 9,280 nonzero shifts.
- **Presentation**: LaTeX/PDF use A4, monochrome Latin Modern Roman and Latin Modern Math; Word companions contain native OMML equations and use the existing editable series typography. Canonical mathematical source is `.tex`; Markdown is a convenience mirror. PDF/Word rendered and visually checked.
- **Attribution**: Louis Desbiens (human initiator and curator); OpenAI's ChatGPT (AI mathematical research contributor). Mathematical conclusions remain candidate results pending independent specialist verification. No claim of novelty or ECDLP speedup.
- **Licenses**: manuscripts/documents CC BY 4.0 to the extent of rights held; Python scripts MIT.

Manuscripts 01, 02, 03 and 05 are unchanged from 31 October 2026 (byte-for-byte source and PDF files). This release does not silently modify those papers. Earlier Article IV PDFs remain part of the historic 31 October archive, not this superseding file.
