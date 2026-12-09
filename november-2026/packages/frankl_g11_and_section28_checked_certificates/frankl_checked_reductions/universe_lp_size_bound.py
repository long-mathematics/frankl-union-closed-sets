#!/usr/bin/env python3
"""Exact-checkable global member-count bound on seven active points."""
import json,time
from fractions import Fraction
from pathlib import Path
import gurobipy as gp
H=Path(__file__).resolve().parent;out=H/'seven_point_size_bound';out.mkdir(exist_ok=False);sets=[0]+[A for A in range(1,128) if A.bit_count()>=3];index={A:i for i,A in enumerate(sets)};rows=[]
def row(coeff,sense,rhs,name):rows.append({'coeff':coeff,'sense':sense,'rhs':rhs,'name':name})
for A,name in [(0,'empty'),(127,'top'),(7,'anchor')]:row([[index[A],1]],'=',1,name)
for v in range(7):row([[i,1 if A>>v&1 else -1] for i,A in enumerate(sets)],'<',0,f'half_degree_{v}')
for i,A in enumerate(sets):
 for j in range(i+1,len(sets)):
  B=sets[j];C=A|B
  if C not in [A,B]:row([[i,1],[j,1],[index[C],-1]],'<',1,f'union_{A}_{B}')
m=gp.Model();m.Params.LogFile=str(out/'solver.log');m.Params.Method=1;m.Params.Threads=2;m.Params.TimeLimit=120
x=m.addVars(len(sets),lb=0,ub=1,name='x');constraints=[]
for r in rows:
 e=gp.quicksum(a*x[i] for i,a in r['coeff']);constraints.append(m.addConstr(e<=r['rhs'] if r['sense']=='<' else e==r['rhs'],name=r['name']))
m.setObjective(gp.quicksum(x.values()),gp.GRB.MAXIMIZE);m.update();m.write(str(out/'model.lp'));m.write(str(out/'model.mps'))
(out/'exact_integer_matrix.json').write_text(json.dumps({'sets':sets,'rows':rows,'lower_bounds':[0]*len(sets),'upper_bounds':[1]*len(sets),'objective':[1]*len(sets)},separators=(',',':'))+'\n');m.optimize()
result={'gurobi_status':m.Status,'exact_bound_verified':False}
if m.Status==gp.GRB.OPTIMAL:
 m.write(str(out/'continuous_solution.sol'));duals=[c.Pi for c in constraints];(out/'floating_dual.json').write_text(json.dumps(duals)+'\n');result['floating_objective']=m.ObjVal
 best=None
 for denominator in [1000,1000000,1000000000]:
  ys=[Fraction(str(v)).limit_denominator(denominator) for v in duals];a=[Fraction(0)]*len(sets);beta=Fraction(0);signs=True
  for r,y in zip(rows,ys):
   if r['sense']=='<' and y<0:signs=False
   beta+=y*r['rhs']
   for j,c in r['coeff']:a[j]+=y*c
  slack=sum(max(Fraction(0),1-c) for c in a);bound=beta+slack
  if signs and (best is None or bound<best['bound']):best={'bound':bound,'dual_sum_rhs':str(beta),'box_correction':str(slack),'multipliers':[[i,str(y)] for i,y in enumerate(ys) if y]}
 assert best is not None
 best['bound']=str(best['bound']);(out/'exact_dual_bound.json').write_text(json.dumps(best,indent=2)+'\n');result.update(exact_bound_verified=True,exact_member_bound=best['bound'])
(out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
