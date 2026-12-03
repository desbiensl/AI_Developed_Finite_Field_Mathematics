# Explorations in finite-field mathematics

**Curator** Louis Desbiens\
**Mathematical development** OpenAI’s ChatGPT

This collection presents proposed mathematical results, their proofs and reproducible finite checks. Independent specialist review is pending. The [verification register](VERIFICATION.md) identifies the evidence for each claim. The [provenance statement](PROVENANCE.md) and [citation guide](CITATION.md) record the contributor roles.

## Manuscripts and research supplements

Entries 01–05 are the principal manuscripts, 06–07 are their companions, and 08–11 are the subsequent research supplements. Each PDF has an editable LaTeX source and companion Word and Markdown editions.

| No. | Mathematical topic | Read | Sources | Word | Editable Markdown |
| --- | --- | --- | --- | --- | --- |
| 01 | Polynomial and rational osculation | [PDF](PDF/01_Osculation_and_Divisor_Reduction.pdf) | [LaTeX](LaTeX/01_Osculation_and_Divisor_Reduction.tex) | [Word](Word/01_Osculation_and_Divisor_Reduction.docx) | [Markdown](Markdown/01_Osculation_and_Divisor_Reduction.md) |
| 02 | Primitive norm-three CM dynamics | [PDF](PDF/02_Primitive_CM_Dynamics_and_Rigidity.pdf) | [LaTeX](LaTeX/02_Primitive_CM_Dynamics_and_Rigidity.tex) | [Word](Word/02_Primitive_CM_Dynamics_and_Rigidity.docx) | [Markdown](Markdown/02_Primitive_CM_Dynamics_and_Rigidity.md) |
| 03 | Division-polynomial covariance and Kummer sequences | [PDF](PDF/03_EDS_Kummer_and_Cyclic_Sequences.pdf) | [LaTeX](LaTeX/03_EDS_Kummer_and_Cyclic_Sequences.tex) | [Word](Word/03_EDS_Kummer_and_Cyclic_Sequences.docx) | [Markdown](Markdown/03_EDS_Kummer_and_Cyclic_Sequences.md) |
| 04 | Quaternionic Fourier transforms and semicircle laws | [PDF](PDF/04_Quaternionic_Elliptic_Fourier.pdf) | [LaTeX](LaTeX/04_Quaternionic_Elliptic_Fourier.tex) | [Word](Word/04_Quaternionic_Elliptic_Fourier.docx) | [Markdown](Markdown/04_Quaternionic_Elliptic_Fourier.md) |
| 05 | Symmetry constraints on scalar observables | [PDF](PDF/05_Symmetry_Constraints_on_Scalar_Observables.pdf) | [LaTeX](LaTeX/05_Symmetry_Constraints_on_Scalar_Observables.tex) | [Word](Word/05_Symmetry_Constraints_on_Scalar_Observables.docx) | [Markdown](Markdown/05_Symmetry_Constraints_on_Scalar_Observables.md) |
| 06 | **Technical companion** -- Frobenius normalization, rank-two geometry, and verification evidence | [PDF](PDF/06_Quaternionic_Fourier_Technical_Evidence.pdf) | [LaTeX](LaTeX/06_Quaternionic_Fourier_Technical_Evidence.tex) | [Word](Word/06_Quaternionic_Fourier_Technical_Evidence.docx) | [Markdown](Markdown/06_Quaternionic_Fourier_Technical_Evidence.md) |
| 07 | **Standalone companion** -- Exact elliptic Frobenius traces for ordinate-character autocorrelation | [PDF](PDF/07_Exact_Elliptic_Autocorrelation_Trace_Identity.pdf) | [LaTeX](LaTeX/07_Exact_Elliptic_Autocorrelation_Trace_Identity.tex) | [Word](Word/07_Exact_Elliptic_Autocorrelation_Trace_Identity.docx) | [Markdown](Markdown/07_Exact_Elliptic_Autocorrelation_Trace_Identity.md) |
| 08 | Finite-field mathematics: research revision and new exact identities | [PDF](research/2026-11-review/RESEARCH_REVISION.pdf) | [LaTeX](research/2026-11-review/RESEARCH_REVISION.tex) | [Word](research/2026-11-review/RESEARCH_REVISION.docx) | [Markdown](research/2026-11-review/RESEARCH_REVISION.md) |
| 09 | Twist-paired fourth moments and rational two-torsion | [PDF](research/2026-11-28-twist-torsion/TWIST_TORSION.pdf) | [LaTeX](research/2026-11-28-twist-torsion/TWIST_TORSION.tex) | [Word](research/2026-11-28-twist-torsion/TWIST_TORSION.docx) | [Markdown](research/2026-11-28-twist-torsion/TWIST_TORSION.md) |
| 10 | Individual moments and a proposed semicircle theorem | [PDF](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.pdf) | [LaTeX](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.tex) | [Word](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.docx) | [Markdown](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.md) |
| 11 | Quadratic and cubic ordinate characters on elliptic curves | [PDF](research/2026-12-01-ordinate-laws/ORDINATE_LAWS.pdf) | [LaTeX](research/2026-12-01-ordinate-laws/ORDINATE_LAWS.tex) | [Word](research/2026-12-01-ordinate-laws/ORDINATE_LAWS.docx) | [Markdown](research/2026-12-01-ordinate-laws/ORDINATE_LAWS.md) |

## 2 December review: rendering, exact congruences and formal coverage

The [review report](reproducibility/AUDIT_2026-12-02.md) documents the repair of GitHub's forbidden-operator error and vertically stacked numbered equations. It also records corrected cross-references, native Word equation repairs, the print review, and the full verification rerun. The previous Markdown preview check preserved TeX but did not test GitHub's subsequent native MathML conversion; the new checks cover both stages.

The revised supplement 10 adds [Proposed Proposition 7](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.md#result-7): an elementary proof of exact moment congruences modulo two, four and eight in every even degree, together with the reduced matrix's characteristic polynomial modulo two. The new exact checker covers 2,326 sign matrices and 352 elliptic models through degree 40. These deductions do not require the later geometric limiting-law argument.

All **16 finite-check programs** passed at their full default scopes, and all 16 reject Python's assertion-disabling optimization mode. The [Lean audit](reproducibility/audit-2026-12-02/formal/REPORT.json) checks **24 declarations**, including the new root-count form of the auxiliary energy identity. The [finite-run report](reproducibility/audit-2026-12-02/finite/REPORT.json) preserves commands, source hashes, outputs and comparisons with the historical records. The finite tests check their documented inputs, and the Lean kernel checks the stated formal declarations. The advanced geometric arguments still require independent specialist review.

## Current research: quadratic and cubic ordinate characters

The **1 December supplement** gives an explicit discrepancy bound for the allowed quadratic spectrum and proves a product-monodromy criterion for the traces along successive isogeny iterates. For a cubic ordinate character it computes the determinant from a single field sum, giving the rotation for a proposed $`SU(3)`$ trace law. A separate rank-three argument identifies the positive triangle term in the quadratic sixth moment.

Read the [mathematical supplement](research/2026-12-01-ordinate-laws/ORDINATE_LAWS.md) or its [PDF](research/2026-12-01-ordinate-laws/ORDINATE_LAWS.pdf). The [finite checks](research/2026-12-01-ordinate-laws/finite_checks.json) include exact cubic extension counts over fields of sizes 49 and 343. The [Lean project and proof coverage](formal/README.md) document the machine-checked elementary results. The geometric proofs await independent specialist review.

## November 29: individual moments and a proposed semicircle theorem

The **29 November note** develops an exact fourth-moment twist difference and
proposed proofs of all fixed higher moments for the individual allowed spectrum.
Read the [report](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.md),
[PDF](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.pdf),
[Word edition](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.docx),
or [LaTeX source](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.tex).

For a nonsingular elliptic curve over $`\mathbf F_q`$ of characteristic greater
than three, put $`d=\lvert E[2](\mathbf F_q)\rvert\in\lbrace1,2,4\rbrace`$.
The observable is $`f(P)=\chi(y(P))`$, with $`f(O)=0`$. Its allowed characters satisfy
$`\psi(S)=\kappa(S)`$ for rational two-torsion $`S`$, where
$`\kappa((e,0))=\chi(-g'(e))`$ and $`\kappa(O)=1`$.
The note covers **both signs of $`\chi(-1)`$ and all three values of $`d`$**.

| Proposed result | Precise scope |
| --- | --- |
| Exact twist difference | An explicit weighted auxiliary-trace formula for $`M_4(E)-M_4(E^{(\delta)})`$, with a uniform $`O(q^{3/2})`$ bound |
| Individual fourth moment | Each curve's allowed spectrum, at exact unit variance, has fourth moment $`2+O(q^{-1/2})`$; the proof is independent of the later convolution-group argument |
| All fixed moments | For $`X=\gamma S_E/\sqrt{dq}`$ on the allowed set, the even moments tend to the Catalan numbers and the odd moments tend to zero, with explicit uniform errors |
| Pointwise support and limiting law | $`\lvert S_E(\psi)\rvert\le2\sqrt{dq}`$; the individual allowed measures converge to the radius-two semicircle law as $`q\to\infty`$ |
| Exact all-degree congruences (2 December addition) | For the integral compressed moment, parity always holds; the stronger modulo-four and modulo-eight formulas have the explicit size and sign hypotheses in Proposition 7 |

Here $`\gamma=1`$ when $`\chi(-1)=1`$ and $`\gamma=-i`$ otherwise, so $`X`$ is real.
The allowed set includes any additional zero coefficient inside it. Full
spectra with $`d\gt 1`$ retain a forced zero atom; the unit-variance scale is defined
when $`N\gt d`$. These are **proposed AI-developed proofs awaiting independent
specialist review**, extending the historical Article IV proposal.

The new finite checks passed on **1,670 fourth-moment models** and **2,602
higher-moment models in 1,301 twist pairs**, with degrees $`1`$ through $`8`$, $`10`$,
and $`12`$ computed. Both checkers reuse the preceding finite-field core; these
are not independent arithmetic implementations or proofs of a limiting law.
See [VERIFICATION.md](VERIFICATION.md) for the coverage and
[computational-checks/README.md](computational-checks/README.md) for the outputs.
Run from the repository root:

~~~sh
python computational-checks/verify_individual_fourth.py
python computational-checks/verify_higher_moments.py
~~~

### Previous step: 28 November twist-paired moments and torsion

The [28 November note](research/2026-11-28-twist-torsion/TWIST_TORSION.md)
([PDF](research/2026-11-28-twist-torsion/TWIST_TORSION.pdf)) gives the unified
twist-pair fourth-moment identity, its auxiliary-trace correction for $`d=2,4`$,
exact spectral compression, and the refinement that at most one extra Fourier
zero can occur inside the allowed set. Its recorded checker covers 11,048 models.
The scope of that argument is a **paired fourth-moment limit**; the individual
and all-moment conclusions above use the additional 29 November arguments.
Its [results](research/2026-11-28-twist-torsion/twist_torsion_results.json)
remain reproducible with `python computational-checks/verify_twist_torsion.py`.

## Scope, status and limitations

### Research supplement: 27 November 2026

The [research revision](research/2026-11-review/RESEARCH_REVISION.md) connects the
CM quotient to recent Hessian/Lattès dynamics and develops exact twist-paired
fourth moments, an autocorrelation formula with rational two-torsion, and an
additive Fourier-complexity bound for the auxiliary elliptic family. It also
proves a generic nonisogeny obstruction for the families at `T` and `Psi(T)`.
See the [PDF](research/2026-11-review/RESEARCH_REVISION.pdf) and
[recorded checks](research/2026-11-review/extension_results.json).

These additions include proposed derivations and exact checks on 7,968 prime-field
curve models. They do not certify the original full convolution-group or
semicircle claims. The dated print editions of manuscripts 01–07 provide the reference texts for those claims.
To reproduce the new tests, run
`python computational-checks/verify_research_extensions.py` from the repository root.

* **Classical mathematical results** cited from published sources are distinguished from newly proposed deductions. Citation alone does not certify that a new application of an existing theorem is sound.
* **Proposed mathematical contributions** are statements and arguments available for expert evaluation; labels like *Proposed Theorem* do not imply peer review.
* **Computational checks** are reproducible finite or symbolic tests on specified inputs. They are not proofs of general statements or independent mathematical audits.
* **Cryptography:** this collection contains **no verified improvement** on elliptic-curve discrete-logarithm algorithms and no general hardness or security theorem.

The most demanding independent-review priorities are the Kummer/geometric independence arguments in Manuscript III and the convolution-group, arithmetic-sector and purity arguments developed in Article IV and the 29 November note. The latter now supplies an explicit extended higher-moment proof; specialist verification remains pending. The exact autocorrelation identity has an elementary proposed proof and extensive finite checks, but no independent specialist certification. See [VERIFICATION.md](VERIFICATION.md).

## Reproducing the PDFs

### Seven historical manuscripts

Install a TeX distribution with LuaLaTeX, latexmk, Latin Modern, unicode-math and the standard packages referenced by the sources. Run:

```sh
make all
```

XeLaTeX is also supported: `make all LATEX_ENGINE=xelatex`. Both engines require the source's fonts and packages.

Generated PDFs appear in `build/` and may be compared with the `PDF/` snapshots. The
`build/` directory contains temporary compilation outputs and is ignored by Git.
**Publish the `LaTeX/` sources with the PDFs:** they are the canonical editable
versions for reproducibility, correction and pull requests. The supplied
`Word/` and `Markdown/` companions are optional for GitHub but included in
this small release archive. The `PDF/` files are versioned reading copies. To change one manuscript, edit the corresponding `LaTeX/*.tex` file and rebuild. Markdown and Word are convenience editions and are not automatically synchronized by the Makefile. After synchronizing the numbered Markdown mirrors of04/06/07 with their LaTeX sources, rebuild those Word files with `python reproducibility/build_word_editions.py 04 06 07`.

### Research supplements 08–11

The four supplements share the A4 layout, Latin Modern text and mathematical fonts of the original manuscripts. Their maintained sources are the linked Markdown files. With Python 3, Pandoc 3, python-docx and a TeX installation providing XeLaTeX and Latin Modern, run the following from the repository root.

```sh
make supplements
```

The command writes the standalone LaTeX, typeset PDF and editable Word edition beside each Markdown source. To rebuild one supplement, run `python research/build_supplement.py` followed by the path to its Markdown file. The committed TeX also compiles directly with XeLaTeX from its own directory. Any local figure files must be alongside it.

## Reproducing finite checks

See [computational-checks/README.md](computational-checks/README.md) for the scope of all 16 programs. From the repository root:

```sh
python -m pip install -r computational-checks/requirements.txt
python computational-checks/run_all_checks.py --jobs 2
```

The runner copies the inputs into `build/finite-checks/` and keeps its new reports there, preserving the committed historical results. For another run, choose a fresh `--output` directory. Individual legacy scripts may overwrite their default result paths; use the runner or an explicit `--output` where supported. Success means the specified assertions passed, not that every manuscript proof was certified.

### Presentation and formal checks

With Node.js and Python 3 installed, run:

```sh
npm ci --prefix reproducibility
python -m pip install -r reproducibility/requirements.txt
python reproducibility/check_markdown_math.py --render
python -m unittest discover -s reproducibility -p 'test_math_presentation.py'
python reproducibility/check_repository.py --checksums
```

The optional `--github` flag additionally compares TeX extraction with GitHub's live Markdown API; it needs network access. The local renderer is pinned to MathJax 4.1.3 and rejects malformed native MathML rows. For the separate Lean installation and dependency-cache instructions, see [formal/README.md](formal/README.md); `python formal/check_axioms.py` then builds and audits the maintained declarations.

The [verification workflow](.github/workflows/verify.yml) runs the local presentation, finite and Lean gates on pushes and pull requests. It has been prepared and its constituent commands tested locally; a hosted GitHub Actions run will occur after the update is pushed. To refresh the release checksums after intentional edits, review `git status` and run `python reproducibility/update_checksums.py` before committing. PDF and Word visual inspection remains a separate release step.

## Independent mathematical review

Specific verification questions, underlying hypotheses and unverified steps are documented in [VERIFICATION.md](VERIFICATION.md). Researchers may cite the public artifact as an unverified proposal and are invited to submit documented corrections or independent proof assessments. [CONTRIBUTING.md](CONTRIBUTING.md) describes the suggested reporting format; no curator commitment to ongoing technical correspondence is implied.

## Reuse permissions and release responsibility

The eleven mathematical works and repository
prose documentation are made available under **CC BY 4.0**, to the extent that
relevant rights are held. The verification programs, Lean sources and build tools
are distributed under the **MIT License**. The full CC BY legal code is in
[`LICENSE`](LICENSE); the MIT text is in
[`computational-checks/LICENSE`](computational-checks/LICENSE). See
[LICENSING.md](LICENSING.md) for precise scope, required attribution and
third-party caveats. Granting reuse permissions neither certifies the proposed
mathematics nor removes ordinary responsibility for an accurate release.

## November 2 update: where to read the new mathematics

- **Article IV**, Sections 6.1a and 6.3a: Frobenius normalization on each character twist, determinant `-q`, characteristic polynomial and exact extension recurrences. Section 7.1: diagonal two-torsion projector, rank-two elliptic model and punctual correction. Section 9: the exact autocorrelation trace identity replaces the earlier envelope-only argument.
- **Companion 06**: technical evidence dossier with the detailed geometric maps, exact tests, and the explicit proof obligations that remain.
- **Companion 07**: stand-alone, elementary derivation of the autocorrelation identity, its cubic model, spectral-energy formula and trace mean.

The labels 'Proposed Theorem' and 'Proposed Proposition' mark **candidate new deductions**, not independent proof certification. The full convolution-group and semicircle claims remain independently unverified. The extensive exact computations do not turn them into theorems reviewed by specialists. Original manuscripts 01, 02, 03 and 05 retain their 31 October 2026 mathematical text and print edition. Their convenience formats have received the documented rendering repairs.

To run the additional tests (from the root directory, with assertions enabled):

```sh
python computational-checks/verify_rank_two_model.py --output rank_two_results_new.json
python computational-checks/verify_frobenius_extensions.py --output extension_results_new.json
python computational-checks/verify_autocorrelation_spectral.py --output spectral_results_new.json
```

The archived JSON outputs are in `computational-checks/`, along with run logs. `reproducibility/NEW_ARTICLE_IV_REPORT.json` records the input and output scope. Refer to `GITHUB_UPDATE_INSTRUCTIONS.md` for replacement steps.
