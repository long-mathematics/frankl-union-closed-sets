#!/usr/bin/env python3
"""Small incidence certificate for the new g11 maximal-type inequality."""
import argparse,itertools,json,shutil,subprocess,sys
from pathlib import Path
from pysat.formula import CNF,IDPool
from pysat.card import CardEnc,EncType
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--sanity',action='store_true');a=ap.parse_args()
g,pcount,tcount=(6,3,4) if a.sanity else (11,6,7)
pairs=[x for x in range(1,1<<g) if x.bit_count()==2];triples=[x for x in range(1,1<<g) if x.bit_count()==3];pool=IDPool();cnf=CNF();X={T:pool.id() for T in pairs+triples}
def cardinal(xs,k):cnf.extend(CardEnc.equals(xs,bound=k,vpool=pool,encoding=EncType.seqcounter).clauses)
cardinal([X[T] for T in pairs],pcount);cardinal([X[T] for T in triples],tcount)
for i in range(g):cardinal([x for T,x in X.items() if T&(1<<i)],3)
for P in pairs:cnf.append([-X[P],*[X[T] for T in triples if P&T==P]])
for T in triples:
 ps=[P for P in pairs if P&T==P]
 for P,Q in itertools.combinations(ps,2):cnf.append([-X[T],-X[P],-X[Q]])
if a.sanity:
 chosen=[3,12,48,7,28,49,42]
 for T,x in X.items():cnf.append([x if T in chosen else -x])
else:cnf.append([X[3]]) # Some pair exists; relabel its two indices.
name='maximal7_incidence_sanity' if a.sanity else 'maximal7_incidence';model=H/(name+'_model');out=H/name;model.mkdir(exist_ok=False);cnf.to_file(model/'instance.cnf')
for file,data in [('parameters.json',{'g':g,'pairs':pcount,'triples':tcount,'generator_size':3,'scope':'Necessary incidence census only','argv':sys.argv,'variables':cnf.nv,'clauses':len(cnf.clauses)}),('mapping.json',{'types':X})]:(model/file).write_text(json.dumps(data,indent=2)+'\n')
shutil.copyfile(__file__,model/'source.py')
subprocess.run([sys.executable,str(H/'native_run.py'),'--cnf',str(model/'instance.cnf'),'--parameters',str(model/'parameters.json'),'--mapping',str(model/'mapping.json'),'--out',str(out),'--kind','cnf','--engine','kissat','--seconds','120'],check=True)
r=json.loads((out/'result.json').read_text())
if r['status']=='sat':
 vals={int(x) for x in (out/'model.txt').read_text().split() if x not in ['v','0']};S=[T for T,x in X.items() if x in vals];P=[T for T in S if T.bit_count()==2];T=[U for U in S if U.bit_count()==3]
 assert len(P)==pcount and len(T)==tcount
 assert all(sum(bool(U&(1<<i)) for U in S)==3 for i in range(g))
 assert all(any(A&B==A for B in T) for A in P)
 assert all(sum(A&B==A for A in P)<=1 for B in T)
 F={0};gens=[sum(1<<j for j,U in enumerate(S) if U&(1<<i)) for i in range(g)]
 for G in gens:F|={A|G for A in tuple(F)}
 assert all(A|B in F for A in F for B in F)
 freq=[sum(bool(A&(1<<i)) for A in F) for i in range(len(S))]
 (out/'independent_incidence_replay.json').write_text(json.dumps({'verified':True,'types':S,'generators':gens,'family':sorted(F),'frequencies':freq,'all_ordered_unions_checked':len(F)**2,'counterexample':2*max(freq)<len(F),'scope':'Incidence sanity family only'},indent=2)+'\n')
print(json.dumps(r,indent=2))
