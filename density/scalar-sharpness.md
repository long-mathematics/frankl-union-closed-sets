# Sharpness of the final density comparison

In Section 4 of the [density proof](frankl_density.tex) write $F$ for twice the Takagi function and $g(x)=2x+F(x)$. The argument uses $d-c\le1/8$ and $(c+d)/2\ge17/48$ to obtain $g(c)+g(d)\ge4$. Dyadic examples show that the latter density threshold is sharp for this scalar implication.

For odd $k\ge3$ set $c_k=2^{-k}\lfloor 2^k(7/24)\rfloor$ and $d_k=c_k+1/8$. Then
$$
\frac{c_k+d_k}{2}=\frac{17}{48}-\frac{1}{3\cdot 2^k},
\qquad
g(c_k)+g(d_k)=4-4\cdot2^{-k}.
$$
At $k=3$ the pair is $(1/4,3/8)$. The binary expansions of the limiting pair $(7/24,5/12)$ have prefixes 010 and 011, followed in both cases by the repeating block 01. Hence $c_{k+2}=c_k+2^{-k-2}$, and likewise for $d_k$. The first $k$ terms of $F(x)=\sum_{j\ge0}2^{1-j}\operatorname{dist}(2^jx,\mathbb Z)$ are linear in each of the two dyadic cells. Their slopes sum to zero: the prefixes have respectively one more zero than one and one more one than zero. The remaining tail contributes $2^{-k}F(1/4)=2^{-k}$ to the increment at each endpoint. The linear term $2c+2d$ adds another $2^{-k}$. Thus the sum increases by $3\cdot2^{-k}$, proving the formula by induction.

These pairs are parameters of the boundary estimate. Whether they arise from a union-closed family is a separate question.
