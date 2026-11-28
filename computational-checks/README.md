# Reproducible arithmetic, algebraic and small-field checks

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

The release rerun succeeded with **Python 3.13.5**, **SymPy 1.14.0**, and **NumPy 2.3.5**. Python 3.13 is recommended to reproduce these exact versions. A virtual environment is optional.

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
