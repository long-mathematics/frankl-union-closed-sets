#!/usr/bin/env python3
"""Assemble checked g11/section/invariant evidence without raw-proof duplication."""
import hashlib,json,shutil
from pathlib import Path

H=Path(__file__).resolve().parent;ROOT=H.parents[1]
B=H/'portable_checked_reductions';B.mkdir(exist_ok=False)
def copy(src,dest):
    dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dest)
def tree(src,dest):
    for f in src.rglob('*'):
        if f.is_file() and '__pycache__' not in f.parts and f.suffix not in ['.olean','.o']:
            copy(f,dest/f.relative_to(src))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
cases=[]
def case(name,folder):
    r=json.loads((folder/'result.json').read_text())
    assert r['status']=='unsat' and r['proof_independently_checked'] and r['trimmed_proof_independently_checked']
    dest=B/folder.relative_to(H)
    for f in folder.iterdir():
        if f.is_file() and f.name!='proof.drat':copy(f,dest/f.name)
    cases.append({'name':name,'cnf':str((dest/'instance.cnf').relative_to(B)),
                  'proof':str((dest/'trimmed.drat').relative_to(B)),
                  'cnf_sha256':r['cnf_sha256'],'proof_sha256':r['trimmed_sha256']})
names=['g11_22_maximal9_nofactor_1200','g11_23_maximal9_nofactor_900','g11_33_maximal9_nofactor_1200',
       'endpoint_incidence_nofactor','universe_n7_anchor_kissat','universe_n8_anchor_kissat','universe_n9_min4_kissat']
for name in names:case(name,H/name)
coverage=json.loads((H/'maximal9_partition_independent_replay.json').read_text())
assert coverage['all_coverage_checks_passed']
for row in coverage['checked_cases']:case(f'maximal9_assignment_{row["assignment"]:02}',H/row['run'])
for name in ['g11_22_maximal9_deletions_model','g11_23_maximal9_deletions_model','g11_33_maximal9_deletions_model',
             'endpoint_incidence_only_model','incidence_g11_n13_bound55_model',
             'universe_n7_anchor_model','universe_n8_anchor_model','universe_n9_min4_model']:
    tree(H/name,B/name)
for i in range(32):tree(H/'maximal9_search'/f'assignment_{i:02}_model',B/'maximal9_search'/f'assignment_{i:02}_model')
for f in (H/'maximal9_search').glob('*.json'):copy(f,B/'maximal9_search'/f.name)
for f in (H/'maximal9_search').glob('*.py'):copy(f,B/'maximal9_search'/f.name)
for f in H.glob('*.py'):copy(f,B/f.name)
for name in ['STRUCTURAL_PROGRESS.txt','UNDOMINATED_DEFICIT_INVARIANT.txt','SEVEN_POINT_LINEAR_CERTIFICATE.txt',
             'SevenPointArithmetic.lean','UndominatedDeficitArithmetic.lean','lean_certificate_check.log','lean_deficit_check.log']:
    copy(H/name,B/name)
for name in ['small_type_catalog.json','catalog_fibre_bounds.json','catalog_fibre_independent_replay.json',
             'overlap_graph_checks.json','fibre_invariant_checks.json','higher_deletion_clause_audit.json',
             'endpoint_prefixes.json','endpoint_enumeration.json','endpoint_enumeration_independent_replay.json',
             'maximal8_cases.json','maximal9_partition.json','maximal9_partition_independent_replay.json',
             'lean_certificate_check.json','lean_deficit_check.json','seven_point_parametric_bound.json']:
    copy(H/name,B/name)
for name in ['seven_point_size_bound','universe_lp_probe/n7_s3']:
    tree(H/name,B/name)
for name in ['rebuilt_g11_22','rebuilt_g11_33','rebuilt_g11_23_strong','maximal9_rebuilds','small_certificate_rebuilds']:
    for f in (H/name).glob('*.json'):copy(f,B/name/f.name)
for f in ['drat-trim.c','LICENSE','REVISION.txt','README.md']:copy(ROOT/'checker'/f,B/'checker'/f)
deps=B/'mathematical_dependencies'
for src,name in [(ROOT/'research/frankl_invariants_and_exact_searches.tex','previous_research_note.tex'),
                 (ROOT/'runs/local_campaign_20261124/STRUCTURAL_PROGRESS.txt','campaign1_structural_progress.txt'),
                 (ROOT/'runs/local_campaign2_20261124/STRUCTURAL_PROGRESS.txt','campaign2_structural_progress.txt'),
                 (ROOT/'runs/local_campaign2_20261124/SECTION_REDUCTION_AUDIT.txt','section_reduction_audit.txt')]:copy(src,deps/name)
previous=ROOT/'runs/local_campaign2_20261124/section_certificates'
for old in json.loads((previous/'cases.json').read_text()):
    dest=B/'prerequisite_sections'/old['name'];tree(previous/old['name'],dest)
    cases.append({'name':'prerequisite_'+old['name'],'cnf':str((dest/'instance.cnf').relative_to(B)),
                  'proof':str((dest/'proof.drat').relative_to(B)),
                  'cnf_sha256':digest(dest/'instance.cnf'),'proof_sha256':digest(dest/'proof.drat')})
for name in ['graph_filter_independent.py','graph_filter_independent_result.json','rebuild.py','REDUCTION.txt']:
    copy(previous/name,B/'prerequisite_sections'/name)
(B/'cases.json').write_text(json.dumps(cases,indent=2)+'\n')
(B/'README.txt').write_text('''CHECKED G11, SECTION, AND STRUCTURAL REDUCTIONS
24 November 2026 (America/New_York)

This bundle does not claim a proof of Frankl's conjecture. Its complete g11
exclusion is for a globally member-minimum, secondarily support-minimum,
separating, empty-normalized M55,n13 counterexample. The three disjoint
critical-pair cases use >=9 maximal types and >=8 critical points. The
overlap exclusion and the maximal8 boundary proof are in STRUCTURAL_PROGRESS.
The endpoint boundary also has two independent exhaustive enumerations,
with a sharp 255-member minimum, and a separate checked incidence refutation.

The 32 maximal9 incidence cases give a further structural bound >=10 maximal
types for the stated eleven-generator incidence class. The fixed-universe
section certificates concern the isolated 28-member section of the same
minimum-counterexample setup, including its >=8 actual irreducibles and
deletion cuts. They show at least9 active points, and minimum nonempty size3
when there are exactly9 active points. No arbitrary section is claimed to
extend to a full counterexample.

The seven-point exact rational certificate is a separate theorem: normalized
union-closed families on <=7 active points, minimum nonempty size>=3, and
maximum frequency <=half have <=4 members. Its companion invariant is
94*M<=172*D+125. The undominated-deficit invariant is general under member
minimality and is stated separately. Lean checks arithmetic portions only.

Run python3 verify_portable_checked.py --workers 3 to check all file hashes,
compile the unmodified standalone checker, and replay every listed proof.
Only Python and a C compiler are required. Expect substantial checking time.
Each exact CNF is paired with its already checked trimmed proof. Original
raw proofs remain preserved locally; their hashes and check logs are included.
No commercial optimizer or SAT solver is needed for proof replay.

For optional exact linear replay, run replay_size_bound.py, replay_farkas.py,
and derive_parametric_bound.py. The finite endpoint and fibre replays are
replay_endpoint_enumeration.py and verify_catalog_fibres.py. They use only
standard Python. These write refreshed result JSONs, so use a separate copy
if you wish to keep this archive's manifest unchanged. CNF rebuilding needs
the recorded python-sat1.9.dev25 environment. Original source snapshots,
parameters, mappings, commands, and byte-rebuild records are preserved.

The prior six q6/q7 section certificates are included as prerequisites.
The frozen mathematical note relies on the published <=12-point theorem:
https://ipsitransactions.org/journals/papers/tir/2017jan/p9.pdf
This is an internally audited research checkpoint, not external peer review
or a full proof-assistant formalization. UNKNOWN runs remain unresolved and
are preserved in the local campaign; they are not among these certificates.
''')
manifest={str(f.relative_to(B)):digest(f) for f in sorted(B.rglob('*')) if f.is_file()}
(B/'SHA256.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'folder':str(B),'certificates':len(cases),'files':len(manifest),'bytes':sum(f.stat().st_size for f in B.rglob('*') if f.is_file())}))
