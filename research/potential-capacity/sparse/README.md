# The number of possible unions in an omission section

In a union-closed family of $m$ sets on $n$ points, the union of the members avoiding a given $s$-set must itself be a member. We bound the average number of points it omits. For $m=O(n)$, a pair of omitted points forces an average of order at least $\sqrt n$ omitted points in that section. The square-root scale and the leading asymptotic constant when counting members of eligible ranks are attained by a projective-plane construction. A second application bounds the mean size of a smallest member through each point. These are structural tests of actual families at any ground size. They give no new universal lower bound on the largest frequency.

Let $\mathcal F$ be finite and union-closed with nonempty union $U$ and with $\varnothing\in\mathcal F$. If the empty set is absent, adjoin it and use the resulting size in the bounds. Ranks are measured after identifying any duplicate nonzero incidence columns when discussing separating families. The main inequalities also hold before identification. Write $\mathcal C=\{U\setminus A:A\in\mathcal F\}$ and, for $S\subseteq U$, put
$$
 B(S)=U\setminus\bigcup_{A\in\mathcal F:\,A\cap S=\varnothing} A .
$$
Then $B(S)$ is the least member of the intersection-closed family $\mathcal C$ containing $S$. In particular $S\subseteq B(S)$, and omitting every point of $S$ forces the omission of each point in $B(S)$. This is the usual closure operator for a family closed under intersection, applied here to multiple omission coordinates.

## A logarithmic bound on the number of forced omissions

Let $S$ be uniformly distributed among the $s$-subsets of $U$, with $1\le s\le n$. Let $L_s$ be any upper bound for the number of different $B(S)$ available. Either $m$ or the number of $C\in\mathcal C$ with $|C|\ge s$ is sufficient. Then
$$
 \mathbb E\log\binom{|B(S)|}{s}
 \ \ge\ \log\binom ns-\log L_s,\qquad
 \binom{\mathbb E|B(S)|}{s}\ \ge\ \binom ns/L_s. \tag{1}
$$
Indeed $H(S)=H(B(S))+H(S\mid B(S))$. Each $B$ can account for at most $\binom{|B|}s$ possible inputs. This proves the first bound. For the second, apply concavity of $\log\binom{x}{s}$ on $x\ge s$, using the falling-factorial definition. All logarithms are natural.

At $s=2$ this gives
$$
 \mathbb E|B(S)|\ \ge\ \tfrac12\bigl(1+\sqrt{1+4n(n-1)/L_2}\bigr). \tag{2}
$$
There is also a lower-tail estimate: at most $L_s\binom ts$ different $s$-sets can have $|B(S)|\le t$. Thus when $m\le cn$, all but an $\epsilon$ fraction of pairs force $\Omega_{c,\epsilon}(\sqrt n)$ omitted points for any fixed $\epsilon>0$. For any point $y$ define a graph on $U\setminus\{y\}$ by placing an edge $ij$ when $y\in B(\{i,j\})$. Each member containing $y$ must meet each edge. The total number of edges in these $n$ graphs is exactly $\binom n2(\mathbb E|B(S)|-2)$.

For exact verification introduce the nonnegative integers $t_s(C)=|\{S:|S|=s,\ B(S)=C\}|$. For every $C\in\mathcal C$,
$$
 \sum_{D\in\mathcal C:\,D\subseteq C}t_s(D)=\binom{|C|}{s}. \tag{3}
$$
This follows by sorting the $s$-subsets of $C$ by their least closed superset. It determines the counts in increasing order of $|C|$. A rank-only version can allocate no more than $\binom{|C|}s$ inputs to each proposed output. For example, if every three-coordinate projection is a full cube then $B(\{i,j\})=\{i,j\}$ for every pair. Each of the $\binom n2$ pair complements must actually be present. This short consequence of closure can refute a proposed family whose projections all look union-closed in their own right.

**Sharp sparse example.** Take as $\mathcal C$ the flats of the projective plane of order $q$, for any prime power $q$. These are the empty set, the $n=q^2+q+1$ points, the $n$ lines, and the whole plane. Their complements form a separating union-closed family of size $2n+2$. The closure of two points is their unique line, of size $q+1$. There are exactly $n$ attained pair outputs and $\binom n2=n\binom{q+1}2$. Hence (1) and (2) are equalities with $L_2=n$. The rank-only choice $L_2=n+1$ is asymptotically exact too. This uses the elementary finite-plane construction by one-dimensional and two-dimensional subspaces of a three-dimensional vector space over the field of order $q$.

## The smallest member through a given point

Let $\ell_i$ be the minimum size of a member containing $i$. Choose a minimizing member $A_i$, and let $\bar\ell=n^{-1}\sum_i\ell_i$. If $S$ misses $A_i$, then $i\notin B(S)$. For uniform $s$-subsets,
$$
 \mathbb E|B(S)|\le\sum_i\left(1-\frac{\binom{n-\ell_i}s}{\binom ns}\right).
 \tag{4}
$$
Consequently, for every $1\le s\le n$,
$$
 \bar\ell\ge(n-s+1)\left[1-
 \left(1-\frac{n-s+1}{n}\,L_s^{-1/s}\right)^{1/s}\right]. \tag{5}
$$
To check (5), use (1) to bound $\mathbb E|B(S)|\ge(n-s+1)L_s^{-1/s}$. The probability of missing $A_i$ is at least $(1-\ell_i/(n-s+1))_+^s$ by sampling without replacement. The expression is convex as a function of $\ell_i$. Combining Jensen's inequality with (4) and rearranging proves the claim.

In any sequence of separating families with $m=O(n)$ and $n\to\infty$, choose $s$ to be the nearest integer to $\log_2 m$ and take $L_s=m$. Then $s=o(n)$ and $m^{-1/s}\to1/2$, because $m\to\infty$ by separation. Expanding the last power in (5) gives
$$
 \bar\ell\ \ge\ \bigl((\log2)^2-o(1)\bigr)\frac{n}{\log m}. \tag{6}
$$
This concerns the mean of the shortest *incident* members. Reimer's theorem and Falgas-Ravry's weight inequality concern the average over *all members*. Ellis, Ivan and Leader study frequencies on a chosen smallest member. No assumption on the ground-set version of Frankl's conjecture is used in (1)–(6). [Falgas-Ravry](https://doi.org/10.37236/582) · [Ellis, Ivan and Leader](https://arxiv.org/abs/2201.11484) · [Repository sparse bounds](../../../sparse/README.md)

## An additive test allowing unequal point weights

Instead include each $i$ in $S$ independently with probability $u_i\in(0,1)$. Choose any actual member $A_i$ through $i$, and put $\gamma_i=1-\prod_{j\in A_i}(1-u_j)$. The following bound requires only the chosen witnesses and $m$:
$$
 \boxed{\ \log m\ge \sum_i \bigl[h(u_i)-\gamma_i h(u_i/\gamma_i)\bigr]\ }. \tag{7}
$$
Here $h$ is binary entropy. One can minimize $\gamma_i$ independently over the available members through $i$ for fixed $u$. To prove (7), let $q_i=\Pr(i\in B(S))$. Then $u_i\le q_i\le\gamma_i$. Independence and conditional subadditivity give
$$
 \log m\ge I(S;B(S))\ge\sum_i I(1_{i\in S};1_{i\in B(S)})
   =\sum_i [h(u_i)-q_i h(u_i/q_i)].
$$
For fixed $u$, $q h(u/q)$ increases with $q\ge u$. Equation (7) follows. Full cubes with singleton witnesses and fair flags attain equality. The exact checker exponentiates (7) into an integer comparison at fair flags for every four-point union-closed family containing its top and bottom.

A separate [finite and asymptotic stress test](witness.md) distinguishes detecting a missing binary union on a few coordinates from detecting an omission section that needs an absent member. In a 386-row system, the tested binary union needs five coordinates. Pair omissions already supply 2,016 missing required members.

Run the [standard-library checker](check.py) with normal assertions. [Recorded output](expected.txt)

```sh
python3 -IB check.py
```
