#!/usr/bin/env python3
"""Generate a Lean kernel check of the exact arithmetic, not the whole reduction."""
import json
from fractions import Fraction
from pathlib import Path
H=Path(__file__).resolve().parent;P=H/'seven_point_size_bound';matrix=json.loads((P/'exact_integer_matrix.json').read_text());cert=json.loads((P/'exact_dual_bound.json').read_text());terms=[]
for i,text in cert['multipliers']:
 weight=10*Fraction(text);assert weight.denominator==1;name=matrix['rows'][i]['name']
 if name in ['empty','top','anchor']:kind='.'+name
 elif name.startswith('half_degree_'):kind='.half '+name.split('_')[-1]
 else:
  _,a,b=name.split('_');kind=f'.join {a} {b}'
 terms.append(f'  ({weight.numerator}, {kind})')
source='''import Std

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
'''+',\n'.join(terms)+'''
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
'''
(H/'SevenPointArithmetic.lean').write_text(source)
