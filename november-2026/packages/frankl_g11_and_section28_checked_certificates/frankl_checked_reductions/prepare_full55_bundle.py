#!/usr/bin/env python3
"""Prepare the generator-independent certificate only after both checks pass."""
import hashlib,json,shutil
from pathlib import Path
H=Path(__file__).resolve().parent;ROOT=H.parents[1];run=H/'full55_ordered_cadical_7200'
r=json.loads((run/'result.json').read_text())
assert r.get('proof_independently_checked') and r.get('trimmed_proof_independently_checked'), 'Full55 proof checks are still pending.'
assert json.loads((H/'full55_rebuild/rebuild_verification.json').read_text())['all_exact_byte_rebuilds_passed']
B=H/'portable_full55';B.mkdir(exist_ok=False)
def copy(src,dest):dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dest)
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
def tree(src,dest):
    for p in src.rglob('*'):
        if p.is_file() and '__pycache__' not in p.parts:copy(p,dest/p.relative_to(src))
for p in run.iterdir():
    if p.is_file() and p.name!='proof.drat':copy(p,B/run.name/p.name)
tree(H/'full55_rebuild/sources',B/'full55_rebuild/sources')
copy(H/'full55_rebuild/rebuild_verification.json',B/'full55_rebuild/rebuild_verification.json')
for name in ['rebuild_full55_from_sources.py','verify_portable_checked.py','FULL55_CONDITIONAL_PROOF_AUDIT.txt',
             'UNDOMINATED_DEFICIT_INVARIANT.txt','machine_environment_recheck.json']:
    copy(H/name,B/name)
for name in ['drat-trim.c','LICENSE','REVISION.txt','README.md']:copy(ROOT/'checker'/name,B/'checker'/name)
deps=B/'mathematical_dependencies'
for src,name in [(ROOT/'research/frankl_invariants_and_exact_searches.tex','previous_research_note.tex'),
                 (ROOT/'runs/local_campaign_20261124/STRUCTURAL_PROGRESS.txt','campaign1_structural_progress.txt'),
                 (ROOT/'runs/local_campaign2_20261124/STRUCTURAL_PROGRESS.txt','campaign2_structural_progress.txt'),
                 (ROOT/'runs/local_campaign2_20261124/SECTION_REDUCTION_AUDIT.txt','section_reduction_audit.txt'),
                 (ROOT/'round4/full55_solver/ENCODING.md','frozen_encoding.md'),
                 (ROOT/'round4/full55_solver/AUDIT.md','frozen_audit.md'),
                 (H/'literature/primary_prerequisite_check.txt','primary_prerequisite_check.txt')]:copy(src,deps/name)
tree(H/'full55_sanity_certified',B/'full55_sanity_certified')
for name in ['block_sat.py','verify_blocks.py','sanity.py']:copy(ROOT/'round4/full55_solver'/name,B/'sanity_sources'/name)
cases=[{'name':'full55_generator_independent','cnf':run.name+'/instance.cnf','proof':run.name+'/trimmed.drat',
        'cnf_sha256':r['cnf_sha256'],'proof_sha256':r['trimmed_sha256']}]
previous=ROOT/'runs/local_campaign2_20261124/section_certificates'
for old in json.loads((previous/'cases.json').read_text()):
    dest=B/'prerequisite_sections'/old['name'];tree(previous/old['name'],dest)
    cases.append({'name':'prerequisite_'+old['name'],'cnf':str((dest/'instance.cnf').relative_to(B)),
                  'proof':str((dest/'proof.drat').relative_to(B)),
                  'cnf_sha256':digest(dest/'instance.cnf'),'proof_sha256':digest(dest/'proof.drat')})
for name in ['graph_filter_independent.py','graph_filter_independent_result.json','rebuild.py','REDUCTION.txt']:
    copy(previous/name,B/'prerequisite_sections'/name)
(B/'cases.json').write_text(json.dumps(cases,indent=2)+'\n')
(B/'README.txt').write_text('''GENERATOR-INDEPENDENT FULL55 CERTIFICATE
24 November2026, America/New_York

The listed full55 CNF has a checked refutation. Together with the accompanying
necessary normalizations, this excludes a globally member-minimum, secondarily
support-minimum, separating, empty-normalized counterexample with M55,n13.
The mathematical reduction is internally audited, not externally reviewed or
fully formalized. Frankl's conjecture remains unresolved.

The CNF does not fix the number of generators. It uses the independently
proved lower bound g>=11. All higher generator counts remain represented.
The current campaign's separate g11 exclusion, maximal9 partition, and
9-point section-support bound are NOT premises of this input.

The prior six q6/q7 section certificates are included to justify g>=11.
The frozen general proof M>=4n+3, odd minimum cardinality, and the published
<=12-point theorem imply that the next possible minimum size is57, on13
points. No M55-specific generator or frequency cut is transferred to M57.

Run python3 verify_portable_checked.py --workers 2 to check every file hash,
freshly compile the upstream standalone proof checker, and replay the full55
proof plus its six finite prerequisites. This needs only Python and a C
compiler, with substantial time and memory for the large certificate.
rebuild_full55_from_sources.py optionally reconstructs the exact CNF,
parameters, and mapping from all source stages, using python-sat1.9.dev25.

The archive carries the checked trimmed certificate. The complete raw proof,
its hash, both check logs, solver parameters, exact command, resource log and
all failed or UNKNOWN experiments remain preserved in the local campaign.
The raw proof hash and original verification records accompany the trim.
No floating-point optimizer conclusion is used as an infeasibility proof.
''')
manifest={str(p.relative_to(B)):digest(p) for p in sorted(B.rglob('*')) if p.is_file()}
(B/'SHA256.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'prepared':str(B),'certificate_count':len(cases),'cnf_sha256':r['cnf_sha256']}))
