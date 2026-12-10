# Why the order of entropy matters for independent unions

For $0<\alpha<\infty$, $\alpha\ne1$, let
```math
H_\alpha(X)=\frac{1}{1-\alpha}\log\sum_A\Pr(X=A)^\alpha.
```
At order $\infty$ use minus the logarithm of the largest atom.

**Proposition.** Fix any $\varepsilon>0$, integer $k\ge2$, and order $0<\alpha\le\infty$ other than one. There are random sets $X$ with full support on Boolean cubes of increasing dimension such that every coordinate has the same marginal probability, at most $\varepsilon$, and independent copies satisfy
```math
H_\alpha(X)\longrightarrow\infty,\qquad
H_\alpha(X_1\cup\cdots\cup X_k)=O(1).
```
For $0<\alpha<1$, the same examples also satisfy
```math
\sup_{\text{couplings of }k\text{ copies}}H_\alpha(X_1\cup\cdots\cup X_k)
\le H_\alpha(X)+\frac{\alpha}{1-\alpha}\log k+o(1).
```
Consequently no fixed multiplicative growth factor greater than one is available in this latter case even with optimal dependence.

**Proof.** Choose an even integer $G\ge4$ with $2/G<\varepsilon$. Split the ground set into $G$ disjoint blocks of $n$ bits each and let $n$ tend to infinity.

**Orders above one.** Pair the blocks. With probability $1-1/G$, select a uniformly random block, include that whole block, and add an independent uniform subset of its partner. With probability $1/G$ choose a uniform subset of the entire ground set. All marginals are at most $2/G$, and the maximum atom is at most $2/(G2^n)+2^{-Gn}/G$ because each set formed by the first rule has at most two representations. Thus even the min-entropy tends to infinity. For independent copies, insist on the first rule every time and prescribe the selected block to be the first block for the first sample and its partner for all the rest. The union is then the same fixed pair of full blocks. Its mass is at least $c=((1-1/G)/G)^k$. This bounds the union entropy by $\alpha\log(1/c)/(\alpha-1)$ for finite orders above one and by $\log(1/c)$ at infinity.

**Orders below one.** Set
```math
\delta=2^{-(1-\alpha)(G-1/2)n/\alpha}.
```
With probability $1-\delta$ take one uniformly chosen whole block and with probability $\delta$ take a uniform subset of the full ground set. Every marginal is $(1-\delta)/G+\delta/2<\varepsilon$ for large $n$. The rare component alone gives
```math
\sum_A \Pr(X=A)^\alpha \ge \delta^\alpha 2^{Gn(1-\alpha)}
=2^{n(1-\alpha)/2}.
```
The input entropy is therefore at least $n\log 2/2$.

A subprobability of mass $u$ on at most $M$ points contributes at most $u^\alpha M^{1-\alpha}$ to the power sum, by concavity. Power sums are subadditive since $(v+w)^\alpha\le v^\alpha+w^\alpha$. For independent samples, split the output distribution according to how many times the rare rule is used. Zero uses give at most $G^k$ possible unions. Between one and $k-1$ uses give mass at most $k\delta$ and at most $G2^{(G-1)n}$ possible unions, since the output contains a whole block. All $k$ uses give mass $\delta^k$ on at most $2^{Gn}$ points. Thus the output power sum is bounded by
```math
G^{k(1-\alpha)}+(k\delta)^\alpha(G2^{(G-1)n})^{1-\alpha}
+\delta^{k\alpha}2^{Gn(1-\alpha)}.
```
The last two terms tend to zero. This proves the uniform bound on the output entropy.

For an arbitrary coupling, all inputs equal whole blocks except on an event of probability at most $k\delta$. The output power sum is at most
```math
G^{k(1-\alpha)}+(k\delta)^\alpha 2^{Gn(1-\alpha)}
\le G^{k(1-\alpha)}+k^\alpha\exp((1-\alpha)H_\alpha(X)).
```
Taking logarithms proves the coupling bound.

**Scope.** These examples concern general input laws. The supporting cube is union-closed and the examples have nonuniform weights. The result leaves open approaches exploiting the uniform distribution on a specific union-closed family, a restricted system of tilted laws, or an entropy order that varies with dimension. At order zero, independent unions on a fully supported cube preserve the support exactly.
