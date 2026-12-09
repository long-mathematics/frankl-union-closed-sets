SECTION HIERARCHY AND STRONGER INVARIANTS
24 November 2026, America/New_York

TWO_POINT_AVOIDING_INVARIANT.txt derives the new exact triple-intersection
witness condition. STRUCTURAL_PROGRESS.txt sections24-25 record a conditional
M57 generator reduction and compression of all avoiding-section conditions
into abundance in proper principal ideals. Full Frankl remains unresolved.
The conditional M57 reduction also needs the previously checked section
certificates, supplied in the separate g11/section certificate archive.

AvoidingPrincipalIdeal.lean proves the finite set-family section identity;
the other Lean files check arithmetic. The complete minimality and full55
reductions are not formally proved here. Recorded Lean version:4.36.0.
No sorry or native_decide is used. The written arguments retain their scope.

Run python3 verify_section_hierarchy_portable.py (Python and C compiler).
It checks hashes,6144 direct count identities, both positive families with
all unions and actual principal ideals, and the negative CNF proof using a
freshly compiled independent checker. The negative incidence fixture is
deliberately nonclosed and is not a Frankl counterexample.
Optional: run lean AvoidingPrincipalIdeal.lean and the other Lean files.
The CNF cut source uses python-sat1.9.dev25; replay needs no SAT solver.
