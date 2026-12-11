# Reserving a leaf in the entropy argument

Let a normalized minimum counterexample have $m$ odd, $n$ distinct nonzero columns, $L=m-n-2$ residual rows, $k=(m-1)/2-n$ and $q=L-k$. Take independent uniform residual rows $X,X'$ and set $Z=X\cup X'$. Let $d_i$ count residual rows containing point $i$, and write $F_a$ for the number of residual rows of size $a$. The earlier entropy proof gives an integer lower bound $E(n,L)$ for $L^2H(Z)$, represented at scale $10^{16}$. For $n=18$, $m=145$ and any column order with at least one nontrivial star, the refinement proved below gives, in natural-log units,

$$
L^2H(Z)\ \ge\ E(n,L)/10^{16}
+4.48\left(nk-\sum_a aF_a\right)+451.
$$

The degree term holds for the antichain order as well. The conic input conservatively uses 445 for the constant. The checker evaluates the bounds afresh using integer arithmetic and directed bounds on logarithms. [Integer calculation](entropy_gain.py) · [Original entropy and projection lemmas](../../../rank-entropy/rank.tex) · [Original checker](../../../rank-entropy/verify.py)

## The degree term in any reveal order

Write $H_i=H(X_i\mid X_{<i})$ in a chosen order. Let $p$ denote the conditional absence probability given an input history. The scalar entropy inequality applied to two independent histories contributes at least $\varphi\,\mathbb E[p] H_i$ to the entropy of the union bit, before the separate correction for deterministic absences, where $\varphi=(1+\sqrt5)/2$. Independence lets the scalar main term factor; $\mathbb E[p]=(L-d_i)/L$. The earlier main term uses $q/L$. The additional contribution to $L^2H(Z)$ is at least $\varphi L(k-d_i)H_i$.

Let $e_i$ be the number of residual pairs differing only at $i$. Conditioning on all other coordinates leaves two equiprobable rows exactly for the $e_i$ doubleton fibers, so
$$
H_i\ge H(X_i\mid X_{-i})=\frac{2e_i}{L}\log2\ge\frac{4\log2}{L}.
$$
Here $e_i\ge2$ and $d_i\le k$ are the existing projection and degree bounds. Since $4\varphi\log2>4.48$, summing gives the degree term in the display. The deterministic-absence correction remains available because this improvement occurs in the scalar main term. [Two residual edges and the scalar entropy bound](../../../rank-entropy/rank.tex)

## Reserving one coordinate

Choose a leaf in a nontrivial star. Keep it until the end of the reverse greedy coordinate deletions, so it is the first bit revealed. At a deletion with $s$ remaining coordinates, choose a minimum-edge coordinate among the $s-1$ free choices. If $L-j$ distinct projected rows remain, the available number of edges is at most $V(L-j)$, so the selected coordinate has at most $\lfloor V(L-j)/(s-1)\rfloor$ edges. The previous selected free coordinate had minimum edge count among all then-free coordinates. Under the next projection, each projected edge has at most two preimages, giving the original half-previous lower bound while there are still free coordinates. All original cumulative identification, dimension and edge constraints remain valid. At $s=1$ at most two projected rows remain, so $j\ge L-2\ge q$ and the correction has already reached its stopping condition. Using the revised denominator in the recursion yields a possibly weaker base $E_{\rm lock}(n,L)$. The reserved first reveal contributes zero to this recursion past its stopping point. [Original recurrence](../../../rank-entropy/verify.py) · [Reserved-coordinate recurrence](entropy_gain.py)

For the reserved leaf, write $d=d_i$ and $p=1-d/L$. Two residual edges give $d\ge2$. The five-edge and compression argument gives $d\le k-4$. Since there are no earlier bits, the entropy of its union bit is exactly $h(p^2)$ and its input entropy is $h(d/L)$. With $P=1.6180339$, the rounded-down scalar constant actually used in the base, the improvement over that base **after accounting for the degree term already charged on the leaf** is at least
$$
L^2 h(p^2)-PqLh(d/L)-4.48(k-d).
$$
Take its minimum over the integer values $2\le d\le k-4$, then add $(E_{\rm lock}-E)/10^{16}$. The checker computes the first entropy downward and the subtracted input entropy upward. For $n=18$, $m=145$, the minimum minus the cost of reserving the leaf exceeds 451. The same proof applies with the parameters supported by the checker. A single model combining several orders may multiply the constant by the sum of the selectors of the orders having a leaf. [Degree bound for nonmaximal points](../../../rank-entropy/rank.tex) · [Selector-weighted Gram construction](../../universal143/zero18/conditional-gram.md)
