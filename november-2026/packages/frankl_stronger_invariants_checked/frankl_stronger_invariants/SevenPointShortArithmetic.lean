import Std

/- Arithmetic certificate only; the family-to-inequality reduction is in
SEVEN_POINT_SHORT_PROOF.txt. All coefficients are scaled by twelve. -/
set_option maxRecDepth 100000
set_option maxHeartbeats 10000000
def bit (x i : Nat) : Bool := (x / 2^i) % 2 == 1
def inside (x : Nat) : Nat := ((List.range 3).filter (bit x)).length
def outside (x : Nat) : Nat := ((List.range 4).filter (fun i => bit x (i+3))).length
def admissible (x : Nat) : Bool := x < 128 && (x == 0 || inside x + outside x >= 3)
def members : List Nat := (List.range 128).filter admissible
def indicator (p : Bool) : Int := if p then 1 else 0
def injectionWeight (x : Nat) : Int :=
  if inside x == 0 && outside x == 3 then 438
  else if inside x == 1 && outside x == 2 then 188
  else if inside x == 1 && outside x == 3 then 54
  else 0
def coefficient (x : Nat) : Int :=
  ((List.range 7).foldl (fun z i => z +
    (if i < 3 then 192 else 75) * (if bit x i then 1 else -1)) 0) +
  (members.foldl (fun z t => z + injectionWeight t *
    (indicator (x == t) - indicator (x == (7 ||| t)))) 0) +
  (members.foldl (fun z t => z +
    (if inside t == 1 && outside t == 2 then
      16 * (indicator (x == t) + indicator (x == 120) - indicator (x == (t ||| 120)))
     else 0)) 0)
def closureRhs : Int := members.foldl (fun z t => z +
  (if inside t == 1 && outside t == 2 then 16 else 0)) 0
def checked : Bool := members.length == 100 &&
  coefficient 0 == -876 && coefficient 7 == 276 && coefficient 127 == 876 &&
  closureRhs == 288 &&
  members.all (fun t => t == 0 || coefficient t >= 12)
theorem exact_coefficients : checked = true := by decide
theorem frequency_bound (m d : Int)
    (h : 12*m + 240 <= 876*(2*d-m) + 288) : 37*m <= 73*d+2 := by omega
theorem half_bound (m d : Int) (h : 37*m <= 73*d+2) (half : 2*d <= m) :
    m <= 4 := by omega
#print axioms exact_coefficients
#print axioms frequency_bound
#print axioms half_bound
