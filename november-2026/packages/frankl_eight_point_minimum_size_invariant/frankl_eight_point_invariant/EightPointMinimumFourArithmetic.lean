import Std

theorem four_anchor_bound (m d e p q : Int)
    (hm : m=q+p+2) (hp : p<=e) (hq : q<=2+4*e)
    (hdeg : 4*m+e<=8*d) : 21*m<=40*d+4 := by omega

theorem no_four_anchor_bound (m d : Int)
    (hm : 2<=m) (hdeg : 5*m<=8*d+2) : 21*m<=40*d+4 := by omega

theorem fibre_coefficients : (4:Nat)<=4*1 ∧ (6:Nat)<=4*2 ∧ (4:Nat)<=4*3 := by decide

theorem excludes_29_15 (h : (21:Int)*29<=40*15+4) : False := by omega
theorem excludes_30_15 (h : (21:Int)*30<=40*15+4) : False := by omega
theorem excludes_28_14 (h : (21:Int)*28<=40*14+4) : False := by omega

#print axioms four_anchor_bound
#print axioms no_four_anchor_bound
#print axioms fibre_coefficients
#print axioms excludes_29_15
