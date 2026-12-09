#!/usr/bin/env python3
"""Continuous section relaxation; accept infeasibility only by exact Farkas replay."""
import hashlib,json,itertools,sys,time
from fractions import Fraction
from pathlib import Path
import gurobipy as gp
H=Path(__file__).resolve().parent;root=H/'universe_lp_probe';root.mkdir(exist_ok=False)
reports=[]
for n,s in [(7,3),(8,3),(9,4)]:
 start=time.monotonic();out=root/f'n{n}_s{s}';out.mkdir();sets=[0]+[A for A in range(1,1<<n) if A.bit_count()>=s];index={A:i for i,A in enumerate(sets)};rows=[]
 def row(coeff,sense,rhs,name):rows.append({'coeff':coeff,'sense':sense,'rhs':rhs,'name':name})
 row([[i,1] for i in range(len(sets))],'=',28,'members')
 for A,name in [(0,'empty'),((1<<n)-1,'top'),((1<<s)-1,'anchor')]:row([[index[A],1]],'=',1,name)
 for v in range(n):row([[i,1] for i,A in enumerate(sets) if A>>v&1],'<',14,f'degree_{v}')
 lower=max(0,26*s+26-13*n)
 if lower:row([[i,1] for i,A in enumerate(sets) if A.bit_count()==s],'>',lower,'minimum_layer')
 for i,A in enumerate(sets):
  for j in range(i+1,len(sets)):
   B=sets[j];C=A|B
   if C!=A and C!=B:row([[i,1],[j,1],[index[C],-1]],'<',1,f'union_{A}_{B}')
 model=gp.Model();model.Params.LogFile=str(out/'solver.log');model.Params.Threads=2;model.Params.TimeLimit=120;model.Params.Method=1;model.Params.InfUnbdInfo=1;model.Params.DualReductions=0
 x=model.addVars(len(sets),lb=0,ub=1,vtype=gp.GRB.CONTINUOUS,name='x');cons=[]
 for r in rows:
  expr=gp.quicksum(a*x[i] for i,a in r['coeff'])
  cons.append(model.addConstr(expr<=r['rhs'] if r['sense']=='<' else expr>=r['rhs'] if r['sense']=='>' else expr==r['rhs'],name=r['name']))
 model.setObjective(0);model.update();model.write(str(out/'model.lp'));model.write(str(out/'model.mps'))
 (out/'exact_integer_matrix.json').write_text(json.dumps({'sets':sets,'lower_bounds':[0]*len(sets),'upper_bounds':[1]*len(sets),'rows':rows},separators=(',',':'))+'\n')
 model.optimize();report={'n':n,'minimum_size':s,'solver':'Gurobi '+'.'.join(map(str,gp.gurobi.version())),'gurobi_status':model.Status,'continuous_relaxation':True,'exact_infeasibility_verified':False,'seconds':time.monotonic()-start}
 if model.Status==gp.GRB.INFEASIBLE:
  dual=[c.FarkasDual for c in cons];(out/'floating_farkas.json').write_text(json.dumps(dual)+'\n')
  for denominator in [1000,1000000,1000000000]:
   y=[Fraction(str(v)).limit_denominator(denominator) for v in dual];a=[Fraction(0)]*len(sets);beta=Fraction(0);signs=True
   for r,v in zip(rows,y):
    if (r['sense']=='<' and v<0) or (r['sense']=='>' and v>0):signs=False
    beta+=v*r['rhs']
    for j,c in r['coeff']:a[j]+=v*c
   minimum=sum(min(Fraction(0),v) for v in a);gap=minimum-beta
   if signs and gap>0:
    certificate={'multipliers':[[i,str(v)] for i,v in enumerate(y) if v],'combined_rhs':str(beta),'minimum_over_box':str(minimum),'positive_gap':str(gap),'argument':'The signed constraint sum gives a.x<=beta, while bounds 0<=x<=1 give a.x>=sum(min(0,a_j))>beta.'}
    (out/'exact_farkas_certificate.json').write_text(json.dumps(certificate,indent=2)+'\n');report['exact_infeasibility_verified']=True;report['exact_gap']=str(gap);break
 elif model.SolCount:
  model.write(str(out/'continuous_solution.sol'));report['note']='Feasible continuous relaxation; not a family or a SAT witness.'
 (out/'result.json').write_text(json.dumps(report,indent=2)+'\n');reports.append(report)
(root/'summary.json').write_text(json.dumps(reports,indent=2)+'\n');print(json.dumps(reports,indent=2))
