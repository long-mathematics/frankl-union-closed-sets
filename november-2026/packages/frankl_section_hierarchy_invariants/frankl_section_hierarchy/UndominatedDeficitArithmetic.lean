import Std

/- Arithmetic consequences only. The crown, section-abundance, and graph
premises are justified in UNDOMINATED_DEFICIT_INVARIANT.txt. -/
theorem deficit_witness (k n du dv r : Int)
    (h : k + 1 + du <= 2 * (k - n + 1 - dv - r)) :
    du + 2*dv + 2*r <= (k - 2*n - 1) + 2 := by omega

theorem undominated_lower (k n du dv r : Int)
    (hv : 0 <= dv) (hr : 0 <= r)
    (h : du + 2*dv + 2*r <= (k - 2*n - 1) + 2) :
    2*n - 1 <= k - du := by omega

theorem multiple_noncritical_lower (k n du dv r : Int)
    (hvr : 1 <= dv + r)
    (h : du + 2*dv + 2*r <= (k - 2*n - 1) + 2) :
    2*n + 1 <= k - du := by omega

theorem second_shell_deficit (du dv r : Int)
    (hu : 1 <= du) (hvr : 1 <= dv+r)
    (h : du + 2*dv + 2*r <= 3) : du = 1 := by omega

#print axioms deficit_witness
#print axioms undominated_lower
#print axioms multiple_noncritical_lower
#print axioms second_shell_deficit
