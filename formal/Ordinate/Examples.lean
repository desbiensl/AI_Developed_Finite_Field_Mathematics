/-
SPDX-License-Identifier: MIT
Kernel-reduced examples over F_7. None is O. All affine points are enumerated
from the actual curve equation. The general formal field proofs are in Ordinate.
-/
import Mathlib.Data.ZMod.Basic

namespace Ordinate.Seven

abbrev F := ZMod 7
abbrev Point := Option (F × F)

def residues : List F := [0, 1, 2, 3, 4, 5, 6]

def cubic (a b x : F) : F := x^3 + a*x + b

def points (a b : F) : List Point :=
  none :: residues.flatMap (fun x => (residues.filter (fun y => y*y == cubic a b x)).map
    (fun y => some (x,y)))

def chi (x : F) : ℤ := if x == 0 then 0 else if x^3 == 1 then 1 else -1

def ordinate : Point → ℤ
  | none => 0
  | some (_,y) => chi y

def add (a : F) : Point → Point → Point
  | none, Q => Q
  | P, none => P
  | some (x,y), some (z,w) =>
    if x == z && y+w == 0 then none else
      -- In F_7, u⁻¹ = u^5 for u ≠ 0.
      let m := if x == z then (3*x^2+a)*(2*y)^5 else (w-y)*(z-x)^5
      let X := m^2-x-z
      some (X, m*(x-X)-y)

def correlation (a b : F) (T : Point) : ℤ :=
  ((points a b).map (fun P => ordinate P * ordinate (add a P T))).sum

def quarticTrace (a b u : F) : ℤ :=
  -- The leading coefficient is one. There are two rational points at infinity.
  let affine := (residues.map (fun x => (residues.filter (fun w =>
    w*w == (x-u)*cubic a b x)).length)).sum
  8 - (2 + (affine : ℤ))

def torsion (a b : F) : List Point :=
  none :: ((residues.filter (fun e => cubic a b e == 0)).map (fun e => some (e,0)))

def sign (a : F) : Point → ℤ
  | none => 1
  | some (e,_) => chi (-(3*e^2+a))

def predicted (a b : F) (T : Point) : ℤ :=
  let D := torsion a b
  if D.contains T then sign a T * ((points a b).length - (D.length : ℤ))
  else -chi (-1) * (D.map (fun S => match add a T S with
    | none => 0
    | some (x,_) => sign a S * quarticTrace a b x)).sum

def allShifts (a b : F) : Bool :=
  (points a b).all (fun T => correlation a b T == predicted a b T)

def fourth (a b : F) : ℤ := ((points a b).map (fun T => correlation a b T ^ 2)).sum

-- These are kernel computations, with no native evaluator or external certificate.
set_option maxRecDepth 20000 in
theorem odd_autocorrelation : allShifts 0 3 = true := by decide

set_option maxRecDepth 20000 in
theorem torsion_autocorrelation : allShifts 0 1 = true := by decide

set_option maxRecDepth 20000 in
theorem twist_pair_fourth : fourth 0 3 + fourth 0 4 = 4*7^2+2*7 := by decide

end Ordinate.Seven
