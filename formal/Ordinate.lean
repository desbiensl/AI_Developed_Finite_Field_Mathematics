/-
SPDX-License-Identifier: MIT
Finite-field and linear-algebra components of the ordinate-character proofs.
The hypotheses of the interfaces below are explicit. See README.md for scope.
-/
import Ordinate.Examples
import Mathlib.NumberTheory.JacobiSum.Basic
import Mathlib.NumberTheory.LegendreSymbol.QuadraticChar.Basic
import Mathlib.LinearAlgebra.Matrix.SchurComplement
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Matrix.Rank
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

open scoped BigOperators
open Finset Matrix

namespace Ordinate

/-- The difference of the two squared chord slopes, with a nonvertical chord. -/
theorem chord_difference {F : Type*} [Field F] (y z h : F) (hh : h ≠ 0) :
    ((y + z) / h)^2 - ((y - z) / h)^2 = 4*y*z/h^2 := by
  field_simp
  ring

/-- Applying the actual field character to the chord formula removes the
square denominator and the factor four in odd characteristic. -/
theorem chord_character {F : Type*} [Field F] [Fintype F] [DecidableEq F]
    (h2 : (2 : F) ≠ 0) (y z h : F) (hh : h ≠ 0) :
    quadraticChar F (((y+z)/h)^2-((y-z)/h)^2) =
      quadraticChar F y * quadraticChar F z := by
  rw [chord_difference y z h hh]
  rw [show (4*y*z/h^2) = (2/h)^2 * (y*z) by field_simp; ring]
  rw [map_mul, quadraticChar_sq_one' (div_ne_zero h2 hh), one_mul, map_mul]

/-- Finite reindexing of the autocorrelation after the chord and midpoint cases.
The equivalence models P ↦ 2P-T and the weight at infinity is one. -/
theorem chord_sum {G F : Type*} [Fintype G] [Fintype F]
    (σ : G ≃ G) (summand w : G → ℤ) (h χ : F → ℤ)
    (hchord : ∀ P, summand P = w (σ P))
    (hfibers : (∑ P, w P) = 1 + ∑ x, (1 + h x) * χ x)
    (hbalance : ∑ x, χ x = 0) :
    (∑ P, summand P) = 1 + ∑ x, h x * χ x := by
  simp_rw [hchord]
  rw [Equiv.sum_comp σ w, hfibers]
  simp [add_mul, Finset.sum_add_distrib, hbalance]

/-- The two points at infinity of the monic quartic and the sign in its trace. -/
theorem quartic_trace (q total : ℤ) :
    -(q+1-(q+2+total)) = 1+total := by ring

/-- Each affine fibre of the monic quartic is counted over the actual field. -/
theorem quartic_fiber_count {F : Type*} [Field F] [Fintype F] [DecidableEq F]
    (hF : ringChar F ≠ 2) (g : F → F) (u : F) :
    (∑ x : F, (({w : F | w ^ 2 = (x-u)*g x} : Set F).toFinset.card : ℤ)) =
      (Fintype.card F : ℤ) + ∑ x : F, quadraticChar F ((x-u)*g x) := by
  simp_rw [quadraticChar_card_sqrts hF]
  simp [Finset.sum_add_distrib, add_comm]

/-- Off-diagonal Gram entry of the translated quadratic characters over a
genuine finite field. The affine substitution reduces it to a Jacobi sum. -/
theorem quadratic_gram_off {F : Type*} [Field F] [Fintype F] [DecidableEq F]
    (hp : ringChar F ≠ 2) {x y : F} (hne : x ≠ y) :
    (∑ u : F, quadraticChar F (x-u) * quadraticChar F (y-u)) = -1 := by
  classical
  let χ := quadraticChar F
  have hd : y-x ≠ 0 := sub_ne_zero.mpr hne.symm
  let e := (Equiv.mulLeft₀ (y-x) hd).trans (Equiv.addLeft x)
  have hχ : χ⁻¹ = χ := inv_eq_of_mul_eq_one_left
    (by simpa [pow_two] using (quadraticChar_isQuadratic F).sq_eq_one)
  have hj := jacobiSum_nontrivial_inv (quadraticChar_ne_one hp)
  change jacobiSum χ χ⁻¹ = -χ (-1) at hj
  rw [hχ] at hj
  have hsq : χ (y-x) * χ (y-x) = 1 := by
    simpa [χ, pow_two] using quadraticChar_sq_one hd
  have hneg : χ (-1) * χ (-1) = 1 := by
    simpa [χ, pow_two] using quadraticChar_sq_one (F := F) (neg_ne_zero.mpr one_ne_zero)
  change (∑ u, χ (x-u) * χ (y-u)) = -1
  rw [← Equiv.sum_comp e (fun u => χ (x-u) * χ (y-u))]
  calc
    _ = ∑ z, χ (-1) * (χ z * χ (1-z)) := by
      refine Finset.sum_congr rfl (fun z _ => ?_)
      change χ (x-(x+(y-x)*z)) * χ (y-(x+(y-x)*z)) = _
      rw [show x-(x+(y-x)*z) = -1*(y-x)*z by ring,
          show y-(x+(y-x)*z) = (y-x)*(1-z) by ring]
      simp only [map_mul]
      linear_combination χ (-1) * χ z * χ (1-z) * hsq
    _ = χ (-1) * jacobiSum χ χ := (Finset.mul_sum ..).symm
    _ = -1 := by rw [hj, mul_neg, hneg]

/-- The diagonal contribution to the same Gram matrix. -/
theorem quadratic_gram_diag {F : Type*} [Field F] [Fintype F] [DecidableEq F] (x : F) :
    (∑ u : F, quadraticChar F (x-u) * quadraticChar F (x-u)) =
      (Fintype.card F : ℤ)-1 := by
  classical
  change (∑ u, (fun v => quadraticChar F v * quadraticChar F v) ((Equiv.subLeft x) u)) = _
  rw [Equiv.sum_comp (Equiv.subLeft x) (fun v => quadraticChar F v * quadraticChar F v)]
  have hterm (u : F) : quadraticChar F u * quadraticChar F u =
      1 - (if u = 0 then 1 else 0) := by
    by_cases hu : u = 0
    · simp [hu]
    · rw [if_neg hu, sub_zero, ← pow_two]
      exact quadraticChar_sq_one hu
  change (∑ u, quadraticChar F u * quadraticChar F u) = _
  simp_rw [hterm]
  simp [Finset.sum_sub_distrib]

/-- The squared norm of a character transform with Gram matrix qI-J. -/
theorem gram_energy {F : Type*} [Fintype F] [DecidableEq F]
    (q : ℤ) (h : F → ℤ) (k : F → F → ℤ)
    (hg : ∀ x y, (∑ u, k x u * k y u) = (if x = y then q else 0) - 1) :
    (∑ u, (∑ x, h x * k x u)^2) = q * (∑ x, (h x)^2) - (∑ x, h x)^2 := by
  calc
    _ = ∑ u, ∑ x, ∑ y, (h x * h y) * (k x u * k y u) := by
      simp only [pow_two, Finset.sum_mul_sum]
      congr 1
      funext u
      exact Finset.sum_congr rfl (fun x _ => Finset.sum_congr rfl (fun y _ => by ring))
    _ = ∑ x, ∑ y, (h x*h y) * (∑ u, k x u*k y u) := by
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl (fun x _ => by rw [Finset.sum_comm]; simp [Finset.mul_sum])
    _ = _ := by
      simp_rw [hg]
      simp [mul_sub, mul_ite, Finset.sum_sub_distrib, pow_two,
        Finset.sum_mul_sum, Finset.mul_sum, mul_comm, mul_left_comm, mul_assoc]

/-- Exact energy of the quartic trace family for a polynomial with no root in F. -/
theorem auxiliary_energy {F : Type*} [Field F] [Fintype F] [DecidableEq F]
    (hp : ringChar F ≠ 2) (g : F → F) (ng : ∀ x, g x ≠ 0) :
    let B := fun u => ∑ x, quadraticChar F (g x) * quadraticChar F (x-u)
    let q : ℤ := Fintype.card F
    (∑ u, (-1-B u)^2) = q^2 + q - (∑ x, quadraticChar F (g x))^2 := by
  classical
  dsimp only
  let h := fun x => quadraticChar F (g x)
  let B := fun u => ∑ x, h x * quadraticChar F (x-u)
  let q : ℤ := Fintype.card F
  have hGram (x y : F) : (∑ u, quadraticChar F (x-u)*quadraticChar F (y-u)) =
      (if x = y then q else 0) - 1 := by
    by_cases hxy : x = y
    · subst y
      simpa [q] using quadratic_gram_diag x
    · simpa [hxy] using quadratic_gram_off hp hxy
  have hE := gram_energy q h (fun x u => quadraticChar F (x-u)) hGram
  have hh (x : F) : (h x)^2 = 1 := quadraticChar_sq_one (ng x)
  have hE' : (∑ u, (B u)^2) = q^2 - (∑ x, h x)^2 := by
    simpa [B, hh, q, pow_two] using hE
  have hB : (∑ u, B u) = 0 := by
    dsimp [B]
    rw [Finset.sum_comm]
    apply Finset.sum_eq_zero
    intro x _
    rw [← Finset.mul_sum]
    change h x * (∑ u, quadraticChar F ((Equiv.subLeft x) u)) = 0
    rw [Equiv.sum_comp, quadraticChar_sum_zero hp, mul_zero]
  change (∑ u, (-1-B u)^2) = q^2+q-(∑ x, h x)^2
  simp_rw [show ∀ u, (-1-B u)^2 = 1 + 2*B u + (B u)^2 from fun u => by ring]
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, hB, hE']
  simp [q]
  ring

/-- Root-count correction to the auxiliary trace energy.  Unlike
`auxiliary_energy`, this applies when the ordinate cubic has rational roots.
The sum is over every parameter u, including the singular quartic parameters;
restriction to smooth parameters requires their separate contribution. -/
theorem auxiliary_energy_with_zeros {F : Type*} [Field F] [Fintype F] [DecidableEq F]
    (hp : ringChar F ≠ 2) (g : F → F) :
    let B := fun u => ∑ x, quadraticChar F (g x) * quadraticChar F (x-u)
    let q : ℤ := Fintype.card F
    let r : ℤ := (Finset.univ.filter fun x : F => g x = 0).card
    (∑ u, (-1-B u)^2) = q*(q-r) + q - (∑ x, quadraticChar F (g x))^2 := by
  classical
  dsimp only
  let h := fun x => quadraticChar F (g x)
  let B := fun u => ∑ x, h x * quadraticChar F (x-u)
  let q : ℤ := Fintype.card F
  let r : ℤ := (Finset.univ.filter fun x : F => g x = 0).card
  have hGram (x y : F) : (∑ u, quadraticChar F (x-u)*quadraticChar F (y-u)) =
      (if x = y then q else 0) - 1 := by
    by_cases hxy : x = y
    · subst y
      simpa [q] using quadratic_gram_diag x
    · simpa [hxy] using quadratic_gram_off hp hxy
  have hE := gram_energy q h (fun x u => quadraticChar F (x-u)) hGram
  have hh (x : F) : (h x)^2 = 1 - if g x = 0 then 1 else 0 := by
    by_cases hx : g x = 0
    · simp [h, hx]
    · rw [if_neg hx, sub_zero]
      exact quadraticChar_sq_one hx
  have hcount : (∑ x, (h x)^2) = q-r := by
    simp_rw [hh]
    simp [Finset.sum_sub_distrib, q, r]
  have hE' : (∑ u, (B u)^2) = q*(q-r) - (∑ x, h x)^2 := by
    simpa only [B, hcount] using hE
  have hB : (∑ u, B u) = 0 := by
    dsimp [B]
    rw [Finset.sum_comm]
    apply Finset.sum_eq_zero
    intro x _
    rw [← Finset.mul_sum]
    change h x * (∑ u, quadraticChar F ((Equiv.subLeft x) u)) = 0
    rw [Equiv.sum_comp, quadraticChar_sum_zero hp, mul_zero]
  change (∑ u, (-1-B u)^2) = q*(q-r)+q-(∑ x, h x)^2
  simp_rw [show ∀ u, (-1-B u)^2 = 1 + 2*B u + (B u)^2 from fun u => by ring]
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, hB, hE']
  simp [q]
  ring

/-- An abstract fourth-moment assembly, for odd rational group order.
The two off-origin weights (one for each twist) add to two pointwise. -/
theorem twist_pair {F : Type*} [Fintype F] (q t : ℤ) (A h : F → ℤ)
    (energy : (∑ u, (A u)^2) = q^2+q-t^2) :
    ((q-t)^2 + ∑ u, (1+h u)*(A u)^2) +
    ((q+t)^2 + ∑ u, (1-h u)*(A u)^2) = 4*q^2+2*q := by
  have hpair : (∑ u, (1+h u)*(A u)^2) + (∑ u, (1-h u)*(A u)^2) =
      2 * (∑ u, (A u)^2) := by
    rw [← Finset.sum_add_distrib, Finset.mul_sum]
    exact Finset.sum_congr rfl (fun _ _ => by ring)
  linear_combination hpair + 2 * energy

/-- The exact odd-order twist-pair parameter sum with no input energy bound:
the shifted character sums and both point multiplicities are defined here.
Identifying this expression with the elliptic Fourier moments uses Parseval
and the group-to-quartic autocorrelation identity. -/
theorem paired_parameter_fourth {F : Type*} [Field F] [Fintype F] [DecidableEq F]
    (hp : ringChar F ≠ 2) (g : F → F) (ng : ∀ x, g x ≠ 0) :
    let h := fun x => quadraticChar F (g x)
    let t := -(∑ x, h x)
    let q : ℤ := Fintype.card F
    let A := fun u => -1 - ∑ x, h x * quadraticChar F (x-u)
    ((q-t)^2 + ∑ u, (1+h u)*(A u)^2) +
      ((q+t)^2 + ∑ u, (1-h u)*(A u)^2) = 4*q^2+2*q := by
  apply twist_pair
  simpa only [neg_sq] using auxiliary_energy hp g ng

/-- The affine formula for nonzero rational torsion, abstracted to a signed
translation relation on any group. Diagonal exceptions enter through f^2. -/
theorem torsion_correlation {G : Type*} [Fintype G] [AddCommGroup G]
    (f : G → ℤ) (S : G) (sign : ℤ) (hs : ∀ P, f (P+S) = sign * f P) :
    (∑ P, f P * f (P+S)) = sign * (∑ P, (f P)^2) := by
  simp only [hs, Finset.mul_sum]
  exact Finset.sum_congr rfl (fun _ _ => by ring)

/-- In coset coordinates, signed translation gives the signed-block entries. -/
theorem coset_entry {G D I : Type*} [AddCommGroup G] [AddCommGroup D]
    (incl : D →+ G) (r : I → G) (f : G → ℤ) (s : D → ℤ)
    (htrans : ∀ P t, f (P + incl t) = s t * f P)
    (hneg : ∀ t, s (-t) = s t) (i j : I) (t u : D) :
    f ((r i + incl t) - (r j + incl u)) = s t * f (r i - r j) * s u := by
  rw [show (r i + incl t) - (r j + incl u) =
      ((r i - r j) + incl t) + incl (-u) by simp [sub_eq_add_neg, add_comm, add_assoc, add_left_comm]]
  rw [htrans, htrans, hneg]
  ring

section Compression

variable {I D R : Type*} [Fintype I] [Fintype D] [CommRing R]

def contract (s : D → R) (z : I → D → R) (i : I) : R := ∑ u, s u * z i u

def liftSign (s : D → R) (v : I → R) (i : I) (u : D) : R := s u * v i

def signedApply (K : I → I → R) (s : D → R) (z : I → D → R) (i : I) (t : D) : R :=
  ∑ j, ∑ u, (s t * K i j * s u) * z j u

/-- The full signed-block convolution factors through the compressed matrix. -/
theorem signed_factor (K : I → I → R) (s : D → R) (z : I → D → R) (i : I) (t : D) :
    signedApply K s z i t = s t * ∑ j, K i j * contract s z j := by
  simp only [signedApply, contract, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  exact Finset.sum_congr rfl (fun _ _ => by ring)

omit [Fintype I] in
/-- On signed lifts, contraction multiplies by the size of the torsion subgroup. -/
theorem contract_lift (s : D → R) (hs : ∀ t, s t * s t = 1) (v : I → R) (i : I) :
    contract s (liftSign s v) i = (Fintype.card D : R) * v i := by
  simp [contract, liftSign, ← mul_assoc, hs, nsmul_eq_mul]

theorem killed_by_block (K : I → I → R) (s : D → R) (z : I → D → R)
    (hz : ∀ j, contract s z j = 0) (i : I) (t : D) :
    signedApply K s z i t = 0 := by simp [signed_factor, hz]

omit [Fintype I] in
/-- Over the rationals every vector splits as a signed lift plus a vector
annihilated by contraction. The denominator is the nonzero fibre size. -/
theorem split_vector (s : D → ℚ) (hs : ∀ t, s t * s t = 1) [Nonempty D]
    (z : I → D → ℚ) :
    ∃ (v : I → ℚ) (w : I → D → ℚ),
      (∀ i t, z i t = liftSign s v i t + w i t) ∧ (∀ i, contract s w i = 0) := by
  let d : ℚ := Fintype.card D
  have hd : d ≠ 0 := Nat.cast_ne_zero.mpr Fintype.card_ne_zero
  let v := fun i => contract s z i / d
  refine ⟨v, fun i t => z i t - liftSign s v i t, ?_, ?_⟩
  · intro i t
    ring
  · intro i
    change (∑ t, s t * (z i t - liftSign s v i t)) = 0
    simp only [mul_sub, Finset.sum_sub_distrib]
    change contract s z i - contract s (liftSign s v) i = 0
    rw [contract_lift s hs]
    change contract s z i - d * (contract s z i / d) = 0
    field_simp

end Compression

/-- All even principal minors of an integral matrix with even diagonal and
odd off-diagonal entries are nonzero, hence so are the corresponding rational
minors. Applying this to all indices, or dropping one index, proves the
parity-dependent rank bound for the compressed matrix. -/
theorem even_minor {I : Type*} [Fintype I] [DecidableEq I] (K : Matrix I I ℤ)
    (hK : ∀ i j, (K i j : ZMod 2) = if i = j then 0 else 1)
    (heven : Even (Fintype.card I)) : K.det ≠ 0 := by
  let u : I → ZMod 2 := fun _ => 1
  have hm : (Int.castRingHom (ZMod 2)).mapMatrix K =
      1 + replicateCol Unit u * replicateRow Unit u := by
    ext i j
    by_cases h : i = j
    · subst j
      simpa [u, Matrix.mul_apply, Matrix.replicateCol, Matrix.replicateRow] using hK i i
    · simpa [u, Matrix.mul_apply, Matrix.replicateCol, Matrix.replicateRow,
        Matrix.one_apply, h] using hK i j
  have hc : (Fintype.card I : ZMod 2) = 0 := by
    obtain ⟨k, hk⟩ := heven
    rw [hk, Nat.cast_add]
    exact CharTwo.add_self_eq_zero _
  have hd := congrArg Matrix.det hm
  rw [Matrix.det_one_add_replicateCol_mul_replicateRow] at hd
  have hdet : (K.det : ZMod 2) = 1 := by
    rw [Int.cast_det]
    simpa [u, dotProduct, hc] using hd
  intro hz
  simp [hz] at hdet

/-- Even order gives full rational rank. -/
theorem even_rank {I : Type*} [Fintype I] [DecidableEq I] (K : Matrix I I ℤ)
    (hK : ∀ i j, (K i j : ZMod 2) = if i = j then 0 else 1)
    (heven : Even (Fintype.card I)) :
    (K.map (fun x : ℤ => (x : ℚ))).rank = Fintype.card I := by
  apply Matrix.rank_of_isUnit
  apply (Matrix.isUnit_iff_isUnit_det _).mpr
  rw [← Int.cast_det, isUnit_iff_ne_zero]
  exact_mod_cast even_minor K hK heven

/-- The rational compressed matrix has nullity at most one in every size.
For odd size, the proof deletes one row and the matching column. -/
theorem corank_le_one (n : ℕ) (K : Matrix (Fin n) (Fin n) ℤ)
    (hK : ∀ i j, (K i j : ZMod 2) = if i = j then 0 else 1) :
    n ≤ (K.map (fun x : ℤ => (x : ℚ))).rank + 1 := by
  cases n with
  | zero => exact Nat.zero_le _
  | succ m =>
    by_cases hp : Even (m+1)
    · have he := even_rank K hK (by simpa using hp)
      simp only [Fintype.card_fin] at he
      omega
    · have hm : Even m := Classical.not_not.mp (fun hn => hp (Nat.even_add_one.mpr hn))
      let e := @Fin.castSucc m
      let A := K.submatrix e e
      let B := K.map (fun x : ℤ => (x : ℚ))
      have hA (i j : Fin m) : (A i j : ZMod 2) = if i = j then 0 else 1 := by
        change (K (Fin.castSucc i) (Fin.castSucc j) : ZMod 2) = _
        rw [hK]
        simp
      have hr : (B.submatrix e e).rank = m := by
        simpa [B, A, Matrix.map, Matrix.submatrix] using
          even_rank A hA (by simpa using hm)
      have hf : B.eRank ≠ ⊤ := ne_top_of_le_ne_top
        (by rw [ENat.card_eq_coe_fintype_card]; exact ENat.coe_ne_top _) B.eRank_le_card_width
      have hle := ENat.toNat_le_toNat (B.eRank_submatrix_le e e) hf
      rw [Matrix.eRank_toNat_eq_rank, Matrix.eRank_toNat_eq_rank, hr] at hle
      exact Nat.succ_le_succ hle

end Ordinate
