# A Dirichlet problem on the join graph

A coordinate occurring in fewer than half the rows imposes a dimension-independent contraction on every boundary signal. The estimate also bounds the resistance between a single omitted row and the wired set of containing rows. The Boolean square shows why the contraction test alone cannot prove the conjecture. A different ten-row example defeats even an optimally weighted partner in a natural current-distribution test.

## Which network

Write $A\vee B=A\cup B$ for rows of a finite union-closed family $F$. For every ordered pair $(A,B)$ with $A\ne A\vee B$, add an undirected edge of conductance one between $A$ and $A\vee B$. Keep parallel edges. Every row connects to the top, so the network is connected. Write $L_F$ for its unnormalized Laplacian. Its energy is

$$
v^T L_F v=\sum_{A,B\in F}(v(A)-v(A\vee B))^2.
$$

The repository already studies the multiplicities of unions. Here each ordered pair retains its first row as an endpoint. The electrical interpretation uses the Dirichlet problem on a finite reversible network. Independent unions also occur in Gilmer's entropy argument. [Earlier union-count work](../../../density/frankl_determinants_and_union_roots.md) · [Doyle and Snell, *Random Walks and Electric Networks*](https://arxiv.org/abs/math/0001057) · [Gilmer, *A constant lower bound for the union-closed sets conjecture*](https://arxiv.org/abs/2211.09055)

## The grounded Laplacian

Let $I=\{A\in F:A\subseteq M\}$ be a nonempty proper principal ideal, with $M\in F$, $k=|I|$, $E=F\setminus I$, $d=|E|$. These include the rows omitting a given active coordinate $i$, whenever at least one row omits it. Their union is $M$.

An edge with both endpoints in $I$ has its partner $B$ in $I$, since $B\subseteq A\vee B$. Every crossing edge starts from an $A\in I$ with a partner $B\in E$. Each such $A$ has precisely $d$ crossing edges, counting multiplicity. Thus the principal block of the full Laplacian is

$$
(L_F)_{II}=L_I+d\,\mathrm{Id}.
$$

For boundary data $f$ on $E$, define $g(A)=d^{-1}\sum_{B\in E}f(A\vee B)$. Let $h(A)$ be the expected value of $f$ at first hit of $E$ for the conductance walk. Its harmonic equations give

$$
h=d(L_I+d\,\mathrm{Id})^{-1}g,\qquad
\sum_{A\in I}h(A)=\sum_{A\in I}g(A).
$$

For the continuous-time walk with rate one along each edge, the hitting time of $E$ from any omitted row has exponential rate $d$. Indeed the killed semigroup is $e^{-dt}e^{-tL_I}$ and the second factor preserves the constant vector.

## Gap, contraction and effective capacity

For any union-closed family of $k\ge2$ rows, let $H$ be its simple graph of comparable unordered pairs and $K_k$ the complete graph. Pairing the two orientations for every unordered pair gives the exact identity

$$
v^TL_I v=\tfrac12 v^TL_{K_k}v+
2\sum_{\{A,B\}\subset I}
\left(v(A\vee B)-\tfrac{v(A)+v(B)}{2}\right)^2.
$$

For each comparable pair the last summand is half its edge energy. Consequently the spectral gap $\lambda=\lambda_2(L_I)$ satisfies $\lambda\ge (k+\lambda_2(L_H))/2\ge k/2$. If $I$ contains the empty set, its bottom and top are both universal vertices in $H$. The missing edges lie on the other $k-2$ rows, whose complete graph has Laplacian norm at most $k-2$. This gives $\lambda_2(L_H)\ge2$, including $k=2$ by direct inspection, and $\lambda\ge(k+2)/2$.

Diagonalizing the grounded block on constants and their orthogonal complement gives

$$
\operatorname{Var}_I h\le
\left(\frac{d}{d+\lambda}\right)^2\operatorname{Var}_I g ,
$$

where variance is uniform on $I$. In particular, **if a coordinate is rare** ($d<k$), **its variance ratio is strictly below $4/9$** for every signal with nonconstant $g$. For $|F|=2t+1$, $\varnothing\in F$ and $d\le t$, the sharper bound is $[2t/(3(t+1))]^2$. The case $k=1$ has only constant signals.

For any row $a\in I$, the effective resistance from $a$ to the wired boundary is the diagonal entry at $a$ of $(L_I+d\,\mathrm{Id})^{-1}$. This follows by injecting one unit at $a$ and setting the boundary potential to zero. The vector of unit mass at $a$ has squared projection $1/k$ onto the constants. With any proved lower bound $s$ on $\lambda$, the inverse entry is at most $1/(kd)+(1-1/k)/(d+s)$. Its reciprocal yields the capacity bound

$$
\mathrm{Cap}(a,E)\ge \frac{k d(d+s)}{kd+s}.
$$

**Examples.** For $F=\{\varnothing,\{j\}\}\cup\{\{i\}\cup S:S\subseteq\{j,z\}\}$, take the four rows containing $i$ as boundary and set $f(C)=1_{j\in C}$. Then $g=(1/2,1)$ and $h=(7/12,11/12)$. The ratio $4/9$ certifies an abundant point. For the Boolean square, both points occur exactly half the time. Each omitted ideal has two rows joined by one edge and $d=2$. Every nonconstant input ratio equals $1/4$. Thus the existence of a passing signal already fails for this family. The contraction is a restriction on a hypothetical counterexample, with no unconditional improvement in the guaranteed frequency.

## A weighted current test and its obstruction

Fix a coordinate and allow a distribution $w_B$ on the containing partners $B\in E$, common to all $A\in I$. Assign each crossing edge from $A$ to $A\vee B$ conductance $w_B$. Keep the interior edges, or give them any nonnegative symmetric conductances. Every interior vertex still has total crossing rate one. With unit current injected at each omitted row and the boundary at zero voltage, the constant interior potential one solves the equations uniquely. Equivalently, from a uniform omitted start, the first-hit law on $E$ is $q_C/k$, where

$$
q_C=\sum_{B\in E}w_B |\{A\in I:A\vee B=C\}|,\qquad
\sum_{C\in E}q_C=k .
$$

For the probabilistic equivalence, the killed walk started uniformly has unnormalized interior law $e^{-t}/k$ at each row, which integrates to $1/k$. If $\sum_C q_C^2\le k$, Cauchy's inequality implies $k^2\le d k$ and the chosen coordinate is abundant. The cap $q_C\le1$ for every $C$ is sufficient too.

Consider the unions of edges of a four-cycle, including the empty union. The ten rows are the empty set, four edges, four triples and the top. Every coordinate $i$ occurs in six rows. Each containing partner $B$ contains a cycle edge incident with $i$. Both the omitted triple and the edge opposite that incident edge join with $B$ to the top. Thus $q_{\rm top}\ge2$ for every partner distribution and every coordinate. Since $k=4$, even the squared-load condition fails. Either $q_{\rm top}>2$, or the other boundary vertices share two further units. This refutes the universal partner-weight strategy. The calculation permits arbitrary symmetric mixing inside the omitted family.

## Reproduction

From this directory run `python3 -B check.py` and compare stdout with [checks.txt](checks.txt). The [standard-library checker](check.py) verifies the sum-of-squares matrix identity entry by entry on every labelled separating union-closed family containing the empty and full sets on one through four points. The totals are 1, 3, 35 and 2,039. It searches by ground size and family size for the property that every containing partner at every coordinate sends at least two omitted rows to the top. The first witness is the ten-row cycle above. This minimality statement concerns that specific overload property. Rational arithmetic checks the displayed examples, grounding, variance, and the point-capacity estimate.
