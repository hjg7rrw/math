import Mathlib

/- A deliberately narrow algebraic reusable claim. It is not a theorem of physical
   stress-energy, causal structure, or material realizability. -/
namespace UMVI

theorem nonnegative_weighted_square_sum
    (a b c x y z : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    0 ≤ a * x^2 + b * y^2 + c * z^2 := by
  exact add_nonneg (add_nonneg (mul_nonneg ha (sq_nonneg x))
    (mul_nonneg hb (sq_nonneg y))) (mul_nonneg hc (sq_nonneg z))

theorem negative_weight_counterexample :
    ¬ (∀ a b c x y z : ℝ, 0 ≤ a * x^2 + b * y^2 + c * z^2) := by
  intro h
  have hbad := h (-1) 0 0 1 0 0
  norm_num at hbad

#print axioms nonnegative_weighted_square_sum
#print axioms negative_weight_counterexample
end UMVI
