# A separate extension of the final triangular comparison

Write $F$ for the edge-isoperimetric profile in the influence normalization of the [density manuscript](../frankl_density.tex).

For $1/3\le a\le2/3$ and $0\le b\le1-a$,
$$
\Phi(a,b)=F(a)+F(b)+8(a-1/3-b)_+-4a\ge0. \tag{1}
$$

The case $b\ge a-1/3$ is the triangular comparison in the last section of the density manuscript. In the rest write $z=a-1/3-b>0$; hence $b<1/3$.

1. For $a\le1/2$ we have $b\le1/6$. Thus $\Phi\ge F(a)+4a-8/3-2b\ge F(a)+2a-2\ge0$.
2. For $1/2\le a\le7/12$ and $b\le1/6$, the bound $F(b)\ge6b$ gives $\Phi\ge F(a)+4a-8/3-2b\ge1+2-8/3-1/3=0$. If $b\ge1/6$, use $F(b)\ge1$ and $F(a)=1+F(4a-2)/4\ge1+4a-2=4a-1$ since $4a-2\in[0,1/3]$.
3. For $7/12\le a\le2/3$ and $b\le1/4$, use $F(b)\ge4b$ to get $\Phi\ge F(a)+4a-11/3$. Put $t=4a-2\in[1/3,2/3]$. We need $F(t)\ge8/3-4t$. This follows from $F(t)\ge2-2t$ for $t\le1/2$ and $F(t)\ge1$ for $t\ge1/2$.
4. The remaining region has $7/12\le a\le2/3$, $1/4\le b\le1/3$. Put $u=4a-2$, $v=4b-1$. Then $u\in[1/3,2/3]$, $v\ge0$ and $v\le1-u$ because $a+b\le1$. We have $u-1/3-v=4z$. The binary recursion gives $F(a)=1+F(u)/4$ and $F(b)=1+F(v)/4$. Therefore $\Phi(a,b)=\Phi(u,v)/4$. Either iteration reaches a proved case or the initial value is zero since $\Phi$ is bounded.
