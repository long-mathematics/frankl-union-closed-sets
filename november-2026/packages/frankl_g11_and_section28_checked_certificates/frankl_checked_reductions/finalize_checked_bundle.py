#!/usr/bin/env python3
"""Freeze the completely replayed portable reductions and create a ZIP64 archive."""
import datetime,hashlib,json,shutil,zipfile
from pathlib import Path
H=Path(__file__).resolve().parent;B=H/'portable_checked_reductions'
O=Path('/home/clong/Documents/Codex/2026-11-24/read-agents-md-handoff-txt-research/outputs')
replay=json.loads((B/'portable_replay/REPLAY_RESULT.json').read_text())
assert replay['all_requested_certificates_checked'] and replay['cases_checked']==45
def copy(src,dest):dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dest)
for pattern in ['*.py','*.cpp','*.lean']:
    for p in H.glob(pattern):copy(p,B/p.name)
for name in ['STRUCTURAL_PROGRESS.txt','SEVEN_POINT_SHORT_PROOF.txt','UNDOMINATED_DEFICIT_INVARIANT.txt',
             'small_type_catalog_independent_replay.json','small_type_catalog_replay_input.txt',
             'maximal9_partition_independent_replay.json','seven_point_short_proof_replay.json',
             'lean_short_proof_check.json','lean_short_proof_check.log',
             'machine_environment_recheck.json','LOCAL_COMPUTE_ENVIRONMENT.txt',
             'endpoint_prefixes.txt','endpoint_enumeration_command.json',
             'frozen_hashes_recheck_0122.json','frozen_hashes_recheck_0122.log']:
    copy(H/name,B/name)
copy(H/'seven_point_size_bound/symmetric_exact_certificate.json',B/'seven_point_size_bound/symmetric_exact_certificate.json')
for p in (B/'portable_replay').iterdir():
    if p.suffix in ['.json','.log']:copy(p,B/'recorded_portable_replay'/p.name)
p=B/'README.txt';s=p.read_text();s+='''
ADDITIONAL EXACT STRUCTURE CHECKS
SEVEN_POINT_SHORT_PROOF.txt reduces the sharp seven-point proof to six
symmetric inequality classes and derives37M<=73D+2 for nontrivial families.
verify_seven_point_short_proof.py independently reconstructs all100 numeric
coefficients without reading any solver output. SevenPointShortArithmetic.lean
also checks these coefficients and the arithmetic implication in Lean's
kernel; the set-family reduction is still the accompanying written proof.
check_small_type_catalog_independently.py compiles a separate C++ enumeration
using edge augmentation and all permutations; it recovers all184 graph orbits.
The recorded_portable_replay directory contains a completed fresh upstream
checker replay of all45 listed certificates. New replays write to a separate
portable_replay directory and do not overwrite those recorded logs.
''';p.write_text(s)
def selected():
    return [p for p in sorted(B.rglob('*')) if p.is_file() and
            'portable_replay' not in p.relative_to(B).parts and '__pycache__' not in p.parts and p.name!='SHA256.json']
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1048576),b''):h.update(chunk)
    return h.hexdigest()
manifest={str(p.relative_to(B)):digest(p) for p in selected()}
(B/'SHA256.json').write_text(json.dumps(manifest,indent=2)+'\n')
# Recheck the final manifest after adding the later purely structural evidence.
for name,value in manifest.items():assert digest(B/name)==value,name
archive=O/'frankl_g11_and_section28_checked_certificates.zip';assert not archive.exists()
tmp=archive.with_suffix('.zip.part')
with zipfile.ZipFile(tmp,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6,allowZip64=True) as z:
    for p in selected()+[B/'SHA256.json']:z.write(p,'frankl_checked_reductions/'+str(p.relative_to(B)))
with zipfile.ZipFile(tmp) as z:assert z.testzip() is None
tmp.rename(archive)
r={'utc':datetime.datetime.now(datetime.UTC).isoformat(),'archive':str(archive),'bytes':archive.stat().st_size,
   'sha256':digest(archive),'files':len(manifest)+1,'checked_certificates':45,'zip_crc_test_passed':True,
   'final_source_manifest_rechecked':True,'all_45_fresh_proof_replays_passed':True}
(H/'checked_bundle_result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
