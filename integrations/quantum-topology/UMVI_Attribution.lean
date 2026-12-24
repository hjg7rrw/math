import Mathlib

namespace UMVI

-- Endpoint differencing cancels a common offset.
theorem endpoint_difference (a b g1 g2 : ℝ) :
    (a*g1+b)-(a*g2+b) = a*(g1-g2) := by ring

-- A disturbance proportional to the template is indistinguishable from gain.
theorem source_shaped_alias (a c g b : ℝ) :
    a*g+b+c*g = (a+c)*g+b := by ring

-- The gain-bias relation: no division, valid for any signed contrast.
theorem endpoint_bias_identity (a g1 g2 b1 b2 : ℝ) :
    ((a*g1+b1)-(a*g2+b2))-a*(g1-g2) = b1-b2 := by ring

-- A bound on differential disturbance gives a bound on gain error.
theorem contrast_bias_bound (e d k : ℝ) (hd : 0 < d)
    (h : |e| * d ≤ k*d) : |e| ≤ k := by
  by_contra hn
  have hlt : k < |e| := lt_of_not_ge hn
  have hh := mul_lt_mul_of_pos_right hlt hd
  linarith

-- A second measurement sharing the same alias cannot restore rank.
theorem shared_reference_alias (a c g h : ℝ) :
    a*g+c*g = (a+c)*g ∧ a*h+c*h = (a+c)*h := by
  constructor <;> ring

#print axioms endpoint_difference
#print axioms source_shaped_alias
#print axioms endpoint_bias_identity
#print axioms contrast_bias_bound
#print axioms shared_reference_alias

end UMVI
