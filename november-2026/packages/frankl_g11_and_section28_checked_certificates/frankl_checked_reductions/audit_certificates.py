#!/usr/bin/env python3
"""Audit saved proof flags/hashes and independently replay every saved SAT family."""
import collections,datetime,hashlib,json
from pathlib import Path
H=Path(__file__).resolve().parent
def digest(path):
 h=hashlib.sha256()
 with path.open('rb') as stream:
  for block in iter(lambda:stream.read(1048576),b''):h.update(block)
 return h.hexdigest()
def family_check(F,freq):
 assert isinstance(F,list) and len(F)==len(set(F)) and F and 0 in F
 assert all(isinstance(A,int) and A>=0 for A in F)
 S=set(F);assert all(A|B in S for A in F for B in F)
 computed=[sum(A>>i&1 for A in F) for i in range(len(freq))];assert computed==freq
 assert max(F).bit_length()<=len(freq)
 return {'members':len(F),'all_ordered_unions_checked':len(F)**2,'frequencies':freq,'strict_frankl_counterexample':max(freq,default=0)*2<len(F) and max(F)>0}
records=[];pending=[]
for path in sorted(H.rglob('result.json')):
 if any(part.startswith('portable_') for part in path.relative_to(H).parts):continue
 r=json.loads(path.read_text());status=r.get('status')
 if status not in ['sat','unsat','unknown','error']:continue
 folder=path.parent;record={'run':str(folder.relative_to(H)),'status':status}
 if status=='unsat':
  if not (r.get('proof_independently_checked') and r.get('trimmed_proof_independently_checked')):
   record['accepted']=False;pending.append(record['run'])
  else:
   for f,key in [('instance.cnf','cnf_sha256'),('proof.drat','proof_sha256'),('trimmed.drat','trimmed_sha256')]:assert digest(folder/f)==r[key],(folder,f)
   for f in ['proof_check.log','trimmed_check.log']:assert 's VERIFIED' in (folder/f).read_text()
   record.update(accepted=True,cnf_sha256=r['cnf_sha256'],trimmed_sha256=r['trimmed_sha256'])
 elif status=='sat':
  model={int(v) for v in (folder/'model.txt').read_text().split() if v not in ['v','0']};assert not any(-v in model for v in model);clauses=0;clause=[]
  for line in (folder/'instance.cnf').open():
   if line.startswith(('c','p')):continue
   for literal in map(int,line.split()):
    if literal:clause.append(literal)
    else:assert any(lit in model for lit in clause);clauses+=1;clause=[]
  assert not clause and clauses==r['cnf_clauses_checked'];assert digest(folder/'instance.cnf')==r['cnf_sha256']
  checks=[];v=r.get('independent_replay',{})
  if v.get('original_family') is not None:checks.append(family_check(v['original_family'],v['original_frequencies']))
  for file in folder.glob('*replay*.json'):
   v=json.loads(file.read_text())
   for family,freq in [('family','frequencies'),('actual_family','frequencies'),('full_family','full_frequencies'),('section_family','section_frequencies')]:
    if family in v:checks.append(family_check(v[family],v[freq]))
  assert checks,folder
  record.update(accepted=True,cnf_clauses_independently_rechecked=clauses,family_checks=checks)
 records.append(record)
report={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'all_completed_certificates_passed_audit':True,'pending_UNSAT_proofs':pending,'status_counts':dict(collections.Counter(r['status'] for r in records)),'accepted_UNSAT_count':sum(r['status']=='unsat' and r['accepted'] for r in records),'SAT_families_replayed':sum(r['status']=='sat' for r in records),'genuine_counterexample_found':any(c['strict_frankl_counterexample'] for r in records for c in r.get('family_checks',[])),'records':records}
(H/'CERTIFICATE_AUDIT.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='records'},indent=2))
