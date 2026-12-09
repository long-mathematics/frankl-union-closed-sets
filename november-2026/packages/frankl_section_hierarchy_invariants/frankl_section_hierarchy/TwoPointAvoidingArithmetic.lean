import Std

/- Arithmetic only; see TWO_POINT_AVOIDING_INVARIANT.txt for set premises. -/
theorem pair_section_cardinality (k n du dv r : Int) :
    (2*k+1) - (k-du) - (k-dv) + (n-1+r) = n+du+dv+r := by omega

theorem pair_section_degree (k n dw ruw rvw ruvw : Int) :
    (k-dw) - (n-1+ruw) - (n-1+rvw) + (n-2+ruvw) =
    k-n-dw-ruw-rvw+ruvw := by omega

theorem pair_avoiding_witness (k n du dv dw ruv ruw rvw ruvw : Int)
    (h : n+du+dv+ruv <= 2*(k-n-dw-ruw-rvw+ruvw)) :
    du+dv+2*dw+ruv+2*(ruw+rvw-ruvw) <= 2*k-3*n := by omega

theorem first_shell_pair (dw a b c : Int)
    (h : 2*dw+1+2*(a+b-c) <= 2*27-3*13) :
    dw+a+b-c <= 7 := by omega

theorem second_shell_pair (dw a b c : Int)
    (h : 2*dw+1+2*(a+b-c) <= 2*28-3*13) :
    dw+a+b-c <= 8 := by omega

#print axioms pair_section_cardinality
#print axioms pair_section_degree
#print axioms pair_avoiding_witness
#print axioms first_shell_pair
#print axioms second_shell_pair
