import Std

/- Only the exact arithmetic certificate and its final integer implication
are formalized here. The set-family reduction is documented separately. -/
set_option maxRecDepth 100000
set_option maxHeartbeats 10000000

inductive Row where
  | empty | top | anchor
  | half (v : Nat)
  | join (a b : Nat)
deriving Repr

def hasBit (a i : Nat) : Bool := (a / 2^i) % 2 == 1
def size (a : Nat) : Nat := ((List.range 7).filter (hasBit a)).length
def allowed (a : Nat) : Bool := a < 128 && (a == 0 || size a >= 3)
def sets : List Nat := (List.range 128).filter allowed
def coefficient (r : Row) (a : Nat) : Int :=
  match r with
  | .empty => if a == 0 then 1 else 0
  | .top => if a == 127 then 1 else 0
  | .anchor => if a == 7 then 1 else 0
  | .half v => if hasBit a v then 1 else -1
  | .join b c => (if a == b then 1 else 0) +
                  (if a == c then 1 else 0) -
                  (if a == (b ||| c) then 1 else 0)
def rhs (r : Row) : Int := match r with
  | .half _ => 0
  | _ => 1
def valid (r : Row) : Bool := match r with
  | .empty | .top | .anchor => true
  | .half v => v < 7
  | .join a b => allowed a && allowed b && a != b &&
                  (a ||| b) != a && (a ||| b) != b
def signValid (w : Int) (r : Row) : Bool := match r with
  | .empty | .top | .anchor => true
  | _ => w >= 0

def certificate : List (Int × Row) := [
  (-720, .top),
  (-5226, .anchor),
  (171, .half 0),
  (181, .half 1),
  (128, .half 2),
  (61, .half 3),
  (59, .half 4),
  (69, .half 5),
  (61, .half 6),
  (20, .join 7 13),
  (24, .join 7 21),
  (4, .join 7 22),
  (158, .join 7 25),
  (58, .join 7 26),
  (244, .join 7 28),
  (4, .join 7 37),
  (138, .join 7 41),
  (118, .join 7 42),
  (224, .join 7 44),
  (142, .join 7 49),
  (122, .join 7 50),
  (212, .join 7 52),
  (362, .join 7 56),
  (20, .join 7 57),
  (110, .join 7 58),
  (106, .join 7 60),
  (20, .join 7 69),
  (90, .join 7 73),
  (134, .join 7 74),
  (240, .join 7 76),
  (120, .join 7 81),
  (96, .join 7 82),
  (244, .join 7 84),
  (378, .join 7 88),
  (36, .join 7 89),
  (16, .join 7 90),
  (122, .join 7 92),
  (138, .join 7 97),
  (118, .join 7 98),
  (224, .join 7 100),
  (358, .join 7 104),
  (16, .join 7 105),
  (102, .join 7 108),
  (362, .join 7 112),
  (20, .join 7 113),
  (106, .join 7 116),
  (80, .join 26 120),
  (16, .join 52 120),
  (64, .join 73 120),
  (38, .join 81 120),
  (42, .join 82 120)
]
def combined (a : Nat) : Int :=
  certificate.foldl (fun s p => s + p.1 * coefficient p.2 a) 0
def combinedRhs : Int :=
  certificate.foldl (fun s p => s + p.1 * rhs p.2) 0
def boxCorrection : Int :=
  sets.foldl (fun s a => s + max 0 (10 - combined a)) 0
def check : Bool := sets.length == 100 &&
  certificate.all (fun p => valid p.2 && signValid p.1 p.2) &&
  combinedRhs == -700 && boxCorrection == 740

-- `decide` is kernel reduction; no native_decide, external oracle or sorry.
theorem certificate_arithmetic_checked : check = true := by decide

-- The set inequalities yield hrow and the unit-box bounds yield hbox.
theorem size_bound_bridge (m total : Int)
    (hrow : total ≤ -700) (hbox : 10*m - total ≤ 740) : m ≤ 4 := by
  omega

#print axioms certificate_arithmetic_checked
#print axioms size_bound_bridge
