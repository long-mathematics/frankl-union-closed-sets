import Std

/- Finite set-family reduction, independent of SAT encoders and solvers. -/
namespace FranklSection
abbrev PointSet (P : Type) := P → Prop
def emptySet {P : Type} : PointSet P := fun _ => False
def joinSet {P : Type} (A B : PointSet P) : PointSet P := fun x => A x ∨ B x
def below {P : Type} (A B : PointSet P) : Prop := ∀ x, A x → B x
def avoids {P : Type} (A J : PointSet P) : Prop := ∀ x, J x → ¬ A x
def bigUnion {P : Type} (G : List (PointSet P)) : PointSet P :=
  G.foldr joinSet emptySet

theorem bigUnion_spec {P : Type} (G : List (PointSet P)) (x : P) :
    bigUnion G x ↔ ∃ B, B ∈ G ∧ B x := by
  induction G with
  | nil => simp [bigUnion, emptySet]
  | cons A G ih =>
    simp only [bigUnion, List.foldr_cons, joinSet]
    change (A x ∨ bigUnion G x) ↔ _
    rw [ih]
    constructor
    · intro h
      rcases h with h | ⟨B, hB, hx⟩
      · exact ⟨A, by simp, h⟩
      · exact ⟨B, by simp [hB], hx⟩
    · rintro ⟨B, hB, hx⟩
      simp only [List.mem_cons] at hB
      rcases hB with rfl | hB
      · exact Or.inl hx
      · exact Or.inr ⟨B, hB, hx⟩

theorem bigUnion_member {P : Type} (F : List (PointSet P))
    (h0 : emptySet ∈ F)
    (hc : ∀ A ∈ F, ∀ B ∈ F, joinSet A B ∈ F)
    (G : List (PointSet P)) (hs : ∀ A ∈ G, A ∈ F) :
    bigUnion G ∈ F := by
  induction G with
  | nil => exact h0
  | cons A G ih =>
    apply hc A (hs A (by simp)) (bigUnion G)
    apply ih
    intro B hB
    exact hs B (by simp [hB])

theorem avoiding_is_principal {P : Type} (F : List (PointSet P))
    (h0 : emptySet ∈ F)
    (hc : ∀ A ∈ F, ∀ B ∈ F, joinSet A B ∈ F)
    (J : PointSet P) :
    ∃ Z, Z ∈ F ∧ ∀ B ∈ F, (avoids B J ↔ below B Z) := by
  classical
  let G := F.filter (fun B => decide (avoids B J))
  have hG : ∀ B, B ∈ G ↔ B ∈ F ∧ avoids B J := by
    intro B
    simp [G]
  refine ⟨bigUnion G, bigUnion_member F h0 hc G ?_, ?_⟩
  · intro B hB
    exact ((hG B).mp hB).1
  · intro B hB
    constructor
    · intro havoid x hx
      exact (bigUnion_spec G x).mpr ⟨B, (hG B).mpr ⟨hB,havoid⟩, hx⟩
    · intro hbelow x hxJ hxB
      obtain ⟨C,hC,hxC⟩ := (bigUnion_spec G x).mp (hbelow x hxB)
      exact ((hG C).mp hC).2 x hxJ hxC

end FranklSection
#print axioms FranklSection.avoiding_is_principal
