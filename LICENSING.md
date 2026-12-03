# Reuse licenses and attribution

**Principal edition dated 31 October 2026, with a 2 November 2026 revision of Article IV, two companion manuscripts and four research supplements through 1 December 2026.** This is a **mixed-license** repository. The
licenses below apply only to copyright or similar rights that the respective
licensor has authority to grant; no exclusive ownership of mathematical facts,
identities, public-domain material or third-party publications is asserted.

| Material | License | Full text |
| --- | --- | --- |
| `LaTeX/`, `PDF/`, `Word/`, `Markdown/` (five principal manuscripts plus two companions) | **Creative Commons Attribution 4.0 International (CC BY 4.0)** | [`LICENSE`](LICENSE); [official text](https://creativecommons.org/licenses/by/4.0/legalcode) |
| Repository prose documentation, including `README.md`, `PROVENANCE.md`, `VERIFICATION.md`, release notes and recorded computational outputs (`*.json`, `*.txt`, `*.log`) | **CC BY 4.0**, to the extent protected | [`LICENSE`](LICENSE) |
| Python scripts in `computational-checks/` | **MIT License** | [`computational-checks/LICENSE`](computational-checks/LICENSE) |
| Supplement prose, mathematical sources, figures, PDFs and Word editions (08–11) | **CC BY 4.0** | [`LICENSE`](LICENSE) |
| Lean source; supplement figure scripts; Python, JavaScript and Lua verification, presentation and build programs; the root Makefile and GitHub Actions workflow | **MIT License** | [`computational-checks/LICENSE`](computational-checks/LICENSE) |
| Named third-party literature, software packages and dependencies | **Their own terms** | See the cited works and upstream projects |

The root `LICENSE` contains the complete CC BY 4.0 legal code. The
`computational-checks/LICENSE` file provides the MIT text for standalone
software. Do not infer that the CC BY root license overrides the MIT grant for
scripts. These licenses permit reuse, including modifications and commercial
uses, subject to the respective terms. Attribution under CC BY requires
acknowledgment of contributors designated for credit, a link to the license,
and identification of changes.

## Suggested attribution for reuse

> *Explorations in finite-field mathematics: AI-developed research artifacts
> pending independent verification*. Public collection, edition dated
> 31 October 2026, with subsequent supplements through 1 December 2026. Curator: Louis Desbiens. AI mathematical
> research contributor: OpenAI's ChatGPT. Licensed text and documents under
> CC BY 4.0. Cite the specific manuscript and edition. See the [citation guide](CITATION.md).

For the code, retain the included MIT copyright and permission notices.
The name of an acknowledged contributor does not indicate endorsement of
revisions or certification of results. ChatGPT is identified as an AI
mathematical contributor, not a legal rightsholder or conventional coauthor.

## Scientific status and limits

The mathematical theorems and proposed proofs have **not** received an
independent specialist audit. The [formal coverage](formal/README.md) identifies the elementary results checked in Lean. The
license grants **reuse permissions**; it does **not** warrant mathematical
correctness, scientific originality, suitability for cryptography, or expert
endorsement. Disclaimers do not remove ordinary responsibilities for honest
provenance descriptions and respecting others' rights. These materials may
include AI-generated text for which the availability and scope of copyright
protection can vary by jurisdiction; any license grant is limited to rights
actually held.

The public repository is [AI_Developed_Finite_Field_Mathematics](https://github.com/desbiensl/AI_Developed_Finite_Field_Mathematics). The 2 December 2026 corrections and additions follow the same license scopes. Dependency packages retain their upstream licenses; the pinned MathJax dependency is installed separately and is not bundled in the update archive.
