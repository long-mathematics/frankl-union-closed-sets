# Union products with a sunflower

Research draft for independent review · 11 December 2026 · [Block rising](rising.md) · [Averaged formulation](equivalence.md) · [Checks](sunflower_checks.txt)

A sunflower has a core $C$ and nonempty petals $P_1,\ldots,P_n$, all these sets pairwise disjoint. Its generators are $C\cup P_j$. Write $B$ for all unions of generators, including the empty union. Thus $|B|=2^n$. A point of the core is absent only from the empty member.

For a nonempty family $A$, let $q_i(A)$ be the fraction of its members omitting $i$. All logarithms and entropy charges here are in bits. Write $A\vee B$ for the family of distinct unions of one row from each side.

**Theorem.** Suppose $C\ne\varnothing$ and $n\ge16$. Set $\delta=2^{-n}$. Give $B$ weight $4\delta$ at any one core point and weight $1-4\delta/n$ at any one point of each petal. All other weights are zero.

1. For any nonempty union-closed $A$ on the same ground, read a uniform row in the order exterior of the sunflower, core, petals. Assign each bit its conditional entropy given the preceding bits, obtaining $w(A)$. Then
$$
 \boxed{\quad \log |A\vee B|\ \ge\ w(A)\cdot q(B)+w(B)\cdot q(A).\quad} \tag{1}
$$
The other family may split every block and need not contain the empty set.
2. If $A$ is itself a sunflower family with at least 16 petals, (1) holds with **both** weight vectors given by the fixed sunflower rule. In particular these weights work simultaneously for every pair, even when the cores and petals vary arbitrarily between families. See the [bipartite graph proof](sunflower-pairs.md).

The distinction between the two assertions matters. The reading order in the first may depend on the partner.

The weights sum to $\log |B|=n$ and can be implemented by random entropy readings. Reading all petal markers first gives one bit to each. Reading the core marker first gives it $h(\delta)$ bits, where $h$ is binary entropy. Randomly permuting the subsequent petal markers then divides the remaining charge equally in expectation. Choose this second order with probability $4\delta/h(\delta)\le1$, since $h(\delta)\ge n\delta$.

By the [disjoint-block theorem](rising.md#2-a-union-product-with-one-family-generated-by-disjoint-sets), we may include empty-core sunflowers of **any** size in the second assertion with one bit per petal. Therefore the [averaged inequality equivalent to Frankl](equivalence.md) holds for arbitrary laws supported on this combined class. Indeed for independent draws the right side of (1) averages to $2\mathbb E w(A)\cdot\mathbb E q(A)$, at least $2(1-\max_i\mathbb E p_i(A))\mathbb E\log |A|$ with $p_i=1-q_i$. This does not decide that inequality for unrestricted laws.

## 1. Why charge the core?

Take four singleton petals and a singleton core. Let $A$ consist of the empty set together with the core joined to every subset of the petals. Then $A\vee B=A$, of size 17. Charge $B$ only at its petals and read the petals before the core in $A$. The core charge in $A$ is $2/17$ since only the empty petal trace leaves the core undetermined. The right side of (1) becomes
$$
 \tfrac12\log 17-\tfrac7{16}\tfrac2{17}+\tfrac{36}{17}>\log 17 .
$$
The example concerns these particular orders. The strict comparison is equivalent to $2^{281}>17^{68}$ and is checked below.

## 2. A consequence of near equality in block rising

Consider any nonempty union-closed family $D$ on the petals, of size $a$. Write $u_D$ for the number of rows obtained by filling arbitrary petals, including no fillings. Let $f$ count rows of $D$ with at least one full petal. Write $d$ for the expected fraction of full petals in a uniform row. By [block rising](rising.md#1-a-block-rising-map),
$$
 g=\tfrac12\log a+n(1-d)\le\log u_D .
$$
We need a gain when some of the starting rows will be counted separately. With $\beta=\log(4/3)<1/2$, we claim
$$
 \boxed{\quad
 \log(u_D+f)-g\ \ge\ \delta(\beta+4d)
 \qquad\text{unless }a=1,\ f=0 .
 \quad} \tag{2}
$$

Put $x=\log u_D-g$. We can suppose $x<5\delta$. For $a\ge2$ we first prove $f/a\ge2/5$.

Use the scan from the block rising proof. For a uniform start, let $K$ count the changed petals and $Y$ be the final row. The image is uniform on $a$ rows, stable under all fillings. Write $R$ for the number of incomplete petals in $Y$. Then $K+R$ counts the originally incomplete petals. The following three quantities are nonnegative and sum to $x$.
$$
 \log(u_D/a)-\log\mathbb E2^K,\qquad
 \log\mathbb E2^K-\mathbb E K,\qquad
 \tfrac12\log a-\mathbb E R .
$$
This uses disjoint intervals, Jensen's inequality and the image entropy bound respectively.

For petal $j$ let $\rho_j$ be its probability of being incomplete in $Y$, and $b_j$ the number of possible traces given the other petals. Stability gives one full trace, so
$$
 2\rho_j=2\mathbb E(1-1/b_j)\le\mathbb E\log b_j
   = H(Y_j\mid Y_{-j}).
$$
The gap at $b_j\ge3$ is at least $\log 3-4/3>1/4$ by monotonicity there. The sum of all the conditional entropies is at most $\log a$ by the chain rule, so $\Pr(b_j\ge3)\le8x$. Also, reading $j$ first and bounding all subsequent charges below by the corresponding full conditional entropies gives
$$
 h(\rho_j)\le H(Y_j)\le2\rho_j+2x .
$$
Choose $j$ of largest $\rho_j$, so $\rho_j\ge(1/2-x)/n$. The inequality $h(z)\ge4z(1-z)$, proved in the [overlap note](overlap.md#2-an-unrestricted-estimate-on-repeated-unions), implies $\rho_j\ge1/2-x/(2\rho_j)>0.48$. Here $n\ge16$ and $nx<5n2^{-n}\le80/65536$.

The integer $K$ takes one common value except on a set of probability at most $25x$. Indeed for $|t|\ge1/2$,
$$
 2^t-1-t\ln2\ge1/25
$$
by convexity and checking the endpoints. For $t=K-\mathbb EK$ the expectation of the left side is at most $2^x-1\le x$. An open interval of length one contains at most one integer.

Pair every image with petal $j$ incomplete and $b_j=2$ to the full image with that exterior. These pairs are disjoint. At least a fraction $0.48-8x-25x>2/5$ of the $a$ images are incomplete ends of pairs on which $K$ takes the common value at both ends. On each such pair the start for the full end has one more full petal than the start for the incomplete end, by the identity for $K+R$. This proves $f/a\ge2/5$.

For $a=1$ outside the exception we have $f=1$. Hence in all cases under consideration $f/\sqrt a\ge1/2$. We conclude that
$$
 \log(u_D+f)-g\ge\log(1+\delta\,2^{nd}/2)\ge\delta(\beta+4d).
$$
Use $\log(1+z)\ge z$ on $[0,1]$ and $2^{nd}\ge1+nd\ln2\ge1+8d$. This proves (2).

## 3. Separating the core traces

First suppose the ground is exactly the core and petals. Write $m=|A|$, $u=|A\vee B|$. Group the rows of $A$ by core trace $v$. For each occupied trace let $D_v$ be its family on the petals, with parameters $a_v,u_v,f_v,d_v,g_v$ as in Section 2. All these families are union-closed. Put
$$
 t=\sum_{v\ne C}a_v,\qquad q=t/m,\qquad
 x_v=\log u-g_v .
$$
The $t$ rows with proper core trace all survive. Only the full core can occur in any additional output. Thus
$$
 u\ge u_v+f_v+t-a_v\quad(v\ne C),\qquad
 u\ge u_C+t\quad(C\text{ occupied}). \tag{3}
$$
Indeed on a proper trace all fillings except the empty choice give a full core. Even the unfilled petal pattern can be produced with full core when one petal is already full. At most $a_v-f_v$ of the $u_v$ petal patterns can therefore be absent from the full-core outputs. In particular all $x_v\ge0$.

**Proper traces.** If $t\ge2$, for every occupied $v\ne C$,
$$
 x_v\ \ge\ \delta\big(\log(t/a_v)+\beta+4d_v\big). \tag{4}
$$
For the nonexceptional case in (2), note $u_v+f_v\le 2^n a_v$. Each of the $f_v$ rows admits at most $2^{n-1}$ distinct fillings, freeing at least one count per row. The extra term $t-a_v$ in (3) therefore gains at least
$$
 \log(1+\delta(t/a_v-1))\ge\delta\log(t/a_v)
$$
by concavity of log. For $a_v=1,f_v=0$, we need $\log(1+\delta(t-1))\ge\delta\log(4t/3)$. The difference is nondecreasing in real $t\ge2$ by differentiation. At two use $\ln(1+\delta)\ge\delta/(1+\delta)$ and $\ln(8/3)<0.99$.

**Full trace.** Whenever $t\ge1$ and $C$ occurs, write $r=1-d_C$. Then
$$
 x_C\ge \delta(2-4r). \tag{5}
$$
Only $r<1/2$ and $x_C<2\delta$ need proof. Since $u\ge a_C$, we have $\frac12\log a_C\le nr+x_C$ and $g_C\le2nr+2\delta$. By (3),
$$
 x_C\ge\log(1+2^{-g_C})\ge\delta\,2^{n(1-2r)-2\delta}\ge2\delta(1-2r).
$$
The last inequality follows from $2^{nz}\ge1+nz\ln2$ for $z\ge0$.

**Combining.** With $V$ the core trace of a uniform row of $A$ and $\bar r=\mathbb E(1-d_V)$, the desired right side of (1) is at most
$$
 \tfrac12\mathbb E\log a_V+\delta H(V)+(n-4\delta)\bar r+4\delta q.
$$
Indeed $q_i(B)$ equals $\delta$ on the core and $1/2$ on the petals. A marker can be absent only in an incomplete block. Subtracting $\mathbb E g_V$ leaves the target
$$
 \mathbb E x_V\ge\delta\big(H(V)+4q-4\bar r\big). \tag{6}
$$

For $t\ge2$, average (4) and (5), dropping the full-trace term if unoccupied. The log ratios contribute $qH(V\mid V\ne C)$. The remaining entropy cost is covered by
$$
 h(q)\le\beta q+2(1-q),
$$
the tangent to binary entropy at $3/4$. This gives (6). For $t=1$ the unique proper trace has mass $q=1/m$. If its row has any full petal, (2) suffices in place of (4). Otherwise $d_v=0$ and we need only $h(q)\le2(1-q)$, true for $m\ge2$ and also for $m=1$. For $t=0$ the right side of (6) is nonpositive. This proves the assertion in every case.

**Exterior.** On a larger ground first condition on the exterior trace $E$ of a uniform row of $A$. Its contribution to the right side is $H(E)$, since $B$ omits that entire exterior. In each fibre apply the result just proved. The outputs retain their exterior trace, so choosing the original exterior law and a uniform output in each fibre proves (1) by the entropy chain rule.

## 4. Scope and checks

The [checker](check_sunflowers.py) verifies the numerical inequalities, the marker example and small instances of the counting arguments. The [graph argument](sunflower-pairs.md) gives the simultaneous weights needed for mixtures. The number 16 is sufficient for the estimates and is not asserted to be optimal. No bound on the number of points of the core or of any petal is needed.

Run `python3 -IB check_sunflowers.py | diff -u sunflower_checks.txt -` with Python 3.10 or later. The arguments and software were prepared with AI assistance and need independent review. Neither assertion covers arbitrary overlapping generators.
