# Verification register: historical manuscripts and research supplements

## 2 December 2026 review and reproducible gates

The [review report](reproducibility/AUDIT_2026-12-02.md) separates source coherence, presentation, finite computation and formal proof coverage. All 16 Python checkers passed at their full default scopes; all 16 also rejected optimization with assertions disabled. The [new run archive](reproducibility/audit-2026-12-02/finite/REPORT.json) records the source hashes and every difference from historical JSON. Those differences are limited to Python version and execution time, with no change in the prior mathematical outputs.

The [Lean run](reproducibility/audit-2026-12-02/formal/REPORT.json) built all 24 maintained declarations with Lean 4.19.0 and the pinned Mathlib revision. Its axiom audit permits only propositional extensionality, classical choice and quotient soundness; no declaration depends on `sorryAx` or an external native-decide axiom. The new `auxiliary_energy_with_zeros` lemma proves the complete parameter energy with the root-count correction. Singular quartic parameters are included in that sum; the smooth-family boundary subtraction remains a separate argument.

Supplement 10 now supplies a written all-degree proof of congruences that were previously only recorded in the finite checks. Its additional checker uses arbitrary-precision integers through degree 40, including generic sign matrices and all rational two-torsion orders. None of these changes upgrades the advanced geometric claims to independently reviewed results.

## Index of numbered results in supplements 08–11

Each row links to the statement and its argument. The evidence tables below give the computational coverage and the scope of formal verification.

| Supplement | Statement | Mathematical result |
| --- | --- | --- |
| 08 | [Proposition 1](research/2026-11-review/RESEARCH_REVISION.md#result-1) | Hessian conjugacy for the norm-three quotient |
| 08 | [Proposition 2](research/2026-11-review/RESEARCH_REVISION.md#result-2) | First and second trace sums of the complete parameter family |
| 08 | [Theorem 3](research/2026-11-review/RESEARCH_REVISION.md#result-3) | Exact twist-paired fourth moment for odd rational order |
| 08 | [Proposition 4](research/2026-11-review/RESEARCH_REVISION.md#result-4) | Additive Fourier transform of the auxiliary trace family |
| 08 | [Corollary 5](research/2026-11-review/RESEARCH_REVISION.md#result-5) | Fourier ratio and energy captured by a frequency set |
| 08 | [Theorem 6](research/2026-11-review/RESEARCH_REVISION.md#result-6) | Autocorrelation in the presence of rational two-torsion |
| 08 | [Proposition 7](research/2026-11-review/RESEARCH_REVISION.md#result-7) | Generic nonisogeny and the obstruction to a rank-one twist |
| 09 | [Lemma 1](research/2026-11-28-twist-torsion/TWIST_TORSION.md#result-1) | Torsion translations of the auxiliary trace family |
| 09 | [Lemma 2](research/2026-11-28-twist-torsion/TWIST_TORSION.md#result-2) | Exact diagonal norm of the trace array |
| 09 | [Theorem 3](research/2026-11-28-twist-torsion/TWIST_TORSION.md#result-3) | Twist-paired fourth moment with the torsion correction |
| 09 | [Theorem 4](research/2026-11-28-twist-torsion/TWIST_TORSION.md#result-4) | Uniform bound for the auxiliary trace correlations |
| 09 | [Theorem 5](research/2026-11-28-twist-torsion/TWIST_TORSION.md#result-5) | Compression to the allowed character spectrum |
| 09 | [Theorem 6](research/2026-11-28-twist-torsion/TWIST_TORSION.md#result-6) | Parity and the possible additional Fourier zero |
| 09 | [Corollary 7](research/2026-11-28-twist-torsion/TWIST_TORSION.md#result-7) | Fourth moment of the normalized twist mixture |
| 10 | [Theorem 1](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.md#result-1) | Exact difference of the two fourth moments |
| 10 | [Theorem 2](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.md#result-2) | Uniform estimates for the weighted trace corrections |
| 10 | [Corollary 3](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.md#result-3) | Individual fourth moment at exact unit variance |
| 10 | [Proposition 4](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.md#result-4) | Finite decomposition of the sixth moment |
| 10 | [Theorem 5](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.md#result-5) | Pointwise spectral support and all fixed moments |
| 10 | [Corollary 6](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.md#result-6) | Individual and full-spectrum limiting measures |
| 10 | [Proposition 7](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.md#result-7) | All-degree exact moment congruences and the compressed characteristic polynomial modulo two |
| 11 | [Theorem 1](research/2026-12-01-ordinate-laws/ORDINATE_LAWS.md#result-1) | Interval discrepancy of the individual allowed quadratic spectrum |
| 11 | [Theorem 2](research/2026-12-01-ordinate-laws/ORDINATE_LAWS.md#result-2) | Product monodromy and mixed moments along isogeny iterates |
| 11 | [Theorem 3](research/2026-12-01-ordinate-laws/ORDINATE_LAWS.md#result-3) | Arithmetic phase of the cubic determinant |
| 11 | [Theorem 4](research/2026-12-01-ordinate-laws/ORDINATE_LAWS.md#result-4) | Fixed mixed moments of the rotated cubic trace |
| 11 | [Proposition 5](research/2026-12-01-ordinate-laws/ORDINATE_LAWS.md#result-5) | Completed quadratic trace identity and triangle decomposition |
| 11 | [Theorem 6](research/2026-12-01-ordinate-laws/ORDINATE_LAWS.md#result-6) | Rank-three convolution group and even-moment estimates |

## December 1, 2026 ordinate-character laws

The [supplement](research/2026-12-01-ordinate-laws/ORDINATE_LAWS.md) records the hypotheses, arithmetic normalization and proof dependencies for each result.

| Claim | Evidence and scope |
| --- | --- |
| Individual quadratic discrepancy | Explicit deduction from the prior support and Chebyshev estimates and the published interval approximation. |
| Joint auxiliary trace laws | Product-monodromy proof on the elliptic base, local conductors and a finite mixed-moment inequality. The checker evaluates 54 CM models. |
| Cubic determinant and trace law | Two arguments for determinant constancy and an explicit arithmetic phase. Exact group-ring Newton checks cover all 42 short nonsingular models over the field of seven elements and all 336 characters counted across those models. The limiting law additionally uses convolution and weights. |
| Quadratic sixth moment | The exact triangle identity was checked on 383 models. A separate written $`SO_3`$ argument gives the invariant line, its arithmetic sign and the all-even moment errors. |
| Lean 4 | Universal finite-field and matrix results, and three kernel-reduced examples. See the [declarations and boundaries](formal/README.md) and the [axiom audit](formal/Audit.lean). |

## November 29, 2026 individual and higher moments

The [new note](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.md)
([PDF](research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.pdf))
supplies proposed proofs of the individual fourth-moment difference and all
fixed moments of the allowed spectrum. The hypotheses are nonsingularity and
characteristic greater than three; both signs of $`\chi(-1)`$ and all rational
two-torsion orders $`d=1,2,4`$ are included. Independent specialist review remains
pending. Separate AI derivations and adversarial AI reviews are additional
error checking, not human certification or formal verification.

The higher-moment measure is uniform on the characters satisfying
$`\psi(S)=\kappa(S)`$ for every rational two-torsion point, including any extra
zero coefficient inside this set. Its real variable is
$`X=\gamma S_E/\sqrt{dq}`$, where $`\gamma=1`$ or $`-i`$ according to the sign of
$`\chi(-1)`$. Replacing $`q`$ by $`N-d`$ gives exact unit variance when $`N\gt d`$.

| Claim | Written proof and inputs | Computational evidence | Boundary of verification |
| --- | --- | --- | --- |
| Exact fourth-moment twist difference | Weighted Gram identity, torsion Möbius action, Parseval | 1,670 models; 73,546 weighted parameter checks and 7,826 weighted Gram identities | Finite identities are checked; the general derivation remains proposed |
| Uniform weighted-correlation bounds and individual fourth-moment limit | Explicit local monodromy, trace formula, tame Euler characteristic, Deligne weights | Exact finite values satisfy the stated squared bounds; 12 numerical spectral normalization comparisons | The cohomological proof is independent of the later convolution-group argument and is not verified by these computations |
| Geometric group and arithmetic square sector | CDRS property-P category, torsion self-twists, quaternionic lifts, orthogonal Frobenius factorization, explicit sector scalars | Finite quaternionic calculations and higher-moment consistency checks | No program verifies the Tannakian group or the arithmetic sheaf decomposition |
| Support $`\lvert S_E(\psi)\rvert\le2\sqrt{dq}`$ | Pure weight-zero square sector, Lang twists, exact Fourier trace identity | The finite moment data provide consistency evidence | The uniform support theorem depends on the stated sheaf and purity argument |
| All fixed Catalan even moments and vanishing limiting odd moments | Punctual invariant tensors, arithmetic normalization, rank formula, stalk weights | 2,602 models in 1,301 twist pairs; exact raw moments in degrees 1–8, 10 and 12 | Tested degrees and fields do not establish the assertion for every fixed degree or its uniform asymptotic bound |
| Individual allowed-spectrum semicircle law | All fixed moments plus common compact support | No limiting theorem is mechanically verified | No curve or twist averaging is needed in the proposed theorem; full spectra with $`d\gt 1`$ keep their forced zero atom |
| All-degree moment congruences and characteristic polynomial modulo two | Signed-translation invariance, integral Gram powers, a skew-symmetric row-sum identity and the rank-one determinant formula | 2,326 sign matrices, 352 elliptic models, 2,678 characteristic polynomials and 7,040 full/compressed moment comparisons, with even degrees 2–40 | The written proof covers every positive degree; the finite checker does not formally verify that proof or any limiting law |

The fourth-moment checker, `computational-checks/verify_individual_fourth.py`,
covers all 942 nonsingular short models at primes 5 through 19, all 600 models
over F25, and 64 sampled models each over F49 and F125. Every selected model is
checked with its twist. Three zero-function cases are included. All recorded
assertions passed; isomorphic models and repeated twist partners are included.

The higher-moment checker, `computational-checks/verify_higher_moments.py`,
records **7,806 guarded integer convolutions** and **656 exact dense-matrix
cross-checks**, all passed. It verifies invariant-factor group coordinates,
raw moments, centered Gram identities, divisibility, and finite normalization.
The sample covers the documented prime list through 1009 and extensions F25,
F49, F125, and selected models over F625. It is not an enumeration of every
model or every prime up to that bound. Normalized decimal summaries and some
normalization comparisons use floating point.

**Both new checkers reuse `verify_twist_torsion.py` for finite-field arithmetic
and the elliptic group law.** Their calculations are distinct checks using a
common core, not independent arithmetic implementations. See the
[fourth-moment results](research/2026-11-29-individual-higher-moments/individual_fourth_results.json),
[higher-moment results](research/2026-11-29-individual-higher-moments/higher_moments_results.json),
and [run commands](computational-checks/README.md).

## November 28, 2026 twist and torsion follow-up

The [focused note](research/2026-11-28-twist-torsion/TWIST_TORSION.md) combines
the two November 27 finite identities and proves an additional fourth-moment
estimate. All new deductions retain proposed status pending independent
specialist review.

| Claim | Written proof and inputs | Computational evidence | Scope |
| --- | --- | --- | --- |
| Unified twist-pair fourth moment | Torsion Möbius action, character orthogonality, Parseval, exact Gram identity | 11,048 model-by-model twist comparisons | The odd-order polynomial acquires a necessary correlation correction for $`d=2,4`$ |
| Bound $`\lvert Z_e\rvert\le8q^{3/2}`$ | Explicit $`I_2`$ fibers, scalar quadratic inertia at infinity, trace formula, tame Euler characteristic, Deligne weights | Local algebra and finite values are consistent; computations do not prove the cohomology | Uniform in nonsingular curves over finite fields of characteristic greater than three |
| Paired allowed-spectrum fourth moment $`2+O(q^{-1/2})`$ | Exact identity plus the correction bound, with explicitly defined measure and variance scale | Exact finite moments and normalization | Scope of the 28 November argument: a paired fourth-moment limit. The 29 November note supplies additional individual and higher-moment arguments |
| Reduced matrix and exact Fourier zero count | Torsion translation identity and integer rank modulo two | Full block factorization on 11,048 models; 1,051 numerical spectrum comparisons | At most one additional zero beyond the forced support restriction |
| Correlation and fourth-moment divisibility | Gram matrix and torsion cosets | 408,476 non-torsion correlations; 3,480 order-four zero checks | Exact finite statements, including groups equal to their two-torsion subgroup |

The new checker, **computational-checks/verify_twist_torsion.py**, has a separate
table-based finite-field and elliptic-group implementation. Coverage comprises
all 7,968 models at primes 5 through 43, all 600 models over F25, all 2,352
models over F49, and 128 deterministic sampled models over F125, closed under
the chosen twist. Models include isomorphic repetitions. Numerical eigenvalue
comparisons are distinguished from exact integer identities.

The cohomological estimate has a written argument checked through separate AI
derivations. These are not independent human reviews or proof-assistant
certificates. See the note's references for the classical results used.

## November 27, 2026 research supplement

The additive supplement in `research/2026-11-review/RESEARCH_REVISION.md` contains
new proposed derivations and a current literature comparison. It leaves the
seven historical manuscript sources and their independent-review status unchanged.

| Supplement claim | Proof or input | New computational coverage | Limitation |
| --- | --- | --- | --- |
| Hessian conjugacy and universal cubic atom | Explicit rational identities; Mula--Pintore--Taufer 2026 comparison | Symbolic identities and one isolated five-cycle over F43 | No new enumeration of the enormous secp256k1 cycle; its size uses the existing order certificate |
| Full-parameter trace moments and exact twist-paired fourth moment | Elementary character orthogonality and Article VII | 2,744 odd-order models; 93,640 parameter traces; 2,744 model-by-model twist comparisons | Pair averaging does not prove each curve's asymptotic moments |
| Autocorrelation with rational two-torsion | Chord identity, classical descent characters, Hasse | 7,968 models; 265,248 non-two-torsion shifts and 7,704 two-torsion shifts | Prime fields through 43 only; derivation covers the stated finite-field hypotheses |
| Additive Fourier ratio and sparse-energy bound | Exact Gauss-sum identity and Katz's mixed-character estimate | Numerical FFT check on all 2,744 odd-order models | Different Fourier domain from the original elliptic-group spectrum; no ECDLP hardness conclusion |
| Generic nonisogeny of H_T and H_Psi(T) | Different j-pole divisors and good versus multiplicative reduction | Symbolic nonvanishing of the j numerator at two-torsion | Full joint Sato--Tate theorem and uniform conductor bounds are not established here |

`computational-checks/verify_research_extensions.py` records exact arithmetic
separately from numerical eigenvalue/FFT cross-checks. All 2,744 numerical
fourth-moment cross-checks passed with maximum relative discrepancy below
4e-15. Models include isomorphic repetitions and are not statistically
independent samples. The supplement is AI-developed and not independently
certified by a human specialist or a proof assistant.

**Interpretation:** this is a status register, not a proof of correctness. No claimed new theorem has been independently certified by a qualified specialist. The December Lean project checks the specific elementary results listed above. The advanced geometric proofs await independent specialist review. Conventional published background results are cited in the manuscripts but their application to new deductions has not been independently reviewed.

| ID | Central candidate contribution | Available evidence in this repository | Independent status | Priority for mathematical review |
| --- | --- | --- | --- | --- |
| 01 | Residual-divisor/group-sum identities, explicit osculation, genus-one reduction, rational-contact norm | `verify_osculation.py`, `verify_mumford.py` on finite inputs | **Unreviewed candidate deductions**; classical divisor inputs cited | Multiplicities, non-split divisors, global Riemann--Roch hypotheses |
| 02 | secp256k1 primitive norm-three scalar, quotient dynamics, degree and rigidity deductions | Recursive prime certificate and `verify_cm_eds.py` on selected inputs | **Exact finite certificates available; general deductions unreviewed** | Rational-map degree model; classical rigidity hypotheses and scope |
| 03 | Kummer covariance, branch-layer independence, 78-position recurrence and 39-word bounds, quotient/isogeny geometry | Character and integer threshold calculations; `verify_revision_identities.py` | **Unreviewed candidate geometric proofs** | Kummer character-sum inputs; conductor and geometric independence; descent |
| 04 | Uniform elliptic Fourier envelope, full quaternionic convolution group, moment estimate, semicircle limit, autocorrelation | Historical quaternion/Fourier checks plus the 29 November extended proof and exact moment data | **Proposed geometric and asymptotic proofs; independent specialist review pending** | Convolution duality, arithmetic sector scalars, purity and moment bounds |
| 05 | Negation-invariant parity obstruction, normalized division-polynomial identity, symmetry-aware surrogate covariance and limit | Finite normalization, covariance and Fourier tests | **Elementary arguments supplied; no independent expert verification** | Normalization conventions; probabilistic assumptions and interpretation |
| 06 | Frobenius normalization and the rank-two geometric model | Exact extension recurrences, quaternion matrices and quotient calculations | Proposed cohomological argument | Arithmetic descent and the singular fibres |
| 07 | Exact autocorrelation trace identity for odd rational order | Finite point counts, quartic and cubic models, and group-ring tests | Proposed elementary argument | Exceptional midpoint and the points at infinity |
| 08 | Hessian conjugacy, twist-paired moments and torsion autocorrelation | Written deductions and exact checks on 7,968 models | Proposed results | Trace-family normalization and nonisogeny |
| 09 | Torsion correction, signed spectral compression and the paired fourth-moment limit | Exact checks on 11,048 models | Proposed results | Local monodromy and the possible extra zero |
| 10 | Individual fourth moments and a semicircle law for the allowed spectrum | Exact checks on 1,670 fourth-moment and 2,602 higher-moment models | Proposed geometric and asymptotic arguments | Weight estimates and arithmetic square sectors |
| 11 | Effective quadratic discrepancy, joint traces, cubic determinant and even moments | Finite model checks and scoped elementary Lean proofs | Geometric and limiting claims await independent review | Cubic determinant phase and arithmetic orientation in rank three |

## How evidence is classified

| Evidence level | Meaning | Present in this release? |
| --- | --- | --- |
| Public classical source | A theorem or definition in cited external mathematics literature | Yes; manuscript bibliographies |
| Human-independent specialist proof review | A qualified mathematician independently checks a new argument and its hypotheses | **No** |
| Machine-checked proof | Lean kernel verification of a stated result and its dependencies | **Scoped** to the [elementary declarations and finite examples](formal/README.md) in supplement 11. Independent specialist review of the geometric arguments is pending. |
| Exact finite computation | Reproducible checks of specific integers and finite-field instances | Yes, within documented bounds |
| Symbolic algebra check | Symbolic identity on programmed expressions | Yes, within documented hypotheses |
| Floating-point Fourier evaluation | Numerically tests sampled transform values with tolerances | Yes, within sampled models only |
| Priority / novelty audit | Comprehensive search to establish originality | **No** |

## Detailed program-to-claim coverage

The comprehensive table below updates the earlier validation coverage, using each paper's section or claim number (the word *Proposed* was added to new theorem/corollary labels). A passing check does not validate the assumptions of a geometric proof.

This coverage map references the **numbered statements and headings in the manuscripts**, not PDF page numbers (which may change on re-typesetting). A check being listed next to a result does **not** mean that the result, in its full generality, has been proved by code.

- **Exact, parameter-specific arithmetic:** an executable assertion on named integers or a fixed finite-field instance; results are exact for those inputs. It is still necessary to audit the implementation and assumptions.
- **Symbolic consistency:** a finite algebraic identity checked by SymPy on an explicitly given representation. It does not establish the existence or geometric properties of the underlying abstract objects.
- **Finite sample or enumeration:** evaluations on the explicitly programmed point sets. Even if the enumeration is exhaustive on those small curves, it is not a universal proof.
- **Numerical Fourier check:** floating-point comparisons with the explicit program tolerance; not exact algebraic certification of complex-valued transforms.
- **Uncovered:** no specific program establishes this statement. A proof may be written in the manuscript or cited from public literature, but the repository's scripts do not formally verify or independently certify that proof.

The historical and current finite-check programs use **Python assertion-based validation**. The separate Lean project has the scoped formal coverage documented above. The Python programs share some implementation components; their successful execution does not make their error models independent. No script recovers an unknown discrete logarithm or establishes an ECDLP complexity improvement.

## Cross-reference: programs and where they apply

| Original program | Direct computational scope | Articles |
| --- | --- | --- |
| `verify_prime_certificate.py` | Recursive Lucas primality certification for **46 certificate records** from `prime_certificate.json` | II, III |
| `verify_cm_eds.py` | Exact secp256k1 CM and EDS-related calculations; primitive order, rational quotient on **35 known scalar inputs**, cubic identities, and integer threshold inequalities | II, III, V (selected sixfold identities) |
| `verify_osculation.py` | Local-coefficient and residual tests on **4,416 small-field points** and **67 known secp256k1 multiples** | I |
| `verify_mumford.py` | Genus-one reduction on **2,852 small-field cases** and **391 secp256k1 cases** | I |
| `check_finite_algebra.py` | Two-torsion translation identity; 2x2 quaternion matrices, coset traces, extension-phase traces and finite symmetric-power rank formulas | IV |
| `verify_small_fourier.py` | Fourier and autocorrelation evaluations over **152 selected prime-order curve models**, **3,262 coefficients**, **3,110 nonzero-shift autocorrelations** | IV, V (finite examples only) |
| `verify_revision_identities.py` | **27 exact normalization cases**, **nine Ward-recurrence cases**, three symbolic quotient identities, and covariance on five cyclic group orders | III, V |

The original machine-readable results in `computational-checks/` are **archived outputs**, not extrapolations. The 2 December review added an explicit assertion-enabled guard to six legacy programs without changing their arithmetic. The runner keeps fresh results and logs separately and checks the optimization guard in all 16 programs. For precise model choices, field restrictions, and index ranges, consult the scripts and the [current run archive](reproducibility/audit-2026-12-02/finite/REPORT.json).

## Article I — Polynomial and rational osculation on elliptic curves

| Manuscript claim | Executed check | Boundary of verification |
| --- | --- | --- |
| Lemma 2.1, formal coefficient recurrence | `verify_osculation.py` computes local coefficients by the stated recursion on its enumerated points | Not a universal formal-power-series proof over every eligible field |
| Proposed Theorem 3.1, contact polynomial, degree and coordinate-trace identities | `verify_osculation.py` checks contact orders, residual coefficients, and Vieta traces for nonzero leading coefficients on enumerated points | Divisor-theoretic proof and arbitrary non-split residual divisors are not verified; **group sums are checked directly only when residual polynomials split** over the tested base field |
| Proposed Theorem 3.1, elliptic group sum of residual divisor | `verify_osculation.py` checks 7,442 split-divisor sums in the small-field cases | Does not test general non-split divisors, multiplicity statements in arbitrary extensions, or a general Picard-group argument |
| Lemma 4.1, low-order torsion exceptions, and tripling/quadrupling formulas | `verify_osculation.py` checks the exceptional cases and group-law formulas at enumerated points | Exact finite-input consistency, not a proof for all elliptic curves |
| Section 4.3, finite-field counterexample to coordinate-trace substitution | The program records explicit small-field examples and directly checks the relevant identities | Independently inspect the cited printed counterexample against the program's examples; program output is not a manuscript parsing check |
| Proposition 5.1, genus-one Mumford reduction | `verify_mumford.py` checks 3,243 reductions and compares results with the elliptic group law | Does not formally verify the general semireduced divisor algorithm or all exceptional extensions |
| Proposed Theorem 6.1 and Proposed Corollary 6.2, Riemann--Roch rational contact | `verify_osculation.py` includes rational-contact systems and torsion/denominator cases on the selected inputs | General Riemann--Roch existence, uniqueness, norm pushforward, and all exceptional hypotheses remain mathematical arguments, not software-certified theorems |
| Section 7, impossibility of extracting an unknown scalar from these identities | No runtime or complexity theorem is checked by these scripts | The software deliberately evaluates multiples with known scalars |

## Article II — Primitive norm-three CM dynamics on secp256k1

| Manuscript claim | Executed check | Boundary of verification |
| --- | --- | --- |
| Proposition 2.1, norm-three endomorphism and CM scalar action | `verify_cm_eds.py` verifies CM identities and 35 pointwise actions | Does not independently formalize the general endomorphism-ring arguments |
| Proposition 2.2, primitive order of the chosen secp256k1 scalar | `verify_prime_certificate.py` validates 46 recursive prime records; `verify_cm_eds.py` checks the factorization of `n-1`, power tests for `h`, and modular field parameters | These are exact computational certificates for the **specific constants**; not a proof of any general primitive-order phenomenon |
| Proposition 3.1, sixfold quotient orbit invariant | `verify_cm_eds.py` checks cube-of-abscissa invariance across its known-scalar tests | Completeness and freeness for every rational subgroup point rely on the manuscript's group argument |
| Theorem 3.2, quotient formula and the relation to tripling | `verify_cm_eds.py` checks the quotient formula and functional-square identity at 35 selected points | The generic identity as a rational function and the whole quotient-cycle statement are not independently machine-proved here; the cycle also uses the exact order certificate |
| Corollary 4.1, orbit-index reformulation | Primitive-order arithmetic supports the group-theoretic setup | No method to solve the orbit-index problem faster is demonstrated |
| Proposed Theorem 6.1, finite-set degree obstruction | No dedicated formal-degree proof program | The theorem's polynomial root-count reasoning must be audited from the manuscript |
| Theorem 7.1 and Corollary 7.2, rigidity and hidden-scalar action | No algebraic-geometric verification program | Classical structural theorems are cited in the paper; no runtime lower bound follows |
| Proposition 10.1 and Proposition 10.2, commuting CM maps / conditional correspondences | Pointwise CM checks are consistent with a special commuting map | General families and the geometric correspondence result are not program-verified |
| Section 9, embedding-degree and field-of-definition arithmetic | `verify_cm_eds.py` checks exact modular exponent and order conditions | Does not prove a general pairing impossibility or ECDLP hardness |

## Article III — Division-polynomial covariance and Kummer sequences on secp256k1

| Manuscript claim | Executed check | Boundary of verification |
| --- | --- | --- |
| Propositions 2.1 and 3.1, covariance target and divisor restrictions | `verify_cm_eds.py` checks selected `psi_3` character-covariance identities on 35 known points | Does not verify the general divisor equalities or arbitrary candidate functions |
| Proposition 4.1, single division-polynomial obstruction | No general single-factor obstruction checker | The statement relies on the paper's character/divisor reasoning |
| Lemma 4.2, Kummer character-sum input; Theorem 5.1, support obstruction | No numerical checker proves the Weil/Kummer conductor estimate or its hypotheses | Both are mathematical arguments, not inferred from the threshold calculations |
| Proposition 6.1, cubic splitting calculation | `verify_cm_eds.py` checks cubic discriminant, root formula and finite-field irreducibility conditions | Does not prove every geometric or normalization statement |
| Proposition 6.2, positive-index geometric independence | No program certifies the general independent Kummer classes | Do not infer independence solely from successful small-field character evaluations |
| Proposed Theorem 8.1, recurrence exclusion through 78 positions | `verify_cm_eds.py` verifies the **exact integer inequality** at lengths 77, 78 and 79 | Does not verify branch supports, conductor formulas, Kummer independence, or the character-sum proof that supplies the inequality's hypotheses |
| Section 9, every ternary word of length at most 39 | `verify_cm_eds.py` verifies the **sufficient inequality** at 38, 39 and 40 | Does not enumerate all 3^39 words or independently prove the word-count formula |
| Section 10, Kummer towers | No general tower-independence checker | Needs mathematical specialist review |
| Proposition 11.1, four quotient genera / Jacobian decomposition | Some algebraic quotient expressions are symbolically consistent in `verify_revision_identities.py` | Genera, full quotient constructions, and the decomposition are not established by the symbolic identities |
| Proposition 11.2, reciprocal quotient model | `verify_revision_identities.py` validates the displayed rational-function quotient equations; `verify_cm_eds.py` checks selected cubic relations | Field-of-definition and geometric isomorphism statements still require proof review |
| Proposition 11.3, degree-three isogeny | No checker constructs and certifies the stated isogeny or Jacobian splitting | **Not independently checked** by this supplement |
| Appendix A, arithmetic certificate | `verify_prime_certificate.py` and `verify_cm_eds.py` provide exact parameter-specific arithmetic verification | This certificate does not cover the higher-genus geometry |

## Article IV — Quaternionic symmetry and semicircle laws for elliptic Fourier transforms

The table below records the coverage of the historical Article IV edition.
The 29 November supplement adds an explicit proposed proof covering both
signs of $`\chi(-1)`$ and $`d=1,2,4`$; its separate coverage is recorded above.
The historical checks alone do not establish those extensions.

| Manuscript claim | Executed check | Boundary of verification |
| --- | --- | --- |
| Lemmas 2.1--2.2, two-torsion lifts and quaternionic/Frobenius algebra | `check_finite_algebra.py` checks translation identity, the standard 2x2 quaternion representation, and finite arithmetic-phase trace formulas | Matrix identities do not prove compatibility of sheaf actions, lifts on all covers, or arithmetic descent |
| Proposed Theorem A, uniform Fourier bound | `verify_small_fourier.py` tests the bound on 152 selected prime-order curves (3,262 Fourier coefficients) | Not a proof of the bound for all fields/curves satisfying (1.1); some test models do **not** establish the special CM assumptions of the general theorem |
| Proposed Theorem B, connected convolution group `SL_2` | `check_finite_algebra.py` checks relevant finite representation and rank identities | **No program verifies** the geometric convolution group, translation stabilizer, Tannakian category, or monodromy identification |
| Section 6, arithmetic sign and full group | Finite quaternion/coset calculations test the intended sign patterns | Does not verify Frobenius-stable projectors or arithmetic-component classification |
| Proposed Theorem C, Catalan moments and uniform error | `verify_small_fourier.py` compares even moments 2--12 with the claimed finite-field envelope (floating-point); `check_finite_algebra.py` checks related symmetric-power rank identities | No proof of uniform bounds for arbitrary moments or of the underlying purity/convolution inputs; finite second moments alone cannot establish a semicircle law |
| Proposed Corollary 8.1, semicircle law | No asymptotic theorem is mechanically verified | Sampled finite moments do not prove convergence in distribution |
| Proposed Theorem D, autocorrelation envelope | `verify_small_fourier.py` tests 3,110 nonzero shifts by **exact integer correlation** on selected small curves | Does not verify the full genus-five cover argument or the universal theorem |
| Section 10, extension-field phases | `check_finite_algebra.py` checks finite-factor traces for extension degrees 1--6 | Does not prove the complete extension-field distribution or geometric arguments |
| Sections 11--12, scalar-information consequences | Some simple consequences can be checked arithmetically given an envelope | No cryptanalytic speedup, security proof, or deterministic distribution law follows from these tests |

### November 2 addendum to Article IV and companion manuscripts 06--07

| Candidate mathematical step | Evidence and exact coverage | Independent-review limitation |
| --- | --- | --- |
| **Exact autocorrelation identity** `C_E(T) = -chi_q(-1) a(H_T)` for nonzero `T` and odd `#E(F_q)` | Standalone manuscript 07 provides a proposed elementary derivation. `verify_rank_two_model.py` tested **2,744** finite prime-field models and **93,640** nonzero shifts, all passed. `verify_autocorrelation_spectral.py` adds **512** models and **9,280** shifts with exact group-ring identities. | The general derivation still requires independent specialist checking, particularly the exceptional midpoint and projective point-count convention. |
| Cubic presentation and `j`-invariant of `H_T` | Symbolic discriminants, birational substitution, prime-field curve-point counts | Mathematical isomorphism and boundary cases remain unreviewed by a human specialist. |
| Frobenius pairing and determinant `det(B_psi)=-q` | Proposed proof uses inversion on the full Lang cover; exact matrix identities and extension sum predictions | Equivariance, cup-product multiplier, and conventions are not independently certified. |
| Frobenius-compatible diagonal sheaf projector and rank-two local system | Proposed geometric quotient maps; actual finite matrix projectors; elliptic family trace tests | Descent, sheaf-level idempotent, purity and singular-fiber analysis require expert review. |
| Fourier extension recurrences for norm-pulled-back characters | **18** extension-field cases and **282** exact group-ring coefficient equalities (largest `F_(7^6)`); rerun JSON byte-identical | Tests are finite; no universal cohomological proof checker. |
| **Higher Catalan moments, full convolution group, semicircle limit** | Existing finite Fourier and quaternionic checks from 31 October plus newly explicit square model | **Still not independently verified.** The new model does not automatically establish these claims or improve ECDLP key recovery. |

The two earlier audit programs and the new spectral program were rerun or executed on 2 November 2026. Test artifacts and the programs' MIT license are in `computational-checks/`. The revised Article IV and two companion manuscripts use CC BY 4.0.

## Article V — Symmetry constraints on elliptic-curve scalar observables

| Manuscript claim | Executed check | Boundary of verification |
| --- | --- | --- |
| Propositions 2.1--2.2, scalar layers and exact parity-oracle reduction | No specific general-purpose verifier | The reduction is explained mathematically in the paper; no parity oracle is implemented |
| Proposed Theorem 3.1, parity obstruction for negation-invariant features | No dedicated formal enumeration or proof assistant certificate | Elementary pairing proof is in the manuscript; the program suite does not certify it |
| Theorem 5.1, intrinsic division-polynomial normalization | `verify_revision_identities.py` checks **27 exact identities** on selected secp256k1 inputs; nine normalized Ward recurrences are checked | Does not prove the identity for all scalars or points, or certify the intrinsic construction's hypotheses generally |
| Section 6, sixfold scalar symmetry and collision identities | `verify_cm_eds.py` checks sixfold quotient identities at 35 known scalar inputs | Does not provide or benchmark an ECDLP collision attack |
| Section 8, Fourier parity and character symmetry | `verify_small_fourier.py` checks the imaginary/nonzero spectrum on selected prime-order curve models | Does not assert a universal nontrivial Fourier-envelope for arbitrary observables |
| Proposition 9.1, random-sign covariance | `verify_revision_identities.py` computes covariance matrices at group orders 7, 13, 19, 31 and 43; maximum error and the 1e-10 tolerance are recorded | Covariance is a **floating-point** finite-dimensional test, not a proof of the stated general identity |
| Proposition 9.2, surrogate Gaussian marginal limit | No limit theorem is program-verified | The statement concerns an explicitly defined random-sign model, not measured deterministic elliptic-curve predicates |
| Proposition 10.1, consequences of an assumed Fourier envelope | No dedicated program independently proves these conditional inequalities | The envelope is a hypothesis; nothing in this supplement establishes it for arbitrary signals |

## Strong limitations and review priorities

1. **Article IV and its 29 November extension remain major mathematical review priorities.** The explicit connected and full convolution-group proof, arithmetic sector scalars, purity/weight inputs, and historical extension-field phases need independent specialist examination. The new note supplies proposed arguments for individual and higher moments; successful finite checks do not certify them.
2. **Article III's Kummer independence and isogeny claims are not software-verified.** Checking the final 78/39 integer thresholds is not checking their geometric prerequisites.
3. **Article II's rigidity results are not computational runtime lower bounds.** The certificate verifies named integers, not cryptanalytic hardness.
4. **Article I's non-split divisors and global Riemann--Roch statements are not covered by finite point enumeration.**
5. **Article V's general parity and probabilistic statements are not established by numerical curve tests.**
6. **No originality or priority assessment is supplied here.** A successful run does not certify that a claim is new.
7. **No external datasets were needed.** The fixed test points/parameters, models, witnesses and numerical tolerances are encoded in the scripts; recorded results are included in `computational-checks/`.

For reproducibility and archive provenance, see `computational-checks/README.md`, `reproducibility/CHECKS_PROVENANCE.json`, `reproducibility/RERUN_REPORT.json`, and `SHA256SUMS.txt`.
