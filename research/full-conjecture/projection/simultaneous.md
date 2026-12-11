# Deleting several points and controlling the new collisions

Research draft for independent review · 11 December 2026 · [Projection overview](README.md) · [Exact checks](simultaneous_checks.txt)

When several points are erased, two rows can first become equal at the last erasure. We bound the error made by adding up individual erasures. The proof works directly with distinct rows. It gives a restriction on every projection-minimal counterexample and a polynomial size bound in terms of point orbits.

Write $m$ for the number of members of a union-closed family $\mathcal F$ on its $n\ge2$ occurring points, and $L=\log_2 m$. Use a **projection-minimal** counterexample to mean one in which every point has degree strictly below $m/2$, and every projection onto a proper nonempty set of points satisfies Frankl after collapsing repeated rows. No assumption on deletions of arbitrary rows is needed. A smallest counterexample minimizing first $m$ and then $n$ has this property. The property forces separation and at least one edge in every direction. We may allow either convention on the empty member, counting it when present.

**Consequences.**

* If the symmetry group acts transitively on points in such a minimum, then
$$
m=\Omega\!\left(\frac{n^{4/3}}{(\ln n)^{5/3}}\right).
$$
In particular a sequence of sparse projection-minimal counterexamples with bounded $m/n$ cannot be point-transitive. We give a finite inequality below. There is no assumption that projecting a transitive family preserves transitivity. More generally [a point of high degree has a small orbit](#6-small-orbits-near-half-frequency), even if other orbits have unrelated sizes. The result does not apply to a family minimized only among transitive counterexamples.
* At fixed $K\ge2$, take any large collection $S$ of directions having at most $K$ edges each, with $|S|/(\sqrt m\,(\ln m)^{3/2})\to\infty$. Some point $z$ of degree $m/2-O_K(\ln m)$ must be missing from at least one edge base in more than a fraction $1/2+1/(4(K-1))$ of these directions. Except for at most $r_z$ directions, **every** edge base in direction $z$ contains each of those points, where $r_z$ is the number of $z$-edges. The finite statement permits nonuniform sampling.
* A [dual test](#4-a-common-weight-vector) assigns one vector of point weights to all the candidate erasures. It bounds the total advantage of even the best collection of directions for those weights.

The reach of the argument is limited by exceptional points. In a general family a point obstructing many erasures may itself have many more edges than the erased points.

## 1. Exact losses and a bound on small extensions

For a set $T$ of erased points, the greatest member in each projection fibre exists by taking the union. Erasing $T$ therefore amounts to discarding precisely the rows
$$
\mathcal D(T)=\{A\in\mathcal F:\exists B\in\mathcal F,\ A\subsetneq B,\ B\setminus A\subseteq T\}
$$
when counting the surviving columns. Write $P_i=\mathcal D(\{i\})$, $r_i=|P_i|$, $j_i(z)=|\{A\in P_i:z\in A\}|$ and $b_i(z)=2j_i(z)-r_i$. In particular $b_i(i)=-r_i$. Let $\Delta_z=m-2d_z$ for original degree $d_z$. The new size minus twice the new degree at a retained $z$ is
$$
\Delta_z+\sum_{A\in\mathcal D(T)}(2{\bf1}_{z\in A}-1). \tag{1}
$$

**Small extensions.** At a fixed member $A$, the union of all differences $B\setminus A$ of size at most $t$ for $B\supseteq A$ has size at most $tL$. To see this, take an inclusion-minimal subcollection covering that union. Each selected difference contains a point not covered by the others. Adjoining any subcollection to $A$ gives distinct rows by these private points, so there are at most $L$ selected differences. This includes the zero-selection case. In particular at most $L$ bits can be added individually, and at most $(3L)^t$ distinct differences have size exactly $t$ for $t\ge1$, using $\binom{a}{t}\le(ea/t)^t$.

Draw $k$ directions independently from a probability vector $p$ with largest atom at most $u$, and let $T$ be the set drawn. Count draws with repetition when writing
$$
V_A=\sum_{s=1}^k {\bf1}_{A\in P_{i_s}},\qquad
E=\sum_{A\in\mathcal F}|{\bf1}_{A\in\mathcal D(T)}-V_A|.
$$
Each retained column's correction in (1) differs from $\sum_s b_{i_s}(z)$ by at most the **same** $E$.

Let $x=3kuL\le1/2$. Then
$$
\boxed{\quad \mathbb E E\le 3mx^2 .\quad} \tag{2}
$$
Indeed on $V_A\ge1$ the row is discarded and the error is at most $\binom{V_A}2$, of expectation at most $\binom k2(uL)^2$. On $V_A=0$, discarding needs a difference of some size $t\ge2$ covered by the draws. Each such difference is covered with probability at most $(ku)^t$ by assigning its points to draw indices. The preceding count gives a sum at most $x^2/(1-x)$. Combining the two estimates and summing over rows proves (2). This also accounts for a row with several different ways of collapsing.

For two distinct points $i,j$ the exact second-order correction has a simple form. Put
$$
C_{ij}=\{A\in\mathcal F:i,j\notin A,\ A\cup\{i,j\}\in\mathcal F,\ A\cup\{i\},A\cup\{j\}\notin\mathcal F\}.
$$
Then $\mathcal D(\{i,j\})$ is the disjoint union of $P_i\cup P_j$ and $C_{ij}$. Thus to correct $b_i(z)+b_j(z)$ in (1), add the signed contribution of $C_{ij}$ and subtract that of $P_i\cap P_j$. The latter rows are exactly the bottoms of complete squares in the two directions, by union closure.

## 2. A necessary test for a minimum

Fix a nonempty set $S$ of directions with $1\le r_i\le K$ on $S$. Use an integer $1\le k<n$ and $\eta>0$ such that
$$
 k\ge 2K^2\ln(4n)/\eta^2,\qquad
 x=3kuL\le1/2,\qquad 12mx^2\le k\eta. \tag{3}
$$
For **every** law $p$ on $S$ with largest atom at most $u$, a projection-minimal counterexample must have a point $z$ with
$$
\boxed{\qquad \Delta_z/k+\sum_i p_i b_i(z)<2\eta .\qquad} \tag{4}
$$
In particular $\Delta_z<k(K+2\eta)$.

Suppose all the left sides were at least $2\eta$. The $k$ sampled contributions at any one point are independent in $[-K,K]$. The one-sided Hoeffding bound gives probability at most $\exp(-k\eta^2/(2K^2))$ that their mean is at least $\eta$ below expectation. A union bound over the $n$ points costs at most $1/4$. By (2) and Markov, the chance that $E\ge k\eta$ is at most $1/4$. Outside both events, (1) is positive at every retained point. At least one point is erased and at least one remains, contradicting projection minimality.

For completeness, the tail bound follows by considering the logarithm of the moment generating function of a centered summand. Its second derivative is a variance under exponential tilting, at most $K^2$ by the interval length. Its value and slope at zero vanish, so at parameter $-\eta/K^2$ it is at most $\eta^2/(2K^2)$. Apply the exponential Markov inequality to the sum.

## 3. Directions obstructing each other

Write $I_i=\bigcap_{A\in P_i}A$ and $J_z=\{i:z\notin I_i\}$, with $z\in J_z$. The following inequality is useful even without minimality, provided each direction has an edge.
$$
|J_z\setminus I_z|\le r_z. \tag{5}
$$
Indeed, if $i\ne z$, $i\in J_z$ and $i\notin I_z$, there is an $i$-edge missing $z$ and a $z$-edge missing $i$. The four unions of endpoints form a full square. Thus $P_z$ has an edge in direction $i$. A family of $r_z$ rows can have edges in at most $r_z-1$ distinct directions, since each unit vector in these directions belongs to the span of differences from a fixed row. Include the possible loss of $z$ itself to obtain (5).

Take a probability vector $\lambda$ on $S$ with largest atom $v$. Put
$$
p_i=\frac{\lambda_i/r_i}{\sum_{j\in S}\lambda_j/r_j},\qquad
u=Kv,\qquad \eta=1/(8K)
$$
for $K\ge2$. Suppose (3) holds with these parameters and $v(1+k(K+1))\le1/8$. We claim that some $z$ with $\Delta_z<k(K+1)$ satisfies
$$
\lambda(J_z)>\frac12+\frac1{4(K-1)},\qquad
\lambda(I_z)>\frac12+\frac1{4(K-1)}-r_z v. \tag{6}
$$

To prove the first inequality, apply (4), since $p_i\le Kv$. The largest omission $M_i$, the union of all members missing $i$, belongs to $P_i$ by taking unions with an edge. Thus $j_i(z)=0$ only if every member containing $z$ also contains $i$. There are at most $1+\Delta_z/2$ such $i$, including $z$. Indeed choose a maximal incidence support $y$ containing the support of $z$. For every other $i$ containing that support the distinct rows $M_i$ contain $y$ but miss $z$. Their number is at most $d_y-d_z\le\Delta_z/2$. Distinctness follows since $M_i=M_j$ would give identical supports.

The total $\lambda$-weight of these zero cases is at most $1/8$. On $J_z$ outside them, $b_i(z)/r_i\ge-1+2/K$. Off $J_z$ this ratio equals one. Thus
$$
\frac1{4K} > \sum_i\lambda_i b_i(z)/r_i
\ \ge\ 1-2(1-1/K)\lambda(J_z)-1/(4K).
$$
The first inequality uses (4), $\Delta_z>0$ and $\sum_i\lambda_i/r_i\le1$. Rearrangement and (5) give (6).

For the asymptotic statement at fixed $K$, use the uniform law on $S$ and take $k$ to be the ceiling of the first lower bound in (3). There are at most $2^m$ distinct columns, but in fact $n\le m$ by the distinct $M_i$. Hence $k=O_K(\ln m)$, and all conditions hold eventually under the displayed growth assumption on $|S|$.

## 4. A common weight vector

For an integer $s$ with $1\le s\le|S|$ take $u=1/s$ and assume (3). Then there is a probability vector $w$ on the points such that, writing $b_i(w)=\sum_z w_z b_i(z)$ and $T_s(w)$ for the sum of the $s$ largest values of $b_i(w)$ on $S$,
$$
\frac{\sum_z w_z\Delta_z}{k}+\frac{T_s(w)}s<2\eta. \tag{7}
$$
Indeed the maximum over the compact set of eligible $p$ of the minimum in (4) is strictly below $2\eta$. This is a finite matrix game. Minimize over point weights and maximize over $p$ in the opposite order by minimax. With $w$ fixed the maximizing $p$ puts weight $1/s$ on each of the $s$ best directions, proving (7). This simultaneous constraint uses the same weights for every choice of directions. In particular at most $s-1$ directions can have $b_i(w)\ge 2\eta$.

## 5. Point-transitive minima

Suppose the group of permutations preserving $\mathcal F$ acts transitively on the points and $\mathcal F$ is a projection-minimal counterexample. All $r_i$ have the same value $r\ge1$, and the distinct incidence supports are incomparable, since they have equal size. Hence $j_i(z)\ge1$ whenever $i\ne z$. Now $|J_z|$ is constant and (5) gives
$$
2|J_z|\le n+r
$$
because $|\{i:z\notin I_i\}|=|\{i:i\notin I_z\}|$ by transitivity and double counting. With $p$ uniform on all points,
$$
\sum_i p_i b_i(z)\ge r-\frac{2(r-1)|J_z|+2}{n}
\ge 1-\frac{r(r-1)+2}{n}.
$$
The term $2$ accounts for $i=z$.

**Finite restriction.** For $k=\lceil32r^2\ln(4n)\rceil$, necessarily
$$
\boxed{\qquad 432\,m k L^2> n^2 .\qquad} \tag{8}
$$
Otherwise, since $m\ge n$ and $L\ge1$, we would have $k\le n/(432 L^2)$ and $n\ge 2r(r-1)+4$. Take $K=r$, $u=1/n$, $\eta=1/4$. All of (3) holds, while the last mean is at least $1/2$ for every point, contradicting (4).

For a uniform row, the conditional entropy in bits of coordinate $i$ given all the others is $2r_i/m$. Each double fibre has equal probabilities and other fibres give zero entropy. Summing these conditional entropies gives at most $L$ by the chain rule, so $r\le mL/(2n)$. Since $k\le33r^2\ln(4n)$, (8) gives
$$
n^4 < 3564\,m^3 L^4\ln(4n).
$$
If $m\ge n^2$ the claimed asymptotic lower bound holds already. Otherwise substitute $L<2\log_2 n$ to obtain $m=\Omega(n^{4/3}/(\ln n)^{5/3})$.

This argument does not exclude a point-transitive counterexample whose smaller projections contain a counterexample.

## 6. Small orbits near half frequency

Here is an extension that allows different degrees and different edge counts. The obstruction comes from a common weight vector concentrating too much mass on individual points.

**Weighted inequality.** Each $r_i\ge3$ in a projection-minimal counterexample. Indeed for $i\ne z$ with $j_i(z)=0$, each upper endpoint of an $i$-edge has $i$ but misses $z$, and the support of $z$ lies inside the support of $i$. Hence $\Delta_z\ge\Delta_i+2r_i$. If $r_i\le2$, all retained points with $j_i(z)\ge1$ have $b_i(z)\ge0$ as well. Erasing $i$ would give another counterexample.

Let $S$ be any set of points with $r_i\le K$ for $i\in S$, and let $w$ be a probability vector supported on $S$. Write
$$
v=\max_i w_i,\quad D=\sum_z w_z\Delta_z,\quad
H=\{i\in S:b_i(w)+D/k\ge1/2\},\quad \tau=w(H).
$$
If $\tau<1$ then
$$
\boxed{\qquad (1-\tau)\frac{1/2+D/k}{K-1}<\tau+v(K+2+D).\qquad} \tag{9}
$$

Put $t_i=\Pr_{z\sim w}(z\notin I_i)$ and $e_i=\Pr_{z\sim w}(j_i(z)=0)$. Since $b_i(z)=r_i$ on $I_i$, and $b_i(z)\ge2-r_i$ whenever $j_i(z)>0$, we get
$$
 b_i(w)\ge r_i(1-2t_i)+2t_i-2e_i
 =1-(r_i-1)(2t_i-1)-2e_i .
$$
For $i\in S\setminus H$ it follows that
$$
2t_i-1>\frac{1/2+D/k-2e_i}{r_i-1}
\ge\frac{1/2+D/k}{K-1}-2e_i.
$$
Use $2t_i-1\ge-1$ on $H$. The weighted mean of the left side is at most $Kv$. In fact, for two independent points of law $w$, the probability that each is absent from the other's intersection is at most $Kv$ by (5), and subtracting the probability that neither is absent gives that mean. Also $\sum_i w_i e_i\le v(1+D/2)$ by the zero-case count in Section 3. Combining gives (9).

**Orbit bound.** Let $1\le a\le n$ be an integer. Put
$$
K=\frac{mL}{2a},\qquad k=\lceil32K^2\ln(4n)\rceil .
$$
If
$$
 a\ge kK,\qquad a^2\ge432\,mkL^2, \tag{10}
$$
then some point $z$ satisfies **both**
$$
\Delta_z<k(K+1),\qquad |\operatorname{Orb}(z)|<a .
$$
Here the orbit consists of the images under all point permutations preserving the family.

To prove this, the conditional entropy sum in Section 5 gives $\sum_i r_i\le mL/2$. Thus $K\ge3$ and at least one direction has $r_i\le K$. Projecting it forces a retained point with $\Delta_z<r_i$. In particular the invariant set $S=\{z:\Delta_z<k(K+1)\}$ is nonempty. Suppose all its orbits have size at least $a$. Then $|S|\ge a$ and, since edge counts are constant on each orbit, $r_i\le K$ on $S$.

Take $\eta=1/4$, $u=1/a$. The second condition in (10) and $m\ge a$ give $k\le a/(432L^2)$ and all of (3). Points outside $S$ have left side in (4) at least one. Thus (7) applies with $s=a$ and $w$ supported on $S$, by using just $S$ as the point player's strategies. Average $w$ over the group. This preserves (7) because $T_a$ is a maximum of linear functions and the objective is invariant. Now $v\le1/a$, and the largest $b_i(w)$ on $S$ is attained at least $a$ times. Hence (7) gives $\tau=0$. By (9),
$$
a(1/2+D/k)<(K-1)(K+2+D),
$$
which contradicts $a\ge kK$ since $kK\ge2(K-1)(K+2)$.

In particular, writing $a_*$ for the **smallest** point orbit, we have
$$
\boxed{\qquad a_*^4<3564\,m^3 L^4\ln(4n).\qquad}
$$
Indeed (10) must fail for $a=a_*$. If $a<kK$, then $a^4<(33/8)m^3L^3\ln(4n)$ by $k\le33K^2\ln(4n)$. Failure of the second condition gives the displayed bound directly. This recovers the asymptotic result of Section 5 whenever every orbit has size at least a fixed positive fraction of $n$. With no orbit hypothesis, (7) still forces $|H|<s$ at $\eta=1/4$ for the weight vector it supplies, and (9) restricts its concentration when it is supported on $S$. This does not by itself bound $m$ superlinearly in $n$.

## Checks

Run `python3 -IB check_simultaneous.py` from this directory. The [checker](check_simultaneous.py) compares direct projection sizes and degree changes to the loss formula, tests small extensions and the square count, and checks the collision error against exact enumeration of repeated draws. The [log](simultaneous_checks.txt) records finite tests. The estimates and minimax argument are mathematical proofs for review. No optimizer or numerical entropy bounds enter them.

This work was prepared with AI assistance.
