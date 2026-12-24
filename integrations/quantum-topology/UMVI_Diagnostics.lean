import Mathlib

namespace UMVI

-- Diagonal components of the Hessian from three antipodal axial mass pairs,
-- omitting the common positive factor G / R^3.
def hx (a b c : ℝ) := -2*a + b + c
def hy (a b c : ℝ) := a - 2*b + c
def hz (a b c : ℝ) := a + b - 2*c

theorem axis_trace_zero (a b c : ℝ) :
    hx a b c + hy a b c + hz a b c = 0 := by
  unfold hx hy hz
  ring

theorem axis_common_shift (a b c k : ℝ) :
    hx (a+k) (b+k) (c+k) = hx a b c ∧
    hy (a+k) (b+k) (c+k) = hy a b c ∧
    hz (a+k) (b+k) (c+k) = hz a b c := by
  unfold hx hy hz
  constructor
  · ring
  · constructor <;> ring

theorem axial_positive_nonunique :
    (0 : ℝ) < 1 ∧ (0 : ℝ) < 2 ∧ (1 : ℝ) ≠ 2 ∧
    hx 1 1 1 = hx 2 2 2 ∧ hy 1 1 1 = hy 2 2 2 ∧ hz 1 1 1 = hz 2 2 2 := by
  norm_num [hx, hy, hz]

theorem product_calibration_ambiguity :
    (1 : ℝ) * 6 = 2 * 3 ∧ (1 : ℝ) ≠ 2 ∧ (6 : ℝ) ≠ 3 := by
  norm_num

theorem two_channel_unique (a b c d x y u v : ℝ)
    (hdet : a*d-b*c ≠ 0)
    (h1 : a*x+b*y = a*u+b*v)
    (h2 : c*x+d*y = c*u+d*v) : x = u ∧ y = v := by
  have hx' : (a*d-b*c)*(x-u) = 0 := by
    linear_combination d*h1 - b*h2
  have hy' : (a*d-b*c)*(y-v) = 0 := by
    linear_combination a*h2 - c*h1
  exact ⟨sub_eq_zero.mp ((mul_eq_zero.mp hx').resolve_left hdet),
    sub_eq_zero.mp ((mul_eq_zero.mp hy').resolve_left hdet)⟩

#print axioms axis_trace_zero
#print axioms axis_common_shift
#print axioms axial_positive_nonunique
#print axioms product_calibration_ambiguity
#print axioms two_channel_unique

end UMVI
