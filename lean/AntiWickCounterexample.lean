/-
Algebraic scaffold for "Anti-Wick ordering does not restore the operator
clock bound on a null cone".
Core Lean 4 only (no Mathlib), exact rational and integer arithmetic.
The analysis (closed forms, spectral theorem, interval enclosures) is NOT
formalised here; it is in the paper and in the certificate scripts.
-/
namespace AntiWickCounterexample

/-! ### Finite spectral measures: lists of (weight, energy) -/

/-- `sumW f m` is the integral of `f` against the atomic measure `m`. -/
def sumW (f : Rat → Rat) : List (Rat × Rat) → Rat
  | [] => 0
  | p :: m => p.1 * f p.2 + sumW f m

def Nonneg (m : List (Rat × Rat)) : Prop := ∀ p ∈ m, (0 : Rat) ≤ p.1

theorem sumW_mono (f g : Rat → Rat) (hfg : ∀ e, f e ≤ g e) :
    ∀ m : List (Rat × Rat), Nonneg m → sumW f m ≤ sumW g m
  | [], _ => by simp [sumW]
  | p :: m, h => by
    have hp : (0 : Rat) ≤ p.1 := h p (by simp)
    have ih := sumW_mono f g hfg m (fun q hq => h q (by simp [hq]))
    have h1 : p.1 * f p.2 ≤ p.1 * g p.2 := Rat.mul_le_mul_of_nonneg_left (hfg p.2) hp
    simp only [sumW]
    grind

theorem sumW_scale (c : Rat) (f : Rat → Rat) :
    ∀ m : List (Rat × Rat), sumW (fun e => c * f e) m = c * sumW f m
  | [] => by simp [sumW]
  | p :: m => by
    have ih := sumW_scale c f m
    simp only [sumW]
    grind

theorem sumW_add (f g : Rat → Rat) :
    ∀ m : List (Rat × Rat), sumW (fun e => f e + g e) m = sumW f m + sumW g m
  | [] => by simp only [sumW]; grind
  | p :: m => by
    have ih := sumW_add f g m
    simp only [sumW]
    grind

/-- Lemma 4 (resolvent window), atomic form.  `k` is the resolvent kernel
`1/((E-mu)^2+g^2)`, `chi` the indicator of the window, with `G = 1/g^2` and
`B = 1/R^2`.  If `k <= G` on the window and `k <= B` off it, then
`N^2 <= G m(window) + B m(total)`. -/
theorem resolvent_window (k chi : Rat → Rat) (G B : Rat)
    (h : ∀ e, k e ≤ G * chi e + B * 1) (m : List (Rat × Rat)) (hm : Nonneg m) :
    sumW k m ≤ G * sumW chi m + B * sumW (fun _ => 1) m := by
  have h1 := sumW_mono k (fun e => G * chi e + B * 1) h m hm
  have h2 := sumW_add (fun e => G * chi e) (fun _ => B * 1) m
  have h3 := sumW_scale G chi m
  have h4 := sumW_scale B (fun _ => 1) m
  grind

/-- Lemma 4, solved for the window weight, total mass one. -/
theorem window_weight (N2 M g2 iR2 : Rat) (hg : 0 ≤ g2) (G : Rat) (hG : g2 * G = 1)
    (h : N2 ≤ G * M + iR2) : g2 * (N2 - iR2) ≤ M := by
  have h1 : g2 * (N2 - iR2) ≤ g2 * (G * M) :=
    Rat.mul_le_mul_of_nonneg_left (by grind) hg
  have h2 : g2 * (G * M) = M := by
    have : g2 * (G * M) = (g2 * G) * M := by grind
    rw [this, hG]; grind
  grind

/-- Section 5 (weight times value), atomic form: `F >= F1 chi` pointwise gives
`F1 m(window) <= <F>`. -/
theorem window_value (F chi : Rat → Rat) (F1 : Rat) (h : ∀ e, F1 * chi e ≤ F e)
    (m : List (Rat × Rat)) (hm : Nonneg m) : F1 * sumW chi m ≤ sumW F m := by
  have h1 := sumW_mono (fun e => F1 * chi e) F h m hm
  have h2 := sumW_scale F1 chi m
  grind

/-- The contradiction: `w F1 > C V`, `M >= w`, `F1 M <= A` and `T <= V`
exclude `A <= C T`. -/
theorem no_order (w M F1 A T V C : Rat) (hF : 0 ≤ F1) (hC : 0 ≤ C) (hw : w ≤ M)
    (hA : F1 * M ≤ A) (hT : T ≤ V) (hgap : C * V < F1 * w) : ¬ A ≤ C * T := by
  intro hle
  have h1 : F1 * w ≤ F1 * M := Rat.mul_le_mul_of_nonneg_left hw hF
  have h2 : C * T ≤ C * V := Rat.mul_le_mul_of_nonneg_left hT hC
  grind

/-! ### Lemma 5: the vacuum clock factor -/

/-- For `0 <= x, y <= sigma < 1` the product `(1-x)(1-y)` is at least `(1-sigma)^2`. -/
theorem clock_factor (x y sigma : Rat) (hs : sigma < 1) (hx : x ≤ sigma) (hy : y ≤ sigma) :
    (1 - sigma) * (1 - sigma) ≤ (1 - x) * (1 - y) := by
  have h1 : (0 : Rat) ≤ (sigma - x) * (1 - sigma) := Rat.mul_nonneg (by grind) (by grind)
  have h2 : (0 : Rat) ≤ (1 - x) * (sigma - y) := Rat.mul_nonneg (by grind) (by grind)
  grind

/-! ### Lemma 3: tail ratio of the matrix rows -/

/-- For `m + 2 <= n` the squared ratio of consecutive rows is below one:
`((n+m+3)(n+m+5))^2 < 16 (n+1)(n+2)(n+3)(n+4)`. -/
theorem row_ratio (n m : Nat) (h : m + 2 ≤ n) :
    ((n + m + 3) * (n + m + 5)) * ((n + m + 3) * (n + m + 5))
      < 16 * (((n + 1) * (n + 2)) * ((n + 3) * (n + 4))) := by
  have a : (n + m + 3) * (n + m + 5) ≤ (2 * n + 1) * (2 * n + 3) :=
    Nat.mul_le_mul (by omega) (by omega)
  have b : (2 * n + 1) * (2 * n + 3) < (2 * (n + 1)) * (2 * (n + 2)) :=
    Nat.mul_lt_mul_of_lt_of_le (by omega) (by omega) (by omega)
  have c : (2 * n + 1) * (2 * n + 3) ≤ (2 * (n + 3)) * (2 * (n + 4)) :=
    Nat.mul_le_mul (by omega) (by omega)
  have d := Nat.mul_lt_mul_of_lt_of_le (Nat.lt_of_le_of_lt a b) (Nat.le_trans a c)
    (Nat.mul_pos (by omega) (by omega))
  have e : (2 * (n + 1)) * (2 * (n + 2)) * ((2 * (n + 3)) * (2 * (n + 4)))
      = 16 * (((n + 1) * (n + 2)) * ((n + 3) * (n + 4))) := by grind
  rw [e] at d; exact d

/-! ### Theorem 1: the two endpoint inequalities, with `e > 2.718` -/

/-- `sigma = 0.42`: the exponent is at least 259. -/
theorem exponent_low : (259 : Rat) ≤ 42 / 100 * 2500 / (4 * (201 / 200)) - 2 - 1 / 1200 := by
  decide +kernel

/-- `sigma = 1 - 10^-150`: the exponent is at least 619. -/
theorem exponent_high :
    (619 : Rat) ≤ (1 - 1 / 10 ^ 150) * 2500 / (4 * (201 / 200)) - 2 - 1 / 1200 := by
  decide +kernel

/-- `2.718^259 * (1/200) * 8.39e-110 * 0.58 > 1`, cleared of denominators. -/
theorem endpoint_low :
    1000 ^ 259 * 200 * 10 ^ 112 * 100 < 2718 ^ 259 * 839 * 58 := by decide +kernel

/-- `2.718^619 * (1/200) * 8.39e-110 * 10^-150 > 1`, cleared of denominators. -/
theorem endpoint_high :
    1000 ^ 619 * 200 * 10 ^ 112 * 10 ^ 150 < 2718 ^ 619 * 839 := by decide +kernel

end AntiWickCounterexample

#print axioms AntiWickCounterexample.resolvent_window
#print axioms AntiWickCounterexample.window_weight
#print axioms AntiWickCounterexample.window_value
#print axioms AntiWickCounterexample.no_order
#print axioms AntiWickCounterexample.clock_factor
#print axioms AntiWickCounterexample.row_ratio
#print axioms AntiWickCounterexample.exponent_low
#print axioms AntiWickCounterexample.exponent_high
#print axioms AntiWickCounterexample.endpoint_low
#print axioms AntiWickCounterexample.endpoint_high
