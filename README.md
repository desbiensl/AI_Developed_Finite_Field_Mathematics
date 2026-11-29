# Explorations in finite-field mathematics

### Public AI-developed research manuscripts awaiting independent verification

**Publication classification:** public mathematical research artifacts, **not** independently validated scholarly preprints.  
**Human initiator and curator:** Louis Desbiens.  
**AI mathematical research contributor:** OpenAI's ChatGPT.  
**Affiliation:** none claimed; no institutional endorsement.  
**Original five-manuscript edition:** 31 October 2026. **Article IV revision and two companion artifacts:** 2 November 2026. **Research supplements:** 27–28 November 2026.\
**Reuse licenses:** CC BY 4.0 for manuscripts and documentation; MIT for the Python verification scripts.

> **Verification notice.** The documents contain candidate mathematical contributions and proposed proofs generated in a human-directed, substantially AI-developed investigation. No independent specialist audit, complete proof-assistant verification, or exhaustive novelty review has been performed. Finite computational checks cover selected identities and models only. The results could be correct, partly correct, incomplete, or incorrect. Public availability is an invitation to examine, correct and develop the material, **not** a certification of the mathematics.

The human curator organized and released the investigation but does not claim the expertise to independently certify the advanced proofs. The AI is identified as a mathematical contributor, not an accountable scholarly coauthor. See [PROVENANCE.md](PROVENANCE.md) for the development process, [VERIFICATION.md](VERIFICATION.md) for a claim-level coverage map, and [CITATION.md](CITATION.md) for attribution guidance. No private notes, chat transcripts or unpublished handoffs are needed as references for the manuscripts.

## Current research: twist-paired moments and rational two-torsion

The [28 November research note](research/2026-11-28-twist-torsion/TWIST_TORSION.md)
combines the exact fourth-moment identity with the rational two-torsion
extension. Read the [PDF](research/2026-11-28-twist-torsion/TWIST_TORSION.pdf)
for the complete proposed proofs and references.

For a nonsingular elliptic curve over $\mathbf F_q$, with characteristic greater
than three, write $d=\lvert E[2](\mathbf F_q)\rvert\in\lbrace1,2,4\rbrace$ and $s=q+1-d$.
Let $M_4(E)$ be the average of $|S_E(\psi)|^4$ over all elliptic-group characters
for the ordinate predicate $f(P)=\chi(y(P))$, with $f(O)=0$.

The unified exact identity for a nonsquare quadratic twist is

$$
M_4(E)+M_4(E^{(\delta)})
=2d\,s(2s+d)+2d\,\mathcal Z(E).
$$

The correction $\mathcal Z(E)$ is an explicitly defined correlation of auxiliary
elliptic traces under the two-torsion Möbius transformations. It vanishes as an
empty sum when $d=1$, recovering **$4q^2+2q$ for odd-order groups**. With rational
two-torsion it cannot generally be discarded.

| Result in the new note | Precise scope |
| --- | --- |
| Exact twist-pair fourth moment | All rational two-torsion orders $d=1,2,4$, including composite and noncyclic groups |
| Uniform fourth-moment limit | Restrict each spectrum to its allowed characters, scale by $\sqrt{d(q+1-d)}$, and mix the two curves equally: second moment is exactly $1$, fourth moment is $2+O(q^{-1/2})$ with an explicit bound |
| Exact spectral compression | The full $N$ by $N$ convolution matrix is unitarily equivalent to $dK\oplus0$, with $K$ of size $N/d$ and off-diagonal entries $\pm1$ |
| Exact zero-count refinement | Every allowed coefficient is nonzero if $N/d$ is even; at most one additional zero occurs if $N/d$ is odd |
| Reproducible checks | 11,048 models, including exhaustive checks over $\mathbf F_{25}$ and $\mathbf F_{49}$ and sampled checks over $\mathbf F_{125}$ |

The correction estimate uses the explicitly checked local monodromy of the
auxiliary family and Deligne's weight theorem. It proves a paired fourth-moment
limit, not a full semicircle law or an individual-curve moment limit. Full
spectra with $d>1$ retain a forced atom at zero. The results remain proposed
AI-developed deductions awaiting independent specialist review.

See the [verification results](research/2026-11-28-twist-torsion/twist_torsion_results.json)
and [claim-level register](VERIFICATION.md). Run the new checker from the root:

~~~sh
python computational-checks/verify_twist_torsion.py
~~~

## Five principal manuscripts and two companion research artifacts

| No. | Mathematical topic | Read | Sources | Word | Editable Markdown |
| --- | --- | --- | --- | --- | --- |
| 01 | Polynomial and rational osculation | [PDF](PDF/01_Osculation_and_Divisor_Reduction.pdf) | [LaTeX](LaTeX/01_Osculation_and_Divisor_Reduction.tex) | [Word](Word/01_Osculation_and_Divisor_Reduction.docx) | [Markdown](Markdown/01_Osculation_and_Divisor_Reduction.md) |
| 02 | Primitive norm-three CM dynamics | [PDF](PDF/02_Primitive_CM_Dynamics_and_Rigidity.pdf) | [LaTeX](LaTeX/02_Primitive_CM_Dynamics_and_Rigidity.tex) | [Word](Word/02_Primitive_CM_Dynamics_and_Rigidity.docx) | [Markdown](Markdown/02_Primitive_CM_Dynamics_and_Rigidity.md) |
| 03 | Division-polynomial covariance and Kummer sequences | [PDF](PDF/03_EDS_Kummer_and_Cyclic_Sequences.pdf) | [LaTeX](LaTeX/03_EDS_Kummer_and_Cyclic_Sequences.tex) | [Word](Word/03_EDS_Kummer_and_Cyclic_Sequences.docx) | [Markdown](Markdown/03_EDS_Kummer_and_Cyclic_Sequences.md) |
| 04 | Quaternionic Fourier transforms and semicircle laws | [PDF](PDF/04_Quaternionic_Elliptic_Fourier.pdf) | [LaTeX](LaTeX/04_Quaternionic_Elliptic_Fourier.tex) | [Word](Word/04_Quaternionic_Elliptic_Fourier.docx) | [Markdown](Markdown/04_Quaternionic_Elliptic_Fourier.md) |
| 05 | Symmetry constraints on scalar observables | [PDF](PDF/05_Symmetry_Constraints_on_Scalar_Observables.pdf) | [LaTeX](LaTeX/05_Symmetry_Constraints_on_Scalar_Observables.tex) | [Word](Word/05_Symmetry_Constraints_on_Scalar_Observables.docx) | [Markdown](Markdown/05_Symmetry_Constraints_on_Scalar_Observables.md) |
| 06 | **Technical companion** -- Frobenius normalization, rank-two geometry, and verification evidence | [PDF](PDF/06_Quaternionic_Fourier_Technical_Evidence.pdf) | [LaTeX](LaTeX/06_Quaternionic_Fourier_Technical_Evidence.tex) | [Word](Word/06_Quaternionic_Fourier_Technical_Evidence.docx) | [Markdown](Markdown/06_Quaternionic_Fourier_Technical_Evidence.md) |
| 07 | **Standalone companion** -- Exact elliptic Frobenius traces for ordinate-character autocorrelation | [PDF](PDF/07_Exact_Elliptic_Autocorrelation_Trace_Identity.pdf) | [LaTeX](LaTeX/07_Exact_Elliptic_Autocorrelation_Trace_Identity.tex) | [Word](Word/07_Exact_Elliptic_Autocorrelation_Trace_Identity.docx) | [Markdown](Markdown/07_Exact_Elliptic_Autocorrelation_Trace_Identity.md) |

The text and equation detail have been retained while the publication framing, attribution and claim labels have been revised. The print editions use black-and-white A4 LaTeX with Latin Modern Roman and Latin Modern Math. Word copies are supplementary editable formats; the LaTeX source is the canonical typesetting source for each public PDF.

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
semicircle claims. The seven historical manuscript editions above are unchanged.
To reproduce the new tests, run
`python computational-checks/verify_research_extensions.py` from the repository root.

* **Classical mathematical results** cited from published sources are distinguished from newly proposed deductions. Citation alone does not certify that a new application of an existing theorem is sound.
* **Proposed mathematical contributions** are statements and arguments available for expert evaluation; labels like *Proposed Theorem* do not imply peer review.
* **Computational checks** are reproducible finite or symbolic tests on specified inputs. They are not proofs of general statements or independent mathematical audits.
* **Cryptography:** this collection contains **no verified improvement** on elliptic-curve discrete-logarithm algorithms and no general hardness or security theorem.

The most demanding outstanding dependencies are the Kummer/geometric independence arguments in Manuscript III and the full convolution-group, higher-moment and semicircle arguments in Manuscript IV. The new exact autocorrelation identity has an elementary proposed proof and extensive finite checks, but no independent specialist certification. See [VERIFICATION.md](VERIFICATION.md).

## Reproducing the PDFs

### Seven historical manuscripts

Install a TeX distribution with LuaLaTeX, latexmk, Latin Modern, unicode-math and the standard packages referenced by the sources. Run:

```sh
make all
```

Generated PDFs appear in `build/` and may be compared with the `PDF/` snapshots. The
`build/` directory contains temporary compilation outputs and is ignored by Git.
**Publish the `LaTeX/` sources with the PDFs:** they are the canonical editable
versions for reproducibility, correction and pull requests. The supplied
`Word/` and `Markdown/` companions are optional for GitHub but included in
this small release archive. The `PDF/` files are versioned reading copies. To change one manuscript, edit the corresponding `LaTeX/*.tex` file and rebuild. Markdown and Word are convenience editions and are not automatically synchronized by the Makefile.

### November research supplements

The research supplements have their own build commands, separate from the root
Makefile. They require Pandoc, python-docx, and LibreOffice:

~~~sh
python research/2026-11-review/build_report.py
python research/2026-11-28-twist-torsion/build_report.py
~~~

Each command emits an editable DOCX, standalone LaTeX source, and a PDF beside
its Markdown source. For these supplements the Markdown is the maintained
source, and the supplied PDF is rendered from the generated DOCX. Rebuilding
the emitted LaTeX with a complete TeX installation is also possible.

## Reproducing finite checks

See [computational-checks/README.md](computational-checks/README.md). Use Python with NumPy and SymPy dependencies in `computational-checks/requirements.txt`; assertions must remain enabled. The suite contains seven original scripts, three scripts linked to revised Article IV and companions 06--07, and the two November research checkers. For example:

```sh
cd computational-checks
python -m pip install -r requirements.txt
python verify_prime_certificate.py
python verify_cm_eds.py
python verify_osculation.py --output validation_results.json
python verify_mumford.py
python check_finite_algebra.py
python verify_small_fourier.py
python verify_revision_identities.py
```

Running the tests overwrites some archived JSON results; work on a copy if preservation matters. Success means specified assertions passed, not that the manuscript proofs were certified. Recorded output and provenance appear in `reproducibility/`.

## Independent mathematical review

Specific verification questions, underlying hypotheses and unverified steps are documented in [VERIFICATION.md](VERIFICATION.md). Researchers may cite the public artifact as an unverified proposal and are invited to submit documented corrections or independent proof assessments. [CONTRIBUTING.md](CONTRIBUTING.md) describes the suggested reporting format; no curator commitment to ongoing technical correspondence is implied.

## Reuse permissions and release responsibility

The seven mathematical artifacts (`LaTeX/`, `PDF/`, `Markdown/`, `Word/`) and repository
prose documentation are made available under **CC BY 4.0**, to the extent that
relevant rights are held. The Python verification programs and root Makefile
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

The labels 'Proposed Theorem' and 'Proposed Proposition' mark **candidate new deductions**, not independent proof certification. The full convolution-group and semicircle claims remain independently unverified. The extensive exact computations do not turn them into theorems reviewed by specialists. Original manuscripts 01, 02, 03 and 05 retain their 31 October 2026 edition unchanged.

To run the additional tests (from the root directory, with assertions enabled):

```sh
python computational-checks/verify_rank_two_model.py --output rank_two_results_new.json
python computational-checks/verify_frobenius_extensions.py --output extension_results_new.json
python computational-checks/verify_autocorrelation_spectral.py --output spectral_results_new.json
```

The archived JSON outputs are in `computational-checks/`, along with run logs. `reproducibility/NEW_ARTICLE_IV_REPORT.json` records the input and output scope. Refer to `GITHUB_UPDATE_INSTRUCTIONS.md` for replacement steps.
