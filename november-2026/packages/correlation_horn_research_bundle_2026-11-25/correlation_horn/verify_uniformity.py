#!/usr/bin/env python3
"""Exact rational arithmetic for the determinant/biased-measure obstruction."""
import json
from fractions import Fraction as Q

def det(matrix):
    a=[list(map(Q,row)) for row in matrix];answer=Q(1)
    for i in range(len(a)):
        j=next((j for j in range(i,len(a)) if a[j][i]),None)
        if j is None:return Q(0)
        if j!=i:a[i],a[j]=a[j],a[i];answer=-answer
        pivot=a[i][i];answer*=pivot
        for j in range(i+1,len(a)):
            t=a[j][i]/pivot
            for k in range(i,len(a)):a[j][k]-=t*a[i][k]
    return answer

F=[0,1,2,3];Z=[[int(a&c==a) for a in F] for c in F]
w=[Q(36,25),Q(24,25),Q(24,25),Q(16,25)]
G=[[sum(w[a]*Z[i][a]*Z[j][a] for a in F) for j in F] for i in F]
assert det(Z)==1 and sum(w)==4 and det(G)==Q(331776,390625)<1
assert all(sum(w[a] for a in F if a>>i&1)/sum(w)==Q(2,5) for i in range(2))
print(json.dumps({'passed':True,'weighted_gram_determinant':str(det(G)),
 'marginals':['2/5','2/5'],'uniform_counterexample':False}))
