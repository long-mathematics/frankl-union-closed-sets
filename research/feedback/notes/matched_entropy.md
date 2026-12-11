# Conditional entropy from the multiplicities of projected rows

Let $\mathcal R$ consist of $L$ distinct Boolean rows on $n$ coordinates. Write
$d_i$ for the number containing $i$ and $e_i$ for the number of internal edges
in direction $i$. Assume $2\le e_i$, $d_i\le k$, and $q=L-k\ge k$. Put
$\phi=(1+\sqrt5)/2$. Give each ordinary row unit mass, with extra mass $c\ge0$
at the empty row. The total is $N=L+c$. Take two independent samples $X,X'$
and let $Z=X\cup X'$. Use natural logarithms.

Fix a prefix $P$ of $p$ coordinates, possibly empty. For any integer price
$\lambda\ge0$ the integer $D$ computed below satisfies
$$
\begin{aligned}
N^2 H(Z)\ \ge\ &N^2 H(Z_P)+\phi(q+c) N [H(X)-H(X_P)]\\
 &+4.48\sum_{i\notin P}(k-d_i)+D
 -\lambda\sum_{i\notin P}(4-e_i)_+ .
\end{aligned} \tag{1}
$$
If the ordinary rows exclude the empty row, $NH(X)=N\log N-c\log c$.

For the normalized minimum family in the [151-set manuscript](https://github.com/long-mathematics/frankl-union-closed-sets/tree/main/entropy/finite/universal-frontier/universal151) one has
$L=m-n-2$, $k=(m-1)/2-n$ and $q=(m-3)/2$. Each direction has at least five
full-family edges. At most one starts at a marked row, since any marked
omission other than the one for this direction would admit a proper enlargement
still omitting its own point. None starts at the empty set. Thus the total
price in (1) is bounded above by $\lambda\sum_a W_{a,a+1,a+1}$, counting
edges from ordinary rows to marks. In an antichain this is exactly
$2\lambda F_{n-2}$ since the marks are the top and all coatoms.

## The conditional cost of a deletion

Delete free coordinates in reverse reveal order. At each step take one with
fewest edges among the distinct remaining projected ordinary rows. The weights
at the projected vertices count preimages among the ordinary rows. Do not use
the extra empty mass when choosing the order.

Let $s$ be the current dimension, $L-j$ the current number of distinct rows,
$d$ the number of edges along the chosen coordinate, and $x$ the number at
the preceding deletion, initially zero. Write $(u_l,v_l)$ for the positive
absent and present weights of the $d$ splits, and $b=\sum_l u_l$. Write
$C(u,v)=(u+v)\log(u+v)-u\log u-v\log v$. The scalar conditional inequality
of [Chase and Lovett, Corollary 3.2](https://arxiv.org/abs/2211.11689), applied to independent histories,
contributes at least $\phi(q+c+k-d_i)$ times the unnormalized input
conditional entropy. The latter is at least $4\log 2$ by conditioning on
all other coordinates, so the degree term follows.

There are at least $(q-b)_+$ ordinary rows in classes deterministically
absent. Pairing a deterministic absence with a split gives additional
slack $(1-\phi/2)h(\cdot)$ in either orientation. The extra empty weight
preserves deterministic absences and cannot decrease the unnormalized
entropy of a split. The additional contribution in (1) therefore includes
$$
 (2-\phi)(q-b)_+\sum_l C(u_l,v_l). \tag{2}
$$

Two pieces of information survive from the preceding projection. First,
at least $x$ current vertices have weight at least two. Second, the quantity
$\sum_l\min(u_l,v_l)$ for any surviving direction never decreases under
a projection, since the minimum of sums is at least the sum of minima.
At the preceding step the current direction had at least $x$ edges by the
greedy rule. Hence
$$
\sum_l\min(u_l,v_l)\ge r=\max(d,x,\min(4,e_i)).
$$
There are $j$ total excess units above one per occupied vertex, giving
$r\le b\le j+2d-r$.

## Two lower bounds on the split entropy

Choose integers $1\le a_l\le\min(u_l,v_l)$ with sum $r$. Reduce $v_l$
to $a_l$. Put $z_l=u_l-a_l$, $t=b-r=\sum_l z_l$, and
$G(a,z)=C(a+z,a)-2a\log2$. For fixed $z$ this is nondecreasing in $a$,
because its derivative is $\log((2a+z)^2/(4a(a+z)))$. For fixed $a$
it is increasing and concave in $z$ and vanishes at zero. When $d=1$ there is
only one possible $a_1=r$, giving $\sum_l C(u_l,v_l)\ge C(b,r)$.
Its product with $q-b$ is concave for $r\le b\le q$, so use the endpoints
$r$ and $B=\min(q,j+2d-r)$.

For $d\ge2$, at most $j-(b-d)$ of the $x$ known nonsingletons can
be outside the absent split sides. At most $r-d$ indices have $a_l>1$.
Consequently at least $x-j+t$ indices have $z_l>0$. By concavity and
integrality, first replace each $G(a_l,z_l)$ by $G(1,z_l)$. Then place all surplus above one in a single index, which
gives
$$
 \sum_l C(u_l,v_l)\ge 2r\log2+w G(1,1)+G(1,t-w),\qquad
 w=(x-j+t-1)_+ . \tag{3}
$$
For $t=0$, the right side is $2r\log2$. For $t>0$, (3) follows
by using the lower bound $\max(1,x-j+t)$ on the number of positive $z_l$.
The right side is nonnegative, nondecreasing and concave on each side of
$t=j+1-x$. Its product with $q-b$ is concave on either piece for
$b\le q$. If $b\ge q$ use the zero bound. Thus one need only test
$r$, $B=\min(q,j+2d-r)$, and $\min(B,j+r+1-x)$ for $b$.

## Integer recursion

At state $(s,j,x)$ consider $1\le d\le\min(k,\lfloor(L-j)/2\rfloor)$.
Each projected edge has at most two preimages as an edge, so $2d\ge x$.
The two original edges cannot coincide until $j\ge2$. The next dimension
bounds $L-j-d\le 2^{s-1}$. The cumulative identification inequality in the
rank-entropy manuscript gives $2(j+d)\ge3(n-s+1)$. For completeness, compress
the deleted coordinates downwards inside each remaining fiber. Edge counts
in the deleted directions do not decrease. In the resulting downsets share
each nonempty mask equally among its points. Each deleted point receives at
least two singleton units or one singleton and half a pair. There is one empty
mask per occupied fiber. This proves the claimed inequality.

The edge recurrence $V(0)=V(1)=0$ and
$V(t)=\max_{1\le a\le t/2}(V(a)+V(t-a)+a)$ gives
$(s-p)d\le V(L-j)$ by splitting on a nonconstant coordinate.
The [directional multiplicity inequality](https://github.com/long-mathematics/frankl-union-closed-sets/blob/main/entropy/face-compression/compression.md)
$\sum_{i:r_i>0}(2r_i-1)/(1+\log_2 r_i)\le L-j-1$ applied to the
distinct projection gives the further test
$2^{(2d-1)(s-p)}\le(2d)^{L-j-1}$.

Test $r=\max(2,d,x),\ldots,\max(4,d,x)$ subject to $2r\le j+2d$.
For each eligible $d,r$ use the minimum from (2) and (3) plus
$\lambda(4-r)_+$ and the value at $(s-1,j+d,d)$. The price term is at
most $\lambda(4-e_i)_+$ for the actual choice of $r$. Take the minimum
over transitions and stop with zero as soon as $j\ge q$ or $s=p$.
Start at $(n,0,0)$. Rounding the initial value down gives $D$.


## Replay

Run the following from this notes directory to obtain $D=1389$ with the
delivered implementation.

```sh
python3 - <<'PY'
import sys
sys.path.insert(0, "../caps/entropy")
from general_matched_entropy import correction
print(correction(18, 151, price=25))
PY
```

The checker uses $0.3819660<2-\phi$ and bounds integer logarithms by reducing
to $2\operatorname{atanh} z$ with $0\le z\le1/3$. It floors 20 positive
series terms at scale $10^{14}$, allowing one further unit for the tail.
Equation (3) uses nonnegative coefficients on $C(1,1)$, $C(2,1)$ and
$C(1+t-w,1)$, so each can be rounded down. No optimizer is involved.

At $m=151$ without reserved bits, the certified extra terms $D$ are

| $n$ | $\lambda=0$ | $\lambda=25$ | $\lambda=35$ |
|---:|---:|---:|---:|
| 15 | 671 | 1065 | 1133 |
| 16 | 745 | 1187 | 1245 |
| 17 | 819 | 1313 | 1327 |
| 18 | 894 | 1389 | 1389 |
| 19 | 968 | 1437 | 1437 |
| 20 | 1042 | 1493 | 1493 |
| 21 | 1092 | 1550 | 1550 |

Every column gives a valid inequality after subtracting its own price term in
(1). Use all of them simultaneously. At $n=18$ with antichain columns and
$F_{16}=1$, the second column after pricing gives $1339$, exceeding the
unpriced $894$ by $445$ in units of $N^2 H(Z)$. This is a lower bound on
union entropy. Additional rank and union-multiplicity constraints are needed
to rule out a family.

## Higher guaranteed edge counts

The generalized implementation in
[general_matched_entropy.py](../caps/entropy/general_matched_entropy.py) accepts independent
parameters $n,L,k$ and a guaranteed edge count $e_0\ge2$. It returns the
same kind of integer correction. The default price is paid on
$\sum_i(e_0+2-e_i)_+$, and the degree term can be increased to
$2.24e_0\sum_i(k-d_i)$. These corrections remain additive.

The dynamic program now uses $r\ge\max(e_0,d,x)$.
The cumulative lower bound becomes $j\ge h f(e_0)$ after $h$ deletions,
where $f(t)=(2t-1)/(1+\log_2t)$. To see this, downward-compress each fiber
on the deleted coordinates and distribute each nonempty mask equally
among its points. If a direction has $a$ edges in a given fiber, the
integrated downset-link bound gives a share at least $f(a)$. For separate
fibers, $\sum f(a)\ge f(\sum a)$, by integrating
$\sum a^\theta\ge(\sum a)^\theta$ for $0\le\theta\le1$.
Every direction has at least $e_0$ original edges. Thus their total share
is at least $h f(e_0)$. The implementation checks
$2^{(2e_0-1)h}\le(2e_0)^j$ with integers.

For a normalized antichain with at least $e_0+3$ full-family edges in every
direction, the price is at most $2\lambda F_{n-2}$. There is also a
stronger alternative degree term that uses existing pair-count variables.
Write $I=\sum_a aF_a$, $Q=F_{n-2}$ and
$T=\sum_{b,u}(u-n+2)Y_{n-2,b,u}$. Each directional boundary count $b_i$
satisfies $e_i\ge e_0+2-b_i$, $\sum_i b_i=2Q$, and
$\sum_i b_i d_i=T$. Hence a valid degree contribution is
$$
 2.24[(e_0+2)(nk-I)-2kQ+T].
$$
Both this contribution and $2.24e_0(nk-I)$ can be used as separate
inequalities with the same entropy correction.
