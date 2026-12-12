# Large restrictions with comparable generators

Research draft for independent review · 12 December 2026 · [Numerical check](check_comparisons.py) · [Transcript](comparison_checks.txt)

The [subsequent strict half proof](comparable/README.md) strengthens both results below, including the equality case.

For $a$ rows and $g$ generators, one strict comparison gives $a<(21/40)2^g$, and two or more give $a\le 2^{g-1}$. Count each pair $A\subsetneq B$ of generators once, including non-covering pairs. The [general five-eighths bound](five-eighths.md) applies to antichains as well.

## Two or more strict comparisons

This note uses the stable-family reduction and the two-thirds theorem of [Restrictions and union fibres](frankl-restrictions.pdf). Write $g$ for the number of union-irreducible generators in a restriction retaining at least half the rows of a strict counterexample, including the empty row.

### Reduction

The ratios of row count to selection count multiply over components of intersecting generators. By the stable-family reduction, one component admits a random stable family satisfying (1) of the two-thirds note. That component has ratio below $2/3$ by its proof. A comparison in any other component gives ratio at most $3/4$ there by discarding selections containing both comparable generators. Thus all comparisons must lie in the component satisfying (1) if the total ratio is above $1/2$.

In that component let $t$ count generators and $l$ count distinct unions. If $l>2^{t-1}$, the comparability graph on generators has more than half its vertex subsets independent, because each union is represented by an antichain. A triangle, a four-vertex path, a two-edge star disjoint from an edge, or three disjoint edges have independent fractions $1/2,1/2,15/32,27/64$ respectively. None can occur even as a non-induced subgraph. A connected graph avoiding triangles and four-vertex paths is a star or an isolated vertex. If there are at least two comparisons, only one star with $k\ge2$ leaves, or two disjoint edges, can remain after removing isolates. Transitivity orients a star uniformly. We treat both cases below.

### A weighted pair bound

Write $q_i,h_S,W$ as in the two-thirds proof, with all logarithms base two. Let $L$ count the ideals of the generator poset and $\delta=\log(L/l)$. We will assign weights $w_S$ to minimal generators (atoms) with sum $\log L$. Let $D=\sum_{S\ni i}w_S$ over the atoms at $i$. The weights below satisfy $q_i\le2^{-D+\delta}$ by counting uniform ideals.

Consider distinct incident atoms $S,T$ with $w_S\ge w_T\ge1$. Write $w=w_S/w_T$, and let $r,s$ bound the probabilities of $T\setminus S,S\setminus T$ being contained in the stable row, respectively. Splitting the mass on rows containing both generators in proportions $x,1-x$ gives, as on page 7 of the two-thirds note,

$$
 xh_S+(1-x)h_T>D-\delta+(1-r)x\log(1/x)+(1-s)(1-x)\log(1/(1-x)).
$$

For any $0<x<1$ write $u=\sqrt{x(1-x)}$. If $r,s\le b$ then the gain in the last two terms is at least $4(1-b)u^2$, by binary entropy. If $r\ge s$, the gain is at least $(4(1-r)+(r-s)/\ln 2)u^2$. Write $c u^2$ for either lower bound.

Since $D\ge w_S+w_T$,

$$
 D-\frac{D}{w_S+w_T}\big(\sqrt{w_S x}+\sqrt{w_T(1-x)}\big)^2
 \ \ge\ (\sqrt{w(1-x)}-\sqrt x)^2 .
$$

Consequently, if

$$
 \Phi=(\sqrt{w(1-x)}-\sqrt{x})^2+c u^2\ge\delta \tag{A}
$$

throughout the interval, taking $x$ proportional to $w_S/h_S^2$ and $1-x$ to $w_T/h_T^2$ yields

$$
 \frac{w_S}{h_S}+\frac{w_T}{h_T}<\frac{w_S+w_T}{D}.
$$

Summing over the pairs at a point gives $\sum w_S/h_S<1$ whenever at least two atoms meet there.

Two elementary bounds will be convenient. Put $y=1-x$. Since $u^2=y-y^2$, we have $y\ge u^2$ and $y\ge2u^2-1/8$ (expand $(y-1/4)^2$). Expanding $\Phi$ and completing the square in $u$ gives

$$
 \Phi\ge 1-\frac{w}{w-1+c},\qquad
 \Phi\ge 1-\frac{w-1}{8}-\frac{w}{2(w-1)+c}.
 \tag{B}
$$

### One star with at least two leaves

There are $L=(1+2^k)2^{t-k-1}$ ideals. Thus $\delta<\eta=\log(1+2^{-k})\le\log(5/4)<.322$. Isolated vertices of the comparability graph receive weight one. If the center is the least element in the star, give it weight $w_*=\log(1+2^k)$. If it is greatest, give one distinguished leaf weight $w_*=1+\eta$ and every other leaf weight one. In both cases the weights sum to $\log L$.

A uniform ideal is the product of independent choices on isolated vertices and a uniform ideal on the star. For a least center the chance to omit it is $1/(1+2^k)$. For a greatest center the chance to omit $j\ge1$ specified leaves is $2^{k-j}/(1+2^k)$. Thus at every point the chance to omit its incident atoms is at most $2^{-D}$. This proves the stated estimate for $q_i$ and gives $q_i<.625$ for points in atoms.

In a pair of incident atoms use $c=1.5$ at first. If both weights are one, (A) holds since $\Phi=1-2u+1.5u^2\ge.375$. For a greatest center and the exceptional weight, $1\le w\le1.322$. The second expression in (B) with $c=1.5$ is concave there and above $.322$ at both endpoints.

For a least center and the exceptional weight, $w=k+\eta$. The bound on omission at points of that center is $q_i<2^{-k}\le1/4$. We may therefore use $r=.625,s=.25$, giving $c=2$ since $\ln2<3/4$. For $k=2$ the second bound of (B) gives $\Phi\ge1/2-(w-1)/8>.334$. For $k\ge3$ the first gives $\Phi\ge1/(w+1)>\eta$. Indeed $\eta\le2^{-k}/\ln2$, $w+1<k+2$, and $k+2<2^k\ln2$ for $k\ge3$ by induction. This proves all pair constraints.

Every unit-weight atom has $h_S>1$. If it meets another atom this follows from $h_S>D-\delta$. A unit-weight leaf has $q_i<1/2$ on all its points. For any remaining atom meeting no other atom, connectedness of the generator intersection graph gives an intersection with a nonminimal generator in the star. For a least center this yields $q_i<(1+2^{k-1})/2^{k+1}<1/2$ by omitting both that atom and the upper leaf. For a greatest center, omitting the atom and the center gives $q_i<1/2$.

Use $\gamma_S=w_S/h_S$ on atoms, with the exception that the distinguished atom receives $\gamma_S=1$ if it meets no other atom. Use zero on nonminimal generators. The load constraints are satisfied by the preceding argument. In the exceptional case $h_S>w_*-\delta$ for the distinguished atom, so $\sum\gamma_S h_S>\log L-\delta=\log l$. Otherwise the sum is $\log L$ and all loads are strict, allowing a common increase. Both alternatives contradict (1) and (3) of the two-thirds note.

### Two disjoint edges

Write the relations as $A\subsetneq B$ and $C\subsetneq D'$. Here $L=9\cdot2^{t-4}$ and $\delta<\log(9/8)<.17$. Give $A,C$ weight $\log3$ each, and give each of the remaining $n=t-4$ atoms weight one. Again the chance to omit all incident atoms is $2^{-D}$ by the independent choices. All points of atoms have $q_i<9/16$. This gives $c=7/4$ in (A), so the first bound in (B) gives $\Phi\ge(3/4)/(w+3/4)>.31$. The pair constraints follow. A unit-weight atom meeting no other atom meets $B$ or $D'$ by connectedness, giving $q_i<(1/2)(2/3)(9/8)=3/8$ there and $h_S>\log(8/3)$.

Use the same packing rule, giving an exceptional weight $\gamma_S=1$ to each of $A,C$ meeting no other atom. Unless both are exceptional, the previous argument finishes. If both are exceptional the loss is less than $2\delta$. When $n=0$, $8<l\le9$ forces $\delta=0$, which already suffices. For $n>0$ we can recover more than $\delta$ on the unit-weight atoms.

Indeed if $d\ge2$ unit-weight atoms meet, then for each pair the weighted splitting gives

$$
 xh_S+(1-x)h_T>d-\delta+(7/4)u^2\ge(d+.26)(1/2+u).
$$

The last inequality follows by taking $u=1/2$, where the difference is $.4375-.26-\delta>0$, since the difference is decreasing for $0\le u\le1/2$. Taking $x$ proportional to $1/h_S^2$ and summing over pairs gives $\sum1/h_S<d/(d+.26)$. At any point belonging to just one unit-weight atom, its $h_S$ exceeds $1+.26/n$, either by meeting another atom elsewhere or by the bound $\log(8/3)$. We may therefore multiply the unit-atom coefficients by $1+.26/n$, gaining $.26>\delta$ in the entropy inequality. This finishes the contradiction.

## Exactly one strict comparison

**Further bound.** If there is exactly one strict comparison then the fraction of selections giving distinct unions is less than $21/40$. In fact, in the component satisfying (1) it suffices to rule out $l/2^t\ge21/40$. A comparison outside that component already gives the strict half bound by the reduction above.

### Giving the lower atom the unused entropy

Write $A\subsetneq B$ for the comparison and call the $n=t-2$ remaining generators ordinary. There are $L=3\cdot2^n$ order ideals. Suppose $e=l/L\ge7/10$. Give every ordinary generator unit weight, $A$ weight $w=\log(3e)$, and $B$ weight zero. The sum is exactly $\log l$. Relative to the order-ideal packing, the entire entropy deficit $\log(L/l)$ is charged to $A$. We show that $\gamma_S=w_S/h_S$ has strict loads. A common scaling then contradicts (1) and (3) in the two-thirds note.

At a point in $A$ with $d$ ordinary incident generators, the omission probability satisfies $q_i\le2^{-d}/(3e)=2^{-d-w}$ by counting ideals. At a point of $B\setminus A$ the bound is $2^{1-d}/(3e)<2^{-d}$. Thus all positive-weight generators there have conditional entropy exceeding the total weight at the point. In particular the reciprocal packing has strict load throughout $B$.

It suffices to check masks maximal by inclusion **among all generators**. If a maximal mask is off $B$, it consists of $d\ge2$ ordinary generators by connectedness. No point of $B$ belongs to all $d$. We have $q_i\le2^{-d}/e$. Throughout the support of the ordinary generators each nonprivate point has omission probability at most $1/(3e)\le10/21$. A point in at least two ordinary generators in fact has $q_i\le 1/(4e)\le5/14$.

### At least three ordinary generators through the point

We use the simultaneous bound of pages 4–6 of the two-thirds note. The core of an ordinary generator consists of its nonprivate points, counting incidences with $A,B$ as well. For two such generators $S,T$, let $R_{ST}$ be the sum of the probabilities that the two differences are contained in the random stable row. The following rational bounds replace those in the note.

* Incomparable cores give $R_{ST}\le20/21$.
* Equal cores give $R_{ST}\le 2(1+1/(2e))/3\le8/7$. Indeed the two private differences distinguish the four possibilities with counts $k,k',k',k'$, and now $k\le L/4$ by counting ideals on the other generators.
* For a strictly smaller core, adding its generator to rows already containing the larger one and missing a private point of the smaller one is injective. There are at most $L/4$ rows missing both generators. Thus $R_{ST}\le 1/2+1/(8e)+1/(3e)\le97/84$.
* When the smaller core lies in all $d$ cores, the count $L/4$ improves to $L/2^d$ since one can use any other incident generator for the injection. Hence for $d\ge3$ the pair sum against a strictly larger core is at most $1/2+1/(16e)+1/(3e)\le179/168$.

For positive weights $x_j$ summing to one, put

$$
 P=\sum_j x_j^2+\sum_{j<k}x_jx_k R_{jk},\qquad
 Q=\left(\sum_j\sqrt{x_j}\right)^2,\qquad V=\sum_j(x_j-1/d)^2.
$$

The simultaneous estimate gives $\sum x_j h_j>d+\log e-\log P$. We seek $P\le e(1+(\ln 2)(d-Q))$, which implies $\sum x_j h_j>Q$. Taking $x_j$ proportional to $h_j^{-2}$ then proves the reciprocal bound.

Always $P\le P_0=97/168+(71/168)(1/d+V)$. This suffices at $d\ge4$ by $d-Q\ge dV/2$. At $d=3$ we have $d-Q\ge2V$ as before, so it suffices that $P\le.7+.966V$. All three cores cannot agree, by maximality of the mask and connectedness. If the three cores have a least one, or two agree and are incomparable with the third, two improved pairs sharing a vertex of weight $x$ have sums at most $179/168$. Using $|x-1/3|\le\sqrt{2V/3}$ gives

$$
 P\le P_0-(15/168)x(1-x)\le.69842+.512V+.0244\sqrt V<.7+.966V .
$$

Otherwise there is an incomparable pair, giving

$$
 P\le P_0-(17/84)\left(1/9-\sqrt{2V/3}/3-V/2\right)
 \le.69577+.524V+.0551\sqrt V<.7+.966V.
$$

Both comparisons follow by completing the square.

### Two ordinary generators through the point

Let the two generators be $S,T$. All their common points lie in these two generators alone by maximality. With $r,s$ bounding the probabilities of the two differences $T\setminus S,S\setminus T$ being contained in the stable row, use the splitting argument of page 7 of the two-thirds note. It suffices to show, writing $v=xr+(1-x)s$, $u=\sqrt{x(1-x)}$ and $f$ for binary entropy,

$$
 1-2u+f(x)-v f(xr/v)>\log(4q_i).
 \tag{C}
$$

The term on the right is at most $\log(10/7)<.515$. We may instead bound the left side below by $1-2u+4cu^2$ with $c=1-r$ when $r=s$, or $c=1-s+(s-r)/(4\ln2)$ when $r\le s$. Here $4c$ corresponds to the coefficient called $c$ in (A).

If both differences contain a nonprivate point, use $r=s=10/21$ and $c=11/21$. The quadratic minimum is $1-21/44>.515$. Both differences cannot be private, since this would isolate the pair. Hence suppose $S\setminus T$ is private.

Adjoining $S$ to rows omitting it gives an injection on each of the two parts according as they contain or miss the shared points. Every collision requires a row missing the shared points but containing $T\setminus S$. If at most a fraction $a$ of the $L/4$ ideals without $S,T$ can produce such a row, we may use $s=1/2+a/(8e)$.

1. If some point of $T\setminus S$ belongs to exactly one other ordinary generator and is outside $B$, use $a=1/2$, $r\le5/14$ and $s\le33/56$. The tangent bound for $r=.375,s=.59375$ on page 7 of the two-thirds note gives (C).
2. If some point of $T\setminus S$ belongs to at least two other ordinary generators, or belongs to $A$, or belongs both to $B$ and another ordinary generator, we have $r\le1/(6e)$ and $s\le1/2+1/(8e)$. We may use $r=.31,s=.68$. For these bounds the left side of (C) has second derivative $1/(2u^3)-(1-rs/v)/((\ln2)u^2)>0$ since $rs/v\ge.31$. At $x=.66$ the value exceeds $.542$ and its derivative is between $0$ and $.003$. The tangent thus gives (C).
3. In the remaining case the nonprivate points of $T\setminus S$ each lie in $B$ and no other generator besides $T$. Use $a=1/3$, $r\le10/21$, $s\le47/84$. We also improve $q_i$. Let $k$ count the unions generated without $S,T,B$, and let $b$ count the additional unions obtained using $B$ but neither $S$ nor $T$. Using no $B$ and independently adjoining $S,T$ to the first $k$ rows produces $4k$ distinct rows. Indeed the points in each difference are untouched by the initial choices and the shared points are also untouched. The extra $b$ rows avoid the shared points, so $l\ge4k+b$. We have $b\le2^{n-2}=L/12$, and $q_i=(k+b)/l\le1/4+1/(16e)\le19/56$. The right side of (C) is now at most $\log(19/14)<.45$. The coefficient $c=1-s+(s-r)/(4\ln2)$ exceeds $.46$, so the lower quadratic has minimum at least $.46$ on $0\le u\le1/2$.

This proves the earlier one-comparison bound. The [subsequent argument](comparable/frankl-strict-half.pdf) excludes the remaining interval $[1/2,21/40)$ and treats equality with multiple comparisons.

## Verification

Run the following command in the directory of the restriction note.

~~~sh
python3 -IB check_comparisons.py | diff -u comparison_checks.txt -
~~~

The check uses the enclosed rational logarithm bounds from the restriction note to test the numerical estimates and the additional convex tangent. It does not certify the structural reasoning or the entropy argument. This is a research draft requiring independent review.
