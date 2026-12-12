# Entropy of repeated selections and the strict five-eighths bound

Research draft for independent review · 12 December 2026 · [Exact check](check_five_eighths.py) · [Transcript](five_eighths_checks.txt)

The [later drafts](README.md) improve the general constant to $59/100$ and give the strict half bound for comparable generators.

**Theorem.** Suppose a finite union-closed family with nonempty union is a strict counterexample to Frankl's conjecture. Include the empty member, adjoining it if necessary. Keep all members contained in a set of points, retaining at least half the family. If the restriction has $a$ rows and $g$ nonempty union-irreducible generators, then

$$
a<\frac58\,2^g.
$$

Thus more than three eighths of the generator selections repeat unions, counting one representative for each distinct union.

This improves the [two-thirds bound](frankl-restrictions.pdf). The [comparable case](comparisons.md) admits a further improvement. The proof uses its entropy comparison and comparable case. Three refinements matter. We order the discarded selection bits by conditional entropy cost, keep the exact weights in the packing, and use the inclusion order of the parts of generators still missing from a sampled row. A rational calculation covers masks of sizes two to five.

For $m$ rows and $t$ generators in the full family, each point belonging to $d$ generators gives $m<(5/4)2^{t-d}$ by omitting that point. Its restriction uses exactly the generators missing the point because a factorization of a retained row uses only retained rows. By [Knill's degree-two theorem](https://arxiv.org/abs/math/9409215), some $d\ge3$, hence $m<(5/32)2^t$. Eight generators give at most 159 rows in a large restriction. In particular if $m\ge319$ then every large restriction needs at least nine generators.

## 1. Reduction and notation

Use base-two logarithms except for $\ln$. By the [local comparison](../full-conjecture/union-products/transfer.md), one intersection component of the generators has union family $\mathcal H$ with $l$ rows and $t$ generators, and a random nonempty family $W$ stable under adjoining those generators. For $Z$ conditionally uniform on $W$ we have

$$
\Pr(i\in Z)<q_i\quad\text{for every point }i,\qquad
\mathbb E\log |W|\le\log l,
$$

where $q_i$ is the fraction of rows of $\mathcal H$ omitting $i$. The proof of the two-thirds theorem works on this very component, giving $\theta=l/2^t<2/3$. The total ratio $a/2^g$ is the product of the component ratios, each at most one.

Suppose $\theta\ge5/8$. The one-comparability case in the earlier proof still works at equality since $\log((3/4)/(5/8))=\log(6/5)<.27$. All weak upper bounds on omissions there suffice because the probabilities for $Z$ are strictly smaller. If at least two comparable pairs exist, the number of antichains of the generator poset is at most $(5/8)2^t$. Equality of $l$ with that bound would force every order ideal to give a different union, impossible by the [order-ideal argument](../full-conjecture/union-products/ideals.md) for the failing component. Thus we may assume incomparable generators. Use

$$
\delta=-\log\theta,\quad b=.8,\quad
c=.477-3(\theta-5/8),\quad K=-\log(1-\theta).
$$

We have $c>0$ and $cK<\delta$. For the last comparison the checker divides $[5/8,2/3]$ into 200 equal intervals. On each, take $c$ at the left endpoint and $K,\delta$ at the right endpoint.

For generator $S$ let $K_S$ be the size of the fibre of $Z$ in $W$ given its exterior off $S$, and set $h_S=\mathbb E\log K_S$. Each fibre has exactly one row containing $S$, so $2^{-h_S}\le\Pr(S\subseteq Z)<q_i$ for $i\in S$. In particular $h_S>0$. The entropy chain rule gives

$$
 \sum_S\gamma_S h_S\le\mathbb E\log |W|
 \quad\text{if }\gamma_S\ge0,\quad \sum_{S\ni i}\gamma_S\le1\text{ for every }i.
$$

Retain one arbitrary selection for each union and take $X$ uniform on discarded selections. Order the generators by **decreasing** $h_S$, breaking ties arbitrarily. Define

$$
 z_S=1-H_2(X_S\mid X_{\rm earlier}), \qquad
 \gamma_S=(1-cz_S)/h_S .
$$

Here $H_2$ is Shannon entropy in bits. The chain rule gives $\sum z_S=K$. Thus feasibility of these positive weights gives the contradiction

$$
 \mathbb E\log|W|\ge t-cK>t-\delta=\log l.
$$

## 2. A local inequality

It suffices to check inclusion-maximal incidence masks. Fix such a mask consisting of the generators $S_1,\ldots,S_d$ containing $i$. Connectedness and absence of a point common to all generators imply $d\ge2$. Indeed a common point would have $q_i=1/l$ but $\Pr(i\in Z)\ge\mathbb E(1/|W|)\ge 1/l$. A single generator is therefore impossible and every generator meets another.

Put

$$
 \theta_i=2^d\theta q_i\le1,\qquad
 p=\Pr(X\text{ avoids the mask})=\frac{2^{-d}(1-\theta_i)}{1-\theta}.
$$

These follow by counting selections missing the point, including exactly $l q_i$ retained ones. More generally a point lying in $m$ generators has omission probability at most $b/2^{m-1}$.

On the mask abbreviate $h_{S_j}$ and $z_{S_j}$ by $h_j$ and $z_j$. Set

$$
 H=\sum_j 1/h_j,\quad T=\sum_j1/h_j^2,\quad
 x_j=h_j^{-2}/T,\quad B=(\sum_j\sqrt{x_j})^2,\quad
 L=d-B,\quad w_j=\sqrt{Bx_j}.
$$

Thus $B=H^2/T$, $w_j=B/(Hh_j)$ and $\sum x_j=1$. If $\sum\gamma_{S_j}>1$, then

$$
 \sum x_j h_j=B/H<B-c\sum w_jz_j.
$$

This keeps the cost of each bit separately.

For a given $Z$ let $R_j=S_j\setminus Z$ and

$$
 D_j=\sum_{k:R_k\subseteq R_j}x_k,\qquad
 A=\sum_j x_j\mathbb E D_j
   =\sum_j x_j^2+\sum_{j<k}x_jx_k r_{jk},
$$

where $r_{jk}=\Pr(S_k\setminus S_j\subseteq Z)+\Pr(S_j\setminus S_k\subseteq Z)$. Indeed $R_k\subseteq R_j$ precisely when $S_k\setminus S_j\subseteq Z$. Thus $D_j$ depends only on the exterior off $S_j$. When $S_j\subseteq Z$, $D_j$ is the sum of weights of the generators in this mask contained in $Z$. Splitting unit mass on each covered row accordingly and applying Jensen gives

$$
 q_i>\sum_j x_j\mathbb E\frac{1}{K_{S_j} D_j}
 \ge 2^{-\sum x_j h_j-\sum x_j\mathbb E\log D_j}.
$$

Consequently it suffices to prove

$$
 L+G+c\sum_j w_jz_j-\log\theta_i\ge\delta,\qquad
 G=-\sum_j x_j\mathbb E\log D_j\ge-\log A. \tag{1}
$$

For two generators we may use another split as detailed below.

For $3\le d\le5$, $\sum_j z_j$ dominates the relative entropy of $X$ restricted to the mask from uniform, by dropping the exterior conditioning. Grouping the all-zero string against the others bounds this below by $D_2(p\Vert 2^{-d})$. The tangent at $.001$ gives

$$
 D_2(p\Vert 2^{-d})\ge a_d-8p,\qquad (a_3,a_4,a_5)=(.191,.091,.044).
$$

Since $w_{\min}\le1$ and $-\log\theta_i\ge 2^d(1-\theta)p/\ln2$, the last two terms on the left of (1) are at least $c a_d w_{\min}$. For $0\le v\le.6$, $\delta-cv$ decreases with $\theta$ on our interval by differentiation. We may therefore test

$$
 L+G+.477 a_d w_{\min}>.6781, \tag{2}
$$

using $-\log(5/8)<.6781$. The same monotonicity is used for $d=2$ with a different $v$.

## 3. Two generators

Label the generators $S,T$. Use upper bounds $r,s$ on the probabilities of $T\setminus S,S\setminus T$ being contained in $Z$ respectively. As in the two-thirds proof, when both differences have nonprivate points, both bounds can be $.4$. If $S\setminus T$ is private, $T\setminus S$ must contain a point in $j\ge1$ other generators. Otherwise maximality forces the pair to be an isolated component with a common point. The collision argument gives

$$
 r=b\,2^{-j},\qquad s=1/2+(b/4)(1-2^{-j}).
$$

Indeed rows missing $S$'s private point are separated into rows meeting $S\cap T$ and those disjoint from it. The first contain the entire intersection by maximality. Adjoining $S$ is injective within each group, and a lost image requires the disjoint row to contain $T\setminus S$, allowing at most $(1-2^{-j})2^{t-2}$ losses. Thus we need only the pairs $(.4,.6)$ and $(.2,.7)$ in either order.

Write $x=\max x_j$, $f$ for binary entropy, $u=\sqrt{x(1-x)}$. Take the first named generator to have weight $x$. Instead of $G$ in (1) use

$$
 G'=f(x)-v f(xr/v),\qquad v=xr+(1-x)s .
$$

Indeed distribute the joint containment event between the two generators in proportions $\beta=xr/v$ and $1-\beta$. Jensen gives $q_i>\beta^r2^{-h_S}+(1-\beta)^s2^{-h_T}$, and weighted arithmetic-geometric mean gives the same lower bound on the weighted entropy as above with $G'$.

The earlier selection bit has the smaller weight $w_- = 1-x+u$, and the later one has weight $w_+=x+u$. Let $y$ be the probability that the earlier bit is zero. Conditional on that event the later bit is zero with probability $p/y$. Dropping other conditioning gives

$$
 \sum w_jz_j\ge w_-(1-f(y))+w_+y(1-f(p/y)).
$$

Use continuity at zero. The tangent at $.08$ gives $1-f(v)\ge.875-3.524v$. Minimizing in $y$ using $\max_y(f(y)-ty)=\log(1+2^{-t})$ yields

$$
 \sum w_jz_j\ge w_-\big[1-\log(1+2^{-.875w_+/w_-})\big]-3.524w_+p.
$$

Here $w_+\le(1+\sqrt2)/2<1.208$. The linear loss after multiplication by $c$ is covered by $-\log\theta_i$ since $3.524(1.208)c\le4(1-\theta)/\ln2$ at both endpoints.

Put $t=\sqrt{(1-x)/x}$ and $z=\min(2.8,.875/t)$. The bracket above is at least $z/2-.6932z^2/8$, since $\ln\cosh v\le v^2/2$. Multiplying this lower bound by $w_-$ gives a number between zero and $.875w_+/2<.6$. The checker verifies

$$
 1-2u+G'+.477w_-(z/2-.6932z^2/8)>.6781.
$$

On each of 256 equal intervals of $0\le t\le1$, $u=t/(1+t^2)$ and $w_-=(t+t^2)/(1+t^2)$ increase, while $x=1/(1+t^2)$ and $z$ decrease. The quadratic increases on $[0,2.8]$. The function $(R+S)f(R/(R+S))$ increases separately in both arguments, so upper bounds for $R=xr$ and $S=(1-x)s$ suffice for the subtracted term.

## 4. Bounds from the inclusion order of shared points

For each generator $S$ write $C_S$ for all its nonprivate points. Use the preorder of the mask defined by $S\preceq T$ when $C_S\subseteq C_T$, putting $m_S=\#\{T:S\preceq T\}$ including $S$. For a generator with a private point, its omission probability is at most $1/2+b/2^{m_S}$. To see this, adjoin $S$ to the rows omitting its private point. Those containing any other generator above $S$ in the preorder already contain $C_S$, so the map is injective on those rows. At most $2^{t-m_S}$ other rows omit its private point.

* If $C_S,C_T$ are incomparable, then $r_{ST}\le b$.
* If $C_S\subsetneq C_T$, the difference $S\setminus T$ is private and nonempty. A point in $C_T\setminus C_S$ lies in at least $\max(2,m_T)$ generators. Thus

$$
r_{ST}\le1/2+b/2^{m_S}+b/2^{\max(1,m_T-1)}.
$$

* If $C_S=C_T$ and $k$ generators have this same core, both differences are private. Then

$$
r_{ST}\le\min\left(1+2b/2^{m_S},\ \frac{2(2^{k-1}-1+b)}{2^k-1}\right).
$$

Indeed if the remaining generators give $N$ unions and $N'$ projections off this core, then $l=N+(2^k-1)N'$. Each nonempty choice from the $k$ generators leaves exactly $N'$ options distinguished from all other choices by the private points. A private point is omitted $N+(2^{k-1}-1)N'$ times, and $N\le 2^{t-k}$ gives the bound.

The cores cannot all coincide. By maximality this would preclude an outside generator meeting the common core and hence give an entire component with a common point.

## 5. Three generators and the loss in Jensen's inequality

For $d=3$, the three pair sums $r_{ST}$, in decreasing order, are bounded coordinatewise by one of

$$
 (1.1,1,1),\qquad(1.2,.9,.9),\qquad(1.1,1.1,.8).
$$

For three distinct cores this follows from Section 4. In the chain case the least core gives two bounds of $1$. Otherwise at least two cores are incomparable.

Suppose two cores coincide, say $C_S=C_T=C$, with remaining generator $U$. If $C_U$ is incomparable with $C$, both cross pairs have sum at most $.8$. If $C_U$ is strictly smaller, adjoining $U$ is injective on all rows omitting its private point. Indeed its core is present when either $S,T$ is selected, and absent otherwise by maximality of the mask. These groups remain distinguishable by private points of $S,T$. Thus the private omission probability of $U$ is at most $1/2$, giving both cross sums at most $.9$.

If $C_U$ is strictly larger, take a point of $C_U\setminus C$ belonging to $j\ge1$ generators other than $U$. A private point of $S$ has omission probability at most $1/2+(b/8)(1-2^{-j})$. Indeed adjoining $S$ to rows missing this point is injective separately according as they contain $C$ or miss $C$ entirely. These are the only possibilities by maximality. For a collision, the row containing $C$ cannot use $T$ by its private point, so uses $U$. The other row uses none of $S,T,U$ and already contains $U\setminus C$, giving at most $(1-2^{-j})2^{t-3}$ such rows. The same estimate holds for $T$. With $j=1$ this gives bounds $1.1,.95,.95$. For $j\ge2$ it gives $1.2,.8,.8$.

Here we use a second preorder. On each sampled row, the relation $R_k\subseteq R_j$ from Section 2 implies that **at least one $D_j$ equals either $x_j$ or $1$**. Indeed a minimal equivalence class of the missing sets either is a singleton, has size three, or has size two. In the last case the remaining set is either above that class or incomparable with it.

Let $\alpha=.64$ and $g(x)=\log(\alpha/x)+(x/\alpha-1)/\ln2\ge0$. With $X\ge Z'\ge Y$ denoting the three sorted weights $x_j$, put $r=XZ'$, $s=XY$, $t=Z'Y$. By rearrangement,

$$
 A\le A_0=1-\min(.9r+s+t,\ .8r+1.1(s+t),\ .9(r+s)+1.2t).
$$

Retaining the tangent remainder from the preceding preorder gives

$$
 G\ge-\log\alpha+\frac{1-A_0/\alpha}{\ln2}
       +\min\big(Yg(1),\min_j x_jg(x_j)\big).
$$

The checker verifies (2) with this bound. Start with $1/3\le X\le1$, $0\le Y\le1/3$, bisecting alternate coordinates. On $X\in[a,b']$, $Y\in[c',d']$, intersect $[1-b'-d',1-a-c']$ with $[c',b']$ to enclose $Z'$. Use lower endpoints for the products in $A_0$ and for $w_{\min}=\sqrt Y\sum\sqrt{x_j}$. Use $L=\sum_{j<k}(\sqrt{x_j}-\sqrt{x_k})^2$, bounding each difference below in sorted order by the positive part of the difference of the nearer endpoints. For each $g(x_j)$ take the point of its interval nearest $\alpha$. All rectangles terminate by depth 16.

## 6. A variance inequality

For any $d\ge2$ put $V=\sum_j(x_j-1/d)^2$. Then

$$
 L=d-B\ge(d-1)V.
$$

Maximize $B+(d-1)V$ on the probability simplex. The maximizer has no zero entry because moving a little mass to it gives a positive gain of square-root order. At an interior maximum, $2(d-1)x_j+\sqrt B/\sqrt{x_j}$ is constant, so there are at most two distinct entries. The uniform case is immediate. If the square roots are $a,b'$ with multiplicities $k,d-k$, then

$$
 L=k(d-k)(a-b')^2,\qquad V=\frac{k(d-k)}d(a^2-b'^2)^2.
$$

Cauchy gives $(a+b')^2\le1/k+1/(d-k)\le d/(d-1)$, proving the assertion. Also

$$
 w_{\min}\ge1-L/d-\sqrt{(d-1)L/d}.
$$

Indeed the mean square-root coordinate is $\sqrt B/d$, the sum of squared deviations is $L/d$, and the least one differs from that mean by at most $\sqrt{(d-1)L}/d$. Multiply by $\sqrt B\le\sqrt d$ in the error term.

## 7. Four and five generators

The verifier enumerates the core preorders in Section 4 on four or five labelled generators. Represent a preorder by the sets $P_i$ of indices above or equal to $i$. To add a new element, choose the old elements below it and those above it, allowing overlap. They must be downward and upward closed respectively, and every element in the first must be below every element in the second. These are the necessary and sufficient conditions for transitivity. Excluding the constant preorder gives 354 and 6,941 cases respectively.

Let $M$ have diagonal one and off-diagonal entries half the corresponding upper bounds in Section 4, so $A\le x^\top Mx$. Put

$$
 r_i=\frac1d\sum_j M_{ij},\quad a=\frac1d\sum_i r_i,\quad
 l=2\sqrt{\sum_i(r_i-a)^2},\quad
 h=\max_i\sum_j |M_{ij}-1/2|.
$$

Expanding around uniform gives $A\le a+l\sqrt V+hV$ by Cauchy and $2|uv|\le u^2+v^2$, since subtracting the all-$1/2$ matrix does not change the quadratic term on zero-sum deviations. Thus the left side of (2) minus $.6781$ is bounded below by $PL-Q\sqrt L+R$ where, with $\mu=.477a_d$,

$$
\begin{aligned}
 P&=1-\mu/d-h/((d-1)a\ln2),\\
 Q&=\mu\sqrt{(d-1)/d}+l/(a\sqrt{d-1}\ln2),\\
 R&=\mu-\log a-.6781.
\end{aligned}
$$

Here we used the tangent to $-\log$ at $a$ and Section 6. The verifier checks $P>0$ and $4PR>Q^2$ in every case.

## 8. Six or more generators

Every pair sum in Section 4 is at most $1.1$ except possibly pairs forming an equal-core class of size exactly two. Such a pair has bound $1.2$, and any pair joining it to another class has bound at most $1$. For the latter, if the outside core contains the pair's core then the smaller one has $m_S\ge3$. If the outside core is smaller it is contained in both, again with $m_S\ge3$.

For each size-two class of total weight $y$, allow the extra $.1y^2/4$ and subtract $.1y(1-y)/2$ for cross pairs, charging each such pair at most twice at half weight. Relative to using $1.1$ everywhere, the total adjustment is at most

$$
 .1\sum_y(3y^2/4-y/2)\le .1 V .
$$

Indeed only one class can have $y>2/3$. Its term inside the sum is at most $(y-1/2)^2$, and $(y-2/d)^2\le(2-4/d)V$ by Cauchy on centered coordinates. For $d\ge6$, $(y-1/2)^2\le(y-2/d)^2/(2-4/d)$ since the ratio $(y-1/2)/(y-2/d)$ increases up to $1/(2-4/d)$ at $y=1$.

Consequently

$$
 A\le .55+.45/d+.55V\le 5/8+.55L/(d-1)\le(5/8)2^L.
$$

Thus (1) follows even without the entropy correction. This finishes the proof.

## Arithmetic and verification

Run `python3 -IB check_five_eighths.py | diff -u five_eighths_checks.txt -` in this directory with assertions enabled. The checker uses rational numbers, enclosing square roots via integer square root on a grid of denominator $10^{10}$. For logarithms it extracts powers of two and applies $2\sum_{j=1,3,\ldots,21}u^j/j$ to $u=(x-1)/(x+1)$ on $1\le x\le2$. The tail is between zero and $2u^{23}/(23(1-u^2))$. All enclosures are rounded outward. The program verifies the numerical implications, with the mathematical reductions above and the earlier comparison as inputs.

The argument leaves the proposed one-half bound open in general. For the scope of a stronger asymptotic target, see [the construction for connected omissions](vanishing-fraction.md).
