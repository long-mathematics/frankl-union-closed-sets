import numpy as np
import scipy.sparse as sp
from mosek.fusion import Model, Domain, Expr, Matrix, ObjectiveSense,AccSolutionStatus
import sys, os
from exact import *
def solve(case, system=None, destination=None):
    n,m,T,branch,c,price,cut=case
    D=m//2
    t=D-n; L=m-n-2
    r,A,groups,lin,rhs=system=problem(*case) if system is None else system
    coeff={v:0 for row,b in r.values() for v,w in row}
    keys=list(coeff)
    index={k:i for i,k in enumerate(keys)}
    def matrix(rows):
        i,j,x=[],[],[]
        for a,row in enumerate(rows):
            for v,w in row:
                if w:
                    i.append(a);j.append(index[v]);x.append(float(w))
        mat=sp.coo_matrix((x,(i,j)),shape=(len(rows),len(keys)))
        mat.sum_duplicates()
        return Matrix.sparse(len(rows),len(keys),mat.row,mat.col,mat.data)
    with Model('frankl') as M:
        M.setSolverParam('numThreads',1)
        if os.getenv("LOGS"):M.setLogHandler(sys.stdout)
        x=M.variable(len(keys),Domain.greaterThan(0.0))
        scal=np.array([max([1]+[abs(w) for v,w in terms]) for terms,b in r.values()],dtype=float)
        lines=M.constraint(Expr.mul(matrix([[(v,w/a) for v,w in terms] for a,(terms,b) in zip(scal,r.values())]),x),Domain.lessThan([b/a for a,(terms,b) in zip(scal,r.values())]))
        con=[]
        for ell in range(n//2+1):
            B,G=mixed(n,A,ell,r.masks); h=len(B)
            scale=np.array([gram(n,a,a,a,ell)**.5 for a in B])
            rows=[[(v,w/(scale[i]*scale[j])) for v,w in G[i][j]] for i in range(h) for j in range(h)]
            con.append((M.constraint(Expr.reshape(Expr.mul(matrix(rows),x),h,h),Domain.inPSDCone(h)),scale))
        en=M.variable(len(groups),Domain.unbounded())
        mass=Expr.mul(matrix([[(v,w/L) for v,w in y] for y,f in groups]),x)
        pop=Expr.mul(matrix([f for y,f in groups]),x)
        entropy=M.constraint(Expr.hstack(pop,mass,en),Domain.inPExpCone())
        # - en >= (mass/L) log (mass/(L*pop))
        obj=Expr.sub(Expr.sum(en),Expr.sum(Expr.mul(matrix([[(v,w/(100*L)) for v,w in lin]]),x)))
        M.objective(ObjectiveSense.Maximize,obj)
        M.solve()
        M.acceptedSolutionStatus(AccSolutionStatus.Anything)
        print(case,str(M.getProblemStatus()), 'slack',round(M.dualObjValue()*L+rhs/100,3),flush=True)
        ray=int('PrimalInfeasible' in str(M.getProblemStatus()))
        lam=[max(0,round(float(k)*UNIT*L)) for k in lines.dual()/scal]
        directions=[]
        for z,scale in con:
            h=len(scale)
            g=-z.dual().reshape(h,h)
            eig,vec=np.linalg.eigh((g+g.T)*0.5)
            directions.append([[round(float(v)*UNIT) for v in w/scale*math.sqrt(q*L)] for w,q in zip(vec.T,eig) if q>0])
        v=[] if ray else [max(1,round(-float(w)*WEIGHT)) for w in entropy.dual()[::3]]
        data=lam,directions,v,ray
        margin=replay(case,data,system,verbose=bool(os.getenv("INFO")))
        print('margin',case,round(margin/DEN,6),flush=True)
        if margin>0:
            with gzip.GzipFile(destination if destination is not None else ROOT/('caps' if branch=='cap' else 'frontier' if m>=157 else 'certs')/('-'.join(map(str,case))+'.gz'),'wb',mtime=0) as g:
                g.write(json.dumps([case,data],separators=(',',':')).encode())
            return True
        return False
if __name__=='__main__':
    a=sys.argv[1:]
    solve(tuple([int(i) if j!=3 else i for j,i in enumerate(a)]))
