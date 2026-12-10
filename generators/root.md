# Every-point bounds from resampling the generators through one point

This result develops the canonical-selection argument in [the generator-family repository](https://github.com/1337isnot1337/solved-conjectures/blob/c55315795107a6066f6203446ec8d0b6c2398fc2/results/frankl-generator-families/HIGH-GIRTH.md). The additional step is to start by omitting every generator through the point under study and then to count the assignments that can be restored.

**Theorem.** Let a finite collection of distinct $k$-sets be linear, meaning that any two intersect in at most one point. Suppose every point lies in exactly three generators. In the family of distinct unions, including the empty union, **each** point has frequency strictly above the following bounds.

| Minimum $k$ | Frequency | Local lemma parameter $x$ |
|---:|---:|---:|
|13|.578|.02020|
|14|.749|.01280|
|15|.8117|.00870|
|16|.836|.00610|
|17|.8487|.00437|
|18|.8564|.00317|
|20|.865|.00170|

Omitting the empty set only raises these frequencies. A bound for arbitrary common degree $d\ge2$ is proved below. In particular for fixed $d$ as $k\to\infty$ the lower bound approaches $1-2^{-d}$.

## Canonical selections

Select each generator independently with probability $1/2$. A bad event $B_f$ occurs when generator $f$ is omitted although all its points are covered. A selection avoiding all bad events is canonical. Each distinct union has precisely one canonical selection, the generators it contains. Thus conditioning on avoidance yields a uniform union.

Fix a point $v$ and let $I$ be the $d$ generators through it. First set all their bits to zero. Write $C_0$ for the event that the remaining independent fair bits give a canonical selection under this assignment. The events for $I$ are impossible since $v$ is uncovered. Let $C$ mean canonical after taking the bits of $I$ to be independent fair bits as well. With $w=\Pr(C\mid C_0)$ in this two-stage experiment,
```math
\Pr(v\text{ absent}\mid C)
 =2^{-d}\Pr(C_0)/\Pr(C)= 2^{-d}/w .
```
Here $C_0$ refers only to the exterior bits. In fact $C\subseteq C_0$. An omitted exterior generator covered with all incident bits zero is still covered after resampling, so failure of $C_0$ persists.

Put
```math
\rho=1-2^{1-d},\quad p=\rho^k/2,\qquad D=k(d-1).
```
Assume $0<x<1$ satisfies $p\le x(1-x)^D$. For an exterior generator $f$, let $B_f^0$ denote its bad event when $I$ is all zero. Its probability is at most $p$ by linearity and the independence of the other bits covering its distinct points.

## A conditional probability estimate

Conditioned on avoiding any subcollection of the other exterior bad events, $B_f^0$ has probability at most $x$. To see this, take as neighbors the events for exterior generators meeting $f$. For a collection of nonneighbors, first fix the bits outside the support of $B_f^0$. Their joint avoidance does not depend on the bit of $f$ and is decreasing in the remaining support bits. After averaging out the bit of $f$, the event probability is increasing in these bits. The product-measure inequality for oppositely monotone functions bounds the joint probability by the product. The probability of $B_f^0$ is unaffected by the fixed outside bits, so the inequality survives averaging. To include the neighbors, induct on the number of events avoided. Discard their avoidance in the numerator, and in the denominator condition on the nonneighbors and then avoid the neighbors one at a time. The induction bounds the resulting probability below by $(1-x)^D$. All conditioning events have positive probability because selecting every exterior generator works.

More generally let $A$ be a query event, decreasing in the bits of a specified set $J$ of exterior generators and increasing in its other exterior support bits. It can also use the independent fair bits of $I$. Exclude from the nonneighbor collection every exterior bad event whose generator is in $J$, meets a generator in $J$, or indexes another exterior support bit of $A$. Suppose their total number is at most $b$. All remaining avoidances are independent of the bits of $J$ as functions of the product coordinates, and are decreasing in the increasing support bits of $A$. The same argument, averaging also over the fresh bits of $I$, gives
```math
\Pr(A\mid C_0)\le\Pr(A)(1-x)^{-b}. \tag{1}
```
The product-measure inequality used here follows by induction on the independent coordinates from the two-value covariance identity.

## Exterior obstructions

For each exterior $f$, let $t_f$ be the number of its points on generators of $I$. These points are distinct and each lies on exactly one generator of $I$, by linearity. Let $A_f$ be the event that $f$ is newly bad after the resampling. Unconditionally, under the two-stage product measure,
```math
\Pr(A_f)=p\left[1-\left(\frac{1-2^{2-d}}\rho\right)^{t_f}\right]
 \le p t_f\frac{1-\rho}{\rho}.
```
For $t_f=0$ the probability is zero. The equality uses the nesting of the two coverage events conditional on omitting $f$. Each touched site originally had $d-2$ random alternative generators and now has $d-1$. Linearity gives independent coverage of distinct sites of $f$.

For the use of (1), partition $A_f$ by the first site of $f$ uncovered under the original assignment, using a fixed order. This site must be touched. In this part of the event the negative bits are exactly the $d-1$ exterior generators through that site, including $f$. All earlier sites must be covered originally, and later sites must be covered after resampling. These remaining conditions are increasing and none reads a negative bit other than the already omitted $f$, since another generator through the site cannot meet $f$ elsewhere. Every increasing exterior support bit indexes a generator meeting $f$. The $d-1$ negative generators each have $k-1$ other points, so we may take
```math
b=(d-1)\{1+(k-1)(d-1)\}.
```
Summing (1) over this disjoint partition and using $\sum_f t_f=d(k-1)(d-1)$ yields
```math
\sum_f\Pr(A_f\mid C_0)\le
 L:=\frac{d(k-1)(d-1)p(1-\rho)}{\rho(1-x)^b}. \tag{2}
```

Fix exterior bits satisfying $C_0$. Each possible $A_f$ now requires that a nonempty specified subset of the fresh bits be one. Write $u_f$ for its conditional probability over those bits, using zero for an impossible event. Every $u_f\le1/2$. By positive association of decreasing events in a product measure, the probability of no exterior obstruction is at least $\prod_f(1-u_f)$. For any such numbers this is at least
```math
\max\left\{1-\sum_f u_f,\quad \frac34-\frac12\sum_f u_f\right\}.
```
The first bound is the union bound. For the second, the difference is affine separately in each variable, hence minimized at a vertex of $[0,1/2]^s$. With $j$ entries equal to $1/2$ it reduces to $2^{-j}\ge(3-j)/4$. Average and use (2).

## The generators through the point

For $e\in I$, its bad event after resampling has unconditional probability $p$. Its exterior support consists of at most $(k-1)(d-1)$ bits, all increasing, since the other generators through $v$ meet $e$ only at $v$. Use (1) with no negative exterior bits and sum over $I$. This subtracts at most
```math
R:=d p(1-x)^{-(k-1)(d-1)}.
```
We have proved
```math
w\ge W:=\max\{1-L,3/4-L/2\}-R,\qquad
 \Pr(v\text{ present}\mid C)\ge 1-2^{-d}/W\quad(W>0). \tag{3}
```

For degree three, $b=4k-2$ and $L=2(k-1)p/(1-x)^{4k-2}$. The companion program checks each table row at its starting value by fractions. With $x$ fixed, the successive ratios of $p/(1-x)^D$, $L$, and $R$ are respectively $\rho/(1-x)^2$, $\rho k/((k-1)(1-x)^4)$, and $\rho/(1-x)^2$. Each is below one and nonincreasing from the indicated start. For general fixed $d$, take $x=2p$ for all sufficiently large $k$. Then $kp\to0$, the local criterion holds, and $L,R\to0$.

In the exact identity for $\Pr(v\text{ absent}\mid C)$ we have $w\le1$. Thus presence is also at most $1-2^{-d}$. Along every sequence with fixed $d$ and $k\to\infty$, the bounds squeeze each point frequency to $1-2^{-d}$, uniformly in the point. This upper bound uses inclusion of the empty union.
