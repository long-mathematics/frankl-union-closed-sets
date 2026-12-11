# Entropy inequalities retaining the multiplicities of projected rows

All logarithms are natural. Let $\mathcal R$ be $L$ distinct subsets of
$[n]$, with the empty set excluded. Let $d_i$ be the number containing
$i$ and let $e_i$ be the number of pairs differing only at $i$. Assume
$$
 e_i\ge e\ge2,\qquad d_i\le k,\qquad q=L-k\ge k.
$$
No union closure is assumed in this entropy statement. Union closure is
used separately to constrain the possible outputs.

Give each member of $\mathcal R$ weight one and give the empty set weight
$c\ge0$. Put $N=L+c$. Let $X,X'$ be independent samples from the normalized
weights and put $Z=X\cup X'$. Then
$$
NH(X)=N\log N-c\log c,
$$
with $0\log0=0$.

Fix a set $P$ of $p$ coordinates to reveal first. Choose an integer
$a\ge e$ and an integer price $\lambda\ge0$. The recursion below produces
a certified constant $D(n,L,k,e,p,\lambda,a)$ for which
$$
\begin{aligned}
N^2H(Z)\ge{}&
N^2H(Z_P)+\phi(q+c)N\bigl(H(X)-H(X_P)\bigr)\\
&+2.24e\sum_{i\notin P}(k-d_i)
+D(n,L,k,e,p,\lambda,a)
-\lambda\sum_{i\notin P}(a-e_i)_+ ,
\end{aligned} \tag{1}
$$
where $\phi=(1+\sqrt5)/2$. Setting $p=0$ removes the prefix terms.
The implementation defaults to $a=e+2$. The constant is in units of
$N^2H(Z)$.

## The scalar inequality and two additive contributions

For a fixed coordinate reveal order, let $u$ and $v$ denote the posterior
absence probabilities given the two independent input histories.
The Chase–Lovett inequality gives
$$
h(uv)\ge\frac\phi2\bigl(uh(v)+vh(u)\bigr).
$$
Conditioning on both histories gives a lower bound for the entropy of
the union bit conditional on its own history. Independence makes the
scalar contribution at coordinate $i$ equal to at least
$\phi N(q+c+k-d_i)H(X_i\mid X_{<i})$ after multiplication by $N^2$.

Conditioning on all other coordinates leaves $e_i$ ordinary edges.
Each contributes $2\log2$ to the unnormalized conditional entropy.
Adding weight at the empty row cannot decrease the unnormalized entropy
of any split. Therefore
$$
NH(X_i\mid X_{<i})\ge2e_i\log2\ge2e\log2.
$$
The coefficient $2\phi\log2$ exceeds $2.24$, proving the degree term
in (1).

There is a separate contribution from deterministic absences.
When $u=1$, the scalar inequality leaves slack
$(1-\phi/2)h(v)$. Either input can give this event, and the overlap has
zero entropy. Suppose the reveal has $d$ splitting history classes with
ordinary weights $(u_l,v_l)$, where $u_l$ counts absent rows. Put
$b=\sum_lu_l$ and
$$
C(u,v)=(u+v)\log(u+v)-u\log u-v\log v.
$$
At least $(q-b)_+$ ordinary rows have deterministic absence at this reveal.
The extra empty weight preserves those absences and cannot decrease the
split entropies. Thus the additional contribution is at least
$$
 (2-\phi)(q-b)_+\sum_{l=1}^dC(u_l,v_l). \tag{2}
$$
This contribution and the degree term are additive, since the first is
slack beyond the scalar inequality and the second improves its scalar
coefficient.

## Choosing the reveal order backwards

Repeatedly delete a coordinate outside $P$ with the fewest edges among
the distinct projected ordinary rows. Give each projected row its actual
number of ordinary preimages. Read the deletions backwards to obtain
the reveal order.

Immediately before a deletion, let $s$ be the number of retained
coordinates, $L-j$ the number of distinct projected rows, $d$ the chosen
edge count, and $x$ the preceding deletion's edge count. At the first step
$x=0$. The sum of the excess weights above one is exactly $j$.

At least $x$ current projected vertices have weight at least two.
Indeed each pair merged at the preceding deletion gives a distinct
current vertex with at least two ordinary preimages.

For any retained direction, the sum of the smaller weights at its
two endpoints cannot decrease when another coordinate is deleted.
Writing the four possible weights on those two coordinates as
$w_{00},w_{10},w_{01},w_{11}$, the needed inequality is
$$
\min(w_{00}+w_{01},w_{10}+w_{11})
\ge\min(w_{00},w_{10})+\min(w_{01},w_{11}).
$$
Zero weights allow missing vertices. Initially this sum equals the
ordinary directional edge count $e_i$. Immediately before the preceding
deletion, the current direction had at least $x$ distinct edges, by the
greedy rule. Consequently the chosen split weights satisfy
$$
\sum_l\min(u_l,v_l)\ge\max(e_i,d,x).
$$

Choose
$$
r=\max(d,x,\min(a,e_i)).
$$
It belongs to the integer interval
$\max(e,d,x)\le r\le\max(a,d,x)$. Moreover
$$
 r\le b\le j+2d-r,\qquad 2r\le j+2d,\qquad
 (a-r)_+\le(a-e_i)_+ . \tag{3}
$$
The upper bound for $b$ uses the fact that the $2d$ split endpoints have
total weight at most $j+2d$, and their present weight is at least $r$.

## Bounding the entropy of the split weights

Choose integers $1\le a_l\le\min(u_l,v_l)$ with sum $r$.
Reducing $v_l$ to $a_l$ decreases the entropy. Put
$z_l=u_l-a_l$, $t=b-r=\sum_lz_l$, and
$$
G(a,z)=C(a+z,a)-2a\log2.
$$
The function $G$ is nonnegative. For fixed $z$, it is nondecreasing in
$a$, since its derivative is
$$
\log\frac{(2a+z)^2}{4a(a+z)}\ge0.
$$
The function $g(z)=G(1,z)$ is increasing and concave, and $g(0)=0$.

The absent split endpoints use $b-d$ excess units. Thus at most
$j-(b-d)$ of the $x$ known nonsingletons can lie outside those endpoints.
At most $r-d$ indices have $a_l>1$. It follows that at least
$x-j+t$ indices have $z_l>0$. If $t>0$, at least one index is positive
in any case. Concavity implies that the sum of $g(z_l)$ is minimized
by assigning one unit to every required positive index except one and
putting all remaining units at that last index. With
$$
w=(x-j+t-1)_+,
$$
we obtain
$$
\sum_l C(u_l,v_l)
\ge (r-w-1)C(1,1)+wC(2,1)+C(1+t-w,1). \tag{4}
$$
Here $0\le w<d\le r$ and $t\ge w$, so all the displayed coefficients
are nonnegative. The same expression is valid for $t=0$.

For $d=1$ there is a stronger direct bound $C(b,r)$, since the single
present split weight is at least $r$.

For fixed $j,d,x,r$, minimize (2) over $b$ using
$B=\min(q,j+2d-r)$. In the case $d=1$, the product
$(q-b)C(b,r)$ is concave on $[r,B]$, so its minimum occurs at an endpoint.
For $d\ge2$, the expression in (4) is increasing and concave on each
side of $b=j+r+1-x$. Its product with $q-b$ is likewise concave on
each of those intervals. Hence one need only test
$$
 b=r,\qquad b=B,\qquad b=\min(B,j+r+1-x). \tag{5}
$$
If an admissible $b$ exceeds $q$, the bound is zero, already represented
by $B=q$.

## Cumulative identifications from directional edge counts

Define
$$
f(t)=\frac{2t-1}{1+\log_2t}\quad(t\ge1),\qquad f(0)=0.
$$
A family of $M$ Boolean vertices with directional edge counts $r_i$
satisfies
$$
\sum_i f(r_i)\le M-1. \tag{6}
$$
A proof can be given by downward coordinate compressions.
Compression preserves the edge count in its own direction and cannot
decrease another directional count, since two initial segments of
binary fibers intersect in the smaller of their sizes.

For a downset link $\mathcal L$ of size $t$ and $z\in[0,1]$,
$$
\sum_{A\in\mathcal L}z^{|A|}\ge t^{\log_2(1+z)}.
$$
Induct on a split into two downsets of sizes $a\ge b$.
With $\theta=\log_2(1+z)$, the needed scalar inequality is
$1+zv^\theta\ge(1+v)^\theta$ for $v=b/a\in[0,1]$.
Equality holds at the endpoints, and the derivative has at most one
sign change, from positive to negative. Integration in $z$ gives
$$
\sum_{A\in\mathcal L}\frac1{|A|+1}
\ge\int_0^1t^{\log_2(1+z)}\,dz=f(t).
$$
Summing over links counts each nonempty member of a downset once,
proving (6). Monotonicity of $f$ follows from its integral expression.

After deleting $h$ coordinates, downward-compress separately within
each remaining fiber on those $h$ coordinates. Each fiber is a downset,
contains one empty mask, and has preserved or increased directional
edge counts. Sharing each nonempty mask equally among its points gives
a total contribution of exactly the number of identifications $j$.
If one direction has edge counts $a_1,a_2,\ldots$ in separate fibers,
then
$$
\sum_\ell f(a_\ell)\ge f\left(\sum_\ell a_\ell\right).
$$
This follows by integrating
$\sum_\ell a_\ell^\theta\ge(\sum_\ell a_\ell)^\theta$ for
$0\le\theta\le1$. Every deleted direction still has at least its
original $e$ edges. Therefore
$$
 j\ge h f(e). \tag{7}
$$
The implementation verifies (7) with the exact integer comparison
$2^{(2e-1)h}\le(2e)^j$.

## Allowed transitions

At state $(s,j,x)$, an actual greedy deletion satisfies all of the following.

- The projected support after the deletion fits in dimension $s-1$, giving
  $L-j-d\le2^{s-1}$.
- At least $e$ original edges remain in the weighted split counts, giving
  $2e\le j+2d$.
- Every edge in a retained direction has at most two preimages as an edge
  under one deletion, giving $2d\ge x$.
- Equation (7) gives $j+d\ge(n-s+1)f(e)$.
- Each edge has a distinct present endpoint and $d_i\le k$, giving $d\le k$.

For an upper bound on all edges of a support of size $t$, use
$V(0)=V(1)=0$ and
$$
V(t)=\max_{1\le u\le t/2}\bigl(V(u)+V(t-u)+u\bigr).
$$
Splitting on a nonconstant coordinate proves this by induction.
The chosen direction has the fewest edges among $s-p$ free choices,
hence $(s-p)d\le V(L-j)$. Equation (6) further gives
$$
(s-p)f(d)\le L-j-1,
$$
checked without logarithms by
$2^{(2d-1)(s-p)}\le(2d)^{L-j-1}$.

## The recursion and exact arithmetic

For every allowed $d$, test the integers
$\max(e,d,x)\le r\le\max(a,d,x)$ satisfying $2r\le j+2d$.
Use the minimum of (2), evaluated by (4)–(5), add the price
$\lambda(a-r)_+$, and add the value at $(s-1,j+d,d)$.
Take the minimum over the allowed transitions.
The terminal value is zero if $j\ge q$ or $s=p$.
Starting at $(n,0,0)$ gives a lower bound for the sum of the deterministic
absence contributions plus the actual price in (1), by (3).
This proves (1).

The implementation uses the lower rational coefficient
$0.3819660<2-\phi$ and outward rational logarithm bounds at scale
$10^{14}$. It reduces integer logarithms to $2\operatorname{atanh}z$
with $0\le z\le1/3$, floors twenty positive terms, and allows twenty
units for their rounding plus one unit for the tail. All coefficients
in (4) are nonnegative, so replacing its three entropy terms by lower
bounds preserves validity. The final value is rounded down to an integer.
No floating-point arithmetic is used in the recursion or its replay.

For a fixed minimum family size in the earlier calculation, take
$L=m-n-2$, $k=(m-1)/2-n$ and $e=2$. In the capped-degree induction,
take $L=m-n-2$, $k=D-n$ and the edge floor supplied by the capped-degree
lemma. The implementation accepts these parameters independently.

If each direction of the full family has at least $e+3$ edges, at most
one of those edges starts at a marked row. Every other edge is internal
to $\mathcal R$ or goes from an ordinary row to a marked row.
Consequently the price with $a=e+2$ is bounded above by
$\lambda\sum_aW_{a,a+1,a+1}$. In an antichain the boundary consists
exactly of the two extensions of each residual $(n-2)$-set, so the
price is at most $2\lambda F_{n-2}$.
