# Lean proofs for the ordinate-character calculations

From this directory, with Elan installed, run

```sh
lake exe cache get Mathlib.NumberTheory.JacobiSum.Basic Mathlib.NumberTheory.LegendreSymbol.QuadraticChar.Basic Mathlib.LinearAlgebra.Matrix.SchurComplement Mathlib.Data.Matrix.Rank Mathlib.Data.ZMod.Basic Mathlib.Tactic.FieldSimp Mathlib.Tactic.LinearCombination Mathlib.Tactic.Ring Mathlib.Tactic.NormNum
python check_axioms.py
```

Lean is pinned to 4.19.0 and Mathlib to `c44e0c8ee63ca166450922a373c7409c5d26b00b`; the manifest pins transitive dependencies. The first command fetches precompiled dependencies. The Python audit runs `lake build` and `lake env lean Audit.lean`, checks both version pins, and requires an axiom report for all 24 exported theorems. It rejects missing declarations and any axiom outside Lean's standard foundations: propositional extensionality, classical choice, and quotient soundness. The three finite examples use kernel reduction.

The audit writes a machine-readable report and complete build/axiom logs to `../build/lean-audit/`. Use `--output` to choose a fresh directory for a repeat run; existing evidence is never overwritten. Python 3 is needed for the audit wrapper. The two Lake commands above can also be run directly for inspection.

| Source and declarations | What the kernel checks |
| --- | --- |
| [Ordinate.lean](Ordinate.lean), `chord_difference`, `chord_character`, `quartic_fiber_count` | Field identities for chord slopes, their quadratic characters, and the number of affine points of the quartic in every finite field of odd characteristic. |
| `chord_sum`, `quartic_trace`, `torsion_correlation` | The finite reindexing with its exceptional weight, the point-count correction at infinity, and the correlation forced by a signed translation. The reindexing lemma explicitly takes the chord correspondence and fibre count as hypotheses. |
| `quadratic_gram_off`, `quadratic_gram_diag`, `gram_energy`, `auxiliary_energy` | The full translated-character Gram matrix and the exact squared-trace sum. The off-diagonal identity reduces to Mathlib's Jacobi sum by an affine bijection. |
| `auxiliary_energy_with_zeros` | The same exact parameter energy for arbitrary functions with zeros, with the root-count correction included. This sum includes singular quartic parameters; their separate contribution must still be removed before identifying a smooth-family sum. |
| `twist_pair`, `paired_parameter_fourth` | The complete complementary-weight parameter sum $`4q^2+2q`$ for any function $`g`$ with no zero over the field. The second declaration derives its own energy input. |
| `coset_entry`, `signed_factor`, `contract_lift`, `killed_by_block`, `split_vector` | The signed entries from translations, the matrix action on the quotient, the killed kernel and the complementary rational decomposition. Coset representatives and the signed-translation law are explicit inputs. |
| `even_minor`, `even_rank`, `corank_le_one` | An integral matrix with even diagonal and odd off-diagonal has full rational rank in even size and rational nullity at most one in every size. This is the rank step underlying the possible extra Fourier zero. |
| [Ordinate/Examples.lean](Ordinate/Examples.lean) | All shifts for $`y^2=x^3+3`$ (odd order) and $`y^2=x^3+1`$ (full rational two-torsion) over $`\mathbf F_7`$. The twist-pair fourth moment for $`b=3,4`$ is computed from correlations. The code enumerates actual affine points, the point at infinity and the quartic fibres. |

The general passage from the elliptic group law to the chord correspondence, the all-torsion descent weights, and the character-space Parseval identification remain to be integrated in Lean. The root-count energy lemma does not close these gaps. The sheaf-theoretic results in the supplement have written proofs. The [research note](../research/2026-12-01-ordinate-laws/ORDINATE_LAWS.md) gives their assumptions and dependencies. Lean sources and the Python audit wrapper use the [MIT license](../computational-checks/LICENSE).
