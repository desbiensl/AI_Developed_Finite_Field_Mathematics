# Reproducible arithmetic, algebraic and small-field checks

The suite has 16 checker scripts: seven original programs, three November 2
companions, four November 27–29 research checkers and two December research checkers. The orchestration script is additional to those 16.

## Run the complete suite without replacing historical evidence

From the repository root:

```sh
python -m pip install -r computational-checks/requirements.txt
python computational-checks/run_all_checks.py --jobs 2
```

The runner executes every checker at its full default scope in an isolated copy of the arithmetic sources and prime certificate. It writes commands, versions, source hashes, exit codes, result hashes, logs and comparisons with historical outputs under `build/finite-checks/`. It also requires all 16 scripts to reject `python -O`, which would otherwise disable assertion-based checks. For another run use a fresh `--output` path. The runner does not overwrite the committed result archives.

The [2 December run](../reproducibility/audit-2026-12-02/finite/REPORT.json) passed all 16 checks and all 16 optimization guards with Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0. Differences from previous mathematical JSON results are limited to Python-version and elapsed-time metadata. Exact computations remain distinct from the documented numerical eigenvalue and Fourier comparisons.

## December 2 all-degree arithmetic certificates

`verify_all_degree_congruences.py` accompanies [Proposition 7 of supplement 10](../research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.md#result-7). It checks the diagonal Gram-power congruences modulo two and four, their skew-symmetric refinement modulo eight, characteristic-polynomial reduction modulo two, and the relation between full and compressed moments.

Its [recorded output](../research/2026-11-29-individual-higher-moments/all_degree_congruences_results.json) covers 2,326 generic sign matrices and 352 elliptic models, even degrees 2–40, 2,678 characteristic polynomials and 7,040 full/compressed moment comparisons. Generic matrices exhaust both symmetry signs in sizes 1–5 and use 32 specified samples for each sign in sizes 6 and 8. Elliptic models exhaust nonsingular short curves over the fields of sizes 5, 7, 11 and 13, with 24 specified models over the field of size 25. Both signs and all rational two-torsion orders occur, including three zero-function cases. Python integers are used throughout; the largest observed value occupied 125 bits.

```sh
python computational-checks/verify_all_degree_congruences.py --output build/congruences.json
```

The generic matrix checks are independent of the elliptic-group implementation. The elliptic part reuses `verify_twist_torsion.py`, so it is not an independent field-arithmetic implementation. The written proof establishes the all-degree statement; finite tests alone do not.

## December 1 ordinate-character laws

Run `python computational-checks/verify_ordinate_laws.py` from the repository root.
It writes the [deterministic finite-field results](../research/2026-12-01-ordinate-laws/finite_checks.json).
It checks completed quadratic traces, the direct triangle formula, mixed symmetric-power sums, and the cubic determinant by elliptic norm pushforward and Newton identities.
The field arithmetic and group law come from `verify_twist_torsion.py`. Only the empirical CDF comparisons use numerical eigenvalues. The [Lean verification](../formal/README.md) runs separately.

## November 29 individual and higher moments

Two new checkers accompany the
[individual and higher-moment note](../research/2026-11-29-individual-higher-moments/INDIVIDUAL_AND_HIGHER_MOMENTS.md).
Its proposed proofs cover the exact fourth-moment twist difference, the
individual fourth-moment limit, all fixed Catalan even moments and vanishing
limiting odd moments, and the support bound
$`\lvert S_E(\psi)\rvert\le2\sqrt{dq}`$. The scope includes both signs of
$`\chi(-1)`$ and all $`d=1,2,4`$. Independent specialist review remains pending.

Run from the repository root with assertions enabled:

~~~sh
python computational-checks/verify_individual_fourth.py
python computational-checks/verify_higher_moments.py
~~~

**`verify_individual_fourth.py`** checks the exact twist-difference and individual
fourth-moment formulas, weighted torsion and Gram identities, and the stated
finite weighted-correlation bounds. The recorded run covers **1,670 models**:
all 942 nonsingular short models at primes 5 through 19, all 600 over F25, and
64 sampled models each over F49 and F125. Each selected model is checked with
its twist. All 73,546 weighted parameter checks and 7,826 weighted Gram checks
passed, as did 12 numerical spectral normalization comparisons. Three
zero-function cases are included. Its `--output` option changes the JSON path.

**`verify_higher_moments.py`** chooses and verifies invariant-factor coordinates
for each finite elliptic group. Guarded integer convolutions and Python
arbitrary-precision final dot products compute raw moments in degrees
**1–8, 10 and 12**. The recorded run covers **2,602 models in 1,301 twist pairs**,
with **7,806 integer convolutions** and **656 exact dense-matrix cross-checks**,
all passed. The latter compare moment and centered Gram formulas using a
separate matrix calculation; they are not floating-point eigenvalue tests.
The checker also checks divisibility, odd symmetry, and normalization.

The higher-moment sample uses a specified list of primes through 1009, plus
F25, F49, F125, and five specified models and their twists over F625. At the
tested fields of size at most 127 it uses every $`j`$-value other than $`0`$ and
$`1728`$; in larger tested prime fields it samples 48 distinct such values.
The specified exceptional $`j`$ classes are also included. This does not mean
every prime or every curve model up to 1009 was tested. Isomorphic repetitions
can occur, and no statistical independence is claimed.

Higher-moment options include `--max-prime` (a cutoff within that specified
prime list), `--ordinary-j-limit`, `--matrix-check-max-q`, `--no-extensions`,
`--seed`, `--arithmetic-checker`, and `--output`. It writes a JSON report and a
CSV of the same basename. Normalized decimal summaries and some normalization
comparisons use floating point; raw moments and the documented integer
identities are exact.

| Checker | Default recorded output |
| --- | --- |
| `verify_individual_fourth.py` | [individual_fourth_results.json](../research/2026-11-29-individual-higher-moments/individual_fourth_results.json) |
| `verify_higher_moments.py` | [higher_moments_results.json](../research/2026-11-29-individual-higher-moments/higher_moments_results.json) and [higher_moments_results.csv](../research/2026-11-29-individual-higher-moments/higher_moments_results.csv) |

**Both scripts reuse `verify_twist_torsion.py` for finite-field arithmetic and
the elliptic group law.** They are distinct calculations using a common core,
not independent arithmetic implementations. NumPy is required; the recorded
runs use Python 3.12.14 and NumPy 2.3.5. These finite checks do not establish
the Tannakian group, purity, a uniform theorem for every moment degree, or a
semicircle law. The proposed proofs and their cited inputs must be examined
separately. See [VERIFICATION.md](../VERIFICATION.md) for claim-level coverage
and the [report build script](../research/2026-11-29-individual-higher-moments/build_report.py)
for reproducing the document editions.

## November 28 twist and torsion follow-up

**verify_twist_torsion.py** checks the unified twist-pair fourth moment, the
two-torsion action on auxiliary traces, exact matrix compression, Fourier zero
counts, and correlation/moment congruences. It implements its finite fields
and elliptic group law separately from the preceding checker.

Run from the repository root:

~~~sh
python computational-checks/verify_twist_torsion.py
~~~

The default run covers 11,048 models: every nonsingular short model at primes
5 through 43, every model over F25 and F49, and 128 deterministic sampled
models over F125 closed under the chosen twist. The output is
**research/2026-11-28-twist-torsion/twist_torsion_results.json**.
The extension-field encodings and exact scope are recorded in that JSON.

NumPy is required for exact integer matrix products and the separate
floating-point eigenvalue checks. The recorded run used Python 3.12.14 and
NumPy 2.3.5. Options include **--max-prime**, **--no-extensions**,
**--no-numerical**, and **--output**. Assertions must remain enabled.

All models passed. The maximum absolute discrepancy in the 1,051 numerical
full/reduced eigenvalue comparisons was below 8.2e-14. This is a numerical
cross-check; the exact zero-count proof uses integer rank modulo two.
The program checks finite values against the proposed correlation bound but
does not mechanically verify the étale-cohomology argument.

## November 27 research supplement

`verify_research_extensions.py` independently implements small prime-field group
arithmetic and checks the proposed supplement in `research/2026-11-review/`.
It uses NumPy and SymPy from the existing requirements, without importing
the original elliptic-curve helper implementations.

From the repository root, run:

```sh
python computational-checks/verify_research_extensions.py --max-prime 43
```

The output defaults to `research/2026-11-review/extension_results.json`.
Assertions must remain enabled. `--no-numerical` skips the eigenvalue and FFT
cross-checks while retaining exact arithmetic and symbolic checks.

Coverage: all 7,968 nonsingular short Weierstrass models at primes 5 through 43;
2,744 odd-order models (including 78 noncyclic models), 5,224 even-order models,
265,248 non-two-torsion shifts, 7,704 nonzero two-torsion shifts, and 2,744
model-by-model quadratic-twist comparisons. Isomorphic repetitions are included.
Symbolic checks cover Hessian conjugacy, the Kummer-atom transformation, and
the fourth-moment simplification; a small isolated Hessian cycle is checked at
p=43. Numerical spectral checks use a full group-convolution matrix, so no
cyclicity assumption is made.

The recorded tests are finite consistency checks. They do not formally prove
the general statements or certify the repository's advanced geometric claims.

## Original and November 2 checks

This folder contains the **seven original assertion-based Python programs**, their input certificates, archived run outputs, and five machine-readable result reports. All required program dependencies beyond the declared Python packages and inputs are included here. The original scripts and associated result files are preserved without mathematical changes; separate rerun records are provided in `../reproducibility/RERUN_REPORT.json`. No unpublished handoff or internal archive is needed to run the checks.

## Interpreter and packages

The historical release rerun succeeded with **Python 3.13.5**, **SymPy 1.14.0**, and **NumPy 2.3.5**. Python 3.13 is recommended to reproduce these exact versions. A virtual environment is optional.

```sh
python --version
python -m pip install -r requirements.txt
```

All checks deliberately use `assert`. **Do not run Python with `-O`, `-OO`, or `PYTHONOPTIMIZE` enabled**; optimization can remove the assertions and produce misleading PASS output. No internet access is needed when the packages are already installed. The programs do not request private keys.

## Run the programs

Run these commands in the `computational-checks/` directory:

```sh
python verify_prime_certificate.py
python verify_cm_eds.py
python verify_osculation.py --output validation_results.json
python verify_mumford.py
python check_finite_algebra.py
python verify_small_fourier.py
python verify_revision_identities.py
```

When rerunning, the programs overwrite the five result JSON files in the current directory. **Use a copy of `computational-checks/` if you want to keep archived outputs byte-for-byte unchanged.** The paper texts are not edited by these programs.

## Input and output mapping

| Script | Input beyond Python script | Archived machine-readable output |
| --- | --- | --- |
| `verify_prime_certificate.py` | `prime_certificate.json` | Console PASS; `prime_certificate_run.txt` |
| `verify_cm_eds.py` | `prime_certificate.json` and imported certificate checker; SymPy | `cm_eds_results.json` |
| `verify_osculation.py` | Standard library | `validation_results.json` |
| `verify_mumford.py` | Imports helpers from `verify_osculation.py` | `mumford_results.json` |
| `check_finite_algebra.py` | SymPy | Console PASS; `finite_algebra_run.txt` |
| `verify_small_fourier.py` | NumPy and helper from `verify_osculation.py` | `small_fourier_results.json` |
| `verify_revision_identities.py` | NumPy and SymPy | `revision_identity_results.json` |

The archived `*_run.txt` files record the earlier console outputs. The independent rerun logs are stored at `../reproducibility/rerun_logs/`. The newer rerun compared all five generated JSON reports byte-for-byte against the archives and recorded the results in `../reproducibility/RERUN_REPORT.json`.

## Interpretation

A successful script run is **not** a mathematical proof assistant verification and does not test the entirety of the published arguments. It checks the precise hard-coded models, values, and symbolic expressions in the source. The Fourier transform and covariance assertions use floating-point numerical tolerances; the program records the tolerance in each case. Curve enumeration, modular arithmetic, polynomial congruences and correlation dot products operate on exact integers (with intermediate symbolic expressions handled by SymPy).

For the exact relationship to numbered propositions and theorems in the five papers, read `../VERIFICATION.md`. That document explicitly distinguishes arithmetic checks from unverified geometric hypotheses and asymptotic claims.

## Software license

The Python verification scripts are available under the **MIT License**; see [`LICENSE`](LICENSE). Their successful execution does not certify the mathematical theorems.
