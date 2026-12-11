# Directed separation at cube density one third

Let a hypothetical strict counterexample have density $p=k/N\ge1/3$ on its nonempty union, where $N=2^n$. In fact $p>1/3$ by integrality. For each $i$, put $D_i=k-2d_i>0$ and $M=N/4$. For distinct coordinates $i,j$ let $z=|\{X\in\mathcal F:i\notin X, j\in X\}|$, and write $R=\sum_{l\notin\{i,j\}}D_l$. Then the following necessary conditions hold:
$$
 14z>M F(z/M)+D_i+2R,\qquad 8z>D_i+2R,\qquad z>N/384.
$$
Here $F$ is the normalized Harper influence profile. Consequently the columns of any counterexample at this density form an antichain, and every ordered pair has a positive density of separating rows. The proof applies directly to the original family without compression or ground minimality.

**Deficit bound.** By the known half-density theorem take $p<1/2$, and write $h=1-2p\in(0,1/3)$. Let $v_l=2D_l/N$ and $B=\sum_l v_l$. Karpas's shadow bound gives $I+B\le2$ since all directions are strictly rare. Parseval, with every Fourier level beyond the first weighted at least twice in the influence, gives $\sum_l v_l(1-v_l)\le2h^2$. Also $v_l\le1-h$ since $D_l\le k$. Thus $B\le2h$ and $B(1-B)\le2h^2$. Throughout $[h,2h]$ the concave function $x(1-x)$ exceeds $2h^2$ by checking both endpoints. Hence $B<h$ and $\sum_lD_l<(N-2k)/2<k/2$. This is the Karpas–Parseval deficit argument, also used in [the public density-frequency result](https://www.gokhanmergen.com/agentic-information-theory/problems/union-closed-sets-conjecture.html). [Karpas](https://arxiv.org/abs/1708.01434)

**Slice bound.** Let $a,b,c,d$ be the $00,01,10,11$ slice sizes divided by $M$, so $b=z/M$. Write $A=a+b,C=c+d$, and $\Delta=A-C=D_i/M>0$. Then $A+C=4p>4/3$ and $A,C\le1$ because $A=2p+v_i<2p+h=1$, while $C<A$. The upper edges from the two distinguished directions, divided by $M$, are at least
$$
 e_*=(a-b)_++(a-c)_++(b-d)_++(c-d)_+\ge2a-b-\min(c,d).
$$
In these units their contribution to $I+B$ is their upward edge count divided by $M$, by the directional sign. The tail influences are the means of the four slice influences. Thus
$$
 4(I+B)\ \ge\ 4e_*+F(a)+F(b)+F(c)+F(d)+2R/M.
$$
For $x+y\le1$, Hart's inequality $E(xM+yM)\ge E(xM)+E(yM)+M\min(x,y)$ gives $F(x)+F(y)\ge F(x+y)+4\min(x,y)$, where $E(t)=\sum_{s<t}\operatorname{popcount}(s)$. Applying it to the last two terms yields a lower bound of $8A-12b+F(A-b)+F(b)+F(C)+2R/M$. [Hart's digit-sum lemma, as used by Ellis and Leader](https://arxiv.org/abs/1609.04270)

**Scalar comparison.** The function $t(x)=\min(2x,4(1-x))$ is a lower bound on $F(x)$ on $[0,1]$. Up to one half use the first binary distance term. From one half to two thirds use $F(1-x)+2(1-x)\ge2$, and above two thirds use $F(1-x)\ge4(1-x)$. Both profile bounds follow from the binary recursion in the [density paper](../frankl_density.tex). Write $u=1-A<v=1-C$ so $u+v<2/3$ and $u<1/3$. Then $t(A)=4u$. If $v\le1/3$, $t(C)=4v$ and $t(A)+t(C)-8u=4\Delta>\Delta$. Otherwise $t(C)=2(1-v)$ and $t(A)+t(C)-8u=3(A+C)-4+\Delta>\Delta$. This proves $8A+t(A)+t(C)>8+\Delta$.

Because $t(A-b)\ge t(A)-2b$, the slice bound now implies $8\ge4(I+B)>8+\Delta+F(b)-14b+2R/M$, proving the first inequality. Alternatively, if $a\ge b$, apply Hart to $F(a)+F(b)$ to get $F(A)+4b$, hence $4(I+B)>8+\Delta-8b+2R/M$. If $a<b$, then $b>A/2>k/(4M)$, so $8z>2k>D_i+2R$ by the deficit bound. Finally, for $b\le1/96$ the first five binary recursions give $F(b)=10b+F(32b)/32\ge14b$ since $32b\le1/3$. This contradicts the first inequality. The case $b=0$ is included.

**Minor obstruction.** In a minimum-ground counterexample at this density, deleting rows containing $i$ leaves a denser union-closed family on a smaller ground. Its abundant point $j$ must have signed pair Walsh sum $s_{ij}\le-D_j$. An equality restriction $x_i=x_j$, followed by identification, has density $(k+s_{ij})/N$. Whenever this reaches one third, its tied coordinate remains rare because its deficit is $(D_i+D_j)/2$. Some exterior $l$ then satisfies $s_{ijl}\le-D_l$. Here $s_S=\sum_{X\in\mathcal F}(-1)^{|X\cap S|}$. These statements require that the minor has nonempty support, automatic for $n\ge4$ at this density. Any redundant exterior coordinates may be subsequently removed, which only increases the density.

The example in [the omission construction](omission.py) shows why abundance cannot in general be transferred from an omission minor to its parent. It is a union-closed family of density $350111/1048576$ strictly between $1/3$ and $17/48$, with all co-atoms present and minimum nonempty rank three. Its two rare points each become strictly abundant after the other is omitted. Take the direct product of the listed five-cube and four-cube families with a full eleven-cube. Retain the empty row and remove the rows of ranks one and two. This preserves union closure because a union containing a retained nonempty row has rank at least three. Every column pair is incomparable. Other points in the family are abundant.

**Replay.** The integer program [separation.cpp](separation.cpp) tests both scalar comparisons on every admissible four-cell histogram for tail cubes of sizes 4 through 128; it also tests strict exclusion below the separating threshold. The Python binomial count independently checks the omission example. See the [observed replay](separation.txt) and the [status of the general threshold](README.md).
