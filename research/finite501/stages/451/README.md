# Joint output entropy and a proposed 451-set bound

[501-set proof and replay guide](../../README.md) · [Stage log](replay.txt)

Computer-assisted research draft for independent review, 13 December 2026

**Theorem.** A union-closed family of distinct finite sets with nonempty union in which every point occurs in strictly fewer than half the sets has at least **451 members**, counting the empty set when present.

Suppose a counterexample has size at most 450. Minimize size and then the number of ground points. Use the normalization of the [corrected 401-set proof](https://github.com/long-mathematics/frankl-union-closed-sets/tree/0627682bf65b690c6fbf98aa0209867e76c157a8/research/finite401). By minimality, deletion at even size and the [441-set proof](../441/README.md), its size $m$ is odd in $[441,449]$. The [425-set proof](../425/README.md), including its second tree and the fourteen-point theorem, gives between fifteen and seventeen points. We therefore use fifteen omission witnesses, five complete edges per direction and dimension bound $N=17$ in the [433-set moment estimate](../433/README.md). All four proofs and their mathematical inputs are prerequisites.

The main changes are to charge the joint entropy of the last bits, to bound the gain from a point of large conditional entropy using its weight, and to find three useful final bits even when all the conditional entropies are small.

## 1. Notation and the required gain

Keep the tilt $F(s)=\exp(-1.45s-3.5s^2)$, weight $w_i$ at point $i$, score $s(A)=\sum_{i\in A}w_i$, and $h=E_U F(s)$ for uniform $U$. Independent inputs $X,Y$ have mass $F(s)/(mh)$ per row. Put $Z=X\cup Y$, $p=E s(X)$, $W=E s(X)^2$, $\lambda=\phi(1-p)$ with golden ratio $\phi$, and $G=H(Z)-\lambda H(X)$ in natural units. The marginal absence probability $q_i$ is at least $1-p$. Write $G_I$ for the entropy difference restricted to any initial list $I$ of one to three active coordinates, allowing repeats.

The price comparison of the earlier proofs is unchanged, including all triangle data. We retain the empty output contribution of §1 of the 441-set proof using $1/(441h_-^2)$ for the upper bound on $1/(mh^2)$ and $M=449$ for the final division. Write $R_*$ for the remaining output divergence and $D_J$ for the unused price allowance. Let $\gamma>0$ be the remaining gain requested by a box after the empty contribution. It is enough to contradict
$$
 G-G_I+R_*+D_J<\gamma. \tag{1}
$$
The comparison includes a strict rounding margin. The final directions can depend on $I$.

In any order following $I$ let $b,b'$ be the input and output entropies of the next bit given their respective preceding bits. Let $d$ be the input probability of histories forcing absence. As in the 425-set proof,
$$
 \Delta=b'-\lambda b\ge .381d b. \tag{2}
$$
Write $b_i$ for the input entropy of $i$ given all other bits. Then $b\ge b_i$. A full edge of weight difference at most $t$ has upper to lower input mass ratio at least $\rho(t)=\exp(-8.45t+3.5t^2)$. Write $f(t)=\mathcal H(1,\rho(t))$ where $\mathcal H(a,b)=(a+b)\log(a+b)-a\log a-b\log b$. Thus lower endpoints of $i$-edges have total mass at most $b_i/f(w_i)$.

For the one-bit test use $.370\le p\le .415$, $H_2(p)\in(.658,.679)$, and $\log449<6.108$. Among twelve bits outside $I$ there is one with $b_i+4.5w_i\le(6.108-.658+4.5)/12<.830$. Use the 401-set proof with $w_i<.187$, $q_i\ge .585$ and threshold $.0040$. The checker single.py tests the two endpoints in the concavity argument with these constants. The direct two-bit test from the 433-set proof is also available for $\gamma<.00561$.

## 2. Joint output entropy

For $r=2$ or $3$ consecutive final bits with respective bounds $d\ge d_*$, combine nine tenths of (2) with one tenth of the exact increment. If $p_-$ is the lower endpoint of the box, this gives
$$
 \Delta\ge \alpha b_i+ b'/10,\qquad
 \alpha=[9(.381)d_*-\phi(1-p_-)]/10>0 .
$$
The output terms sum to one tenth of the **joint** output entropy conditional on the preceding bits.

In a fixed exterior fibre, let $a$ be the output masses and $v$ the reference masses $\exp(P(s))/m$ from the earlier price proof. The entropy contribution is $\mathcal E(a)=(\sum a_i)\log(\sum a_i)-\sum a_i\log a_i$. Omit the empty row from both lists. This can only decrease $\mathcal E$, and the divergence of that row was already used separately. Put $l=10/9$. Then
$$
 \sum_i [a_i\log(a_i/v_i)-a_i+v_i]+\mathcal E(a)/10
 \ \ge\ \|v\|_1-\|v\|_l .
$$
At fixed total mass the minimizing proportions are proportional to $v_i^l$ by nonnegativity of relative entropy. The minimizing total is $\|v\|_l$. Missing vertices can be filled with zeros, with an empty list contributing zero.

Write $g(u,v)=u+v-(u^l+v^l)^{1/l}$. For a nonnegative array on $r$ bits,
$$
 \|v\|_1-\|v\|_l\ge
 \frac{1}{r}\sum_{j=0}^{r-1}2^{-j/10}
 \sum_{\text{cube edges }xy}g(v_x,v_y). \tag{3}
$$
Indeed, collapse one coordinate at a time by replacing pairs by their $l$-norms. The drop in the entry sum is the sum of $g$ over the pairs. After $j$ collapses each entry is an $l$-norm on $2^j$ entries, at least $2^{-j/10}$ times their sum. The function $g$ is increasing in both arguments, homogeneous and superadditive by the triangle inequality. Thus this step pays at least $2^{-j/10}$ times all original edge contributions in its direction. Telescope and average over orders. Edges involving a missing or omitted vertex pay zero. The empty set had no complete edges.

Since $2^{-1/10}>.93$, the coefficient in (3) is at least $.965$ for two directions and $.965\cdot .96$ for three. Use these factors times $g$ as the output cost in the charge formula of §3 of the 425-set proof, retaining the input cost with the new $\alpha$. The same lower chords apply since $g$ is concave. Integer roots in edge.py round the norm up. As before, each direction uses its omission edge, four further edges and the unused price at its own mark. We express these costs in units of $m$ times the gain. Joint charging also works for just the last two bits when a preceding third bit is handled by (2).

## 3. Two ranges for the selection argument

Choose twelve points outside $I$. We use the following parameters. The last column bounds the sum of the trial increments in the earlier two-bit selection proof.

| Test | Range of $p$ | Maximum $H(X)$ | $Q\le q_i$ | Strict upper limit for $\gamma$ | $G_0$ |
|---|---|---:|---:|---:|---:|
| General | .370–.410 | 5.938 | .590 | .00735 | .00561 |
| Central | .370–.405 | 5.920 | .595 | .00785 | .00580 |

Here $H(X)=\log(mh)+1.45p+3.5W$. A point is **high** if $b_i\ge .395$. Set $B=M\gamma$.

### 3.1. Charging one high point

If one high point can be placed just before the final pair without making a triple in the family, the all-zero preceding history forces absence of this high point. This uses the absence of singletons and pairs. The same holds when placing a high point before one other bit. We gain at least $.381b_i/(mh_+)$, where $h_+$ is the upper endpoint for $h$. We can include the high point and the other chosen directions among the fifteen distinct marks, so we can add its own unused mark credit.

Here is a lower bound for $b_i$ that accounts for the weight. Start with $b_*=.395$. If $p\le p_+$, the lower endpoints of complete $i$-edges have total probability at least
$$
 D=1-p_+-\gamma/(.381 b_*).
$$
This follows by placing $i$ last in (1)–(2). Suppose $w_i\in[a,t]$ and let $x$ be the mean score on these lower endpoints. Their paired upper rows have mass ratios at least $z=\rho(t)$ **pointwise**. The total score mean therefore gives $p_+\ge D[(1+z)x+az]$. Put $x_+=(p_+/D-az)/(1+z)$. A negative upper bound is impossible.

For lower score $s$, the ratio is at least $y(s)=\exp(-t(1.45+7s+3.5t))$. The decreasing function $\mathcal H(1,y(s))$ is convex. Its second derivative is $(7t)^2 y[\log(1+1/y)-1/(1+y)]\ge0$. Jensen and the pointwise bound give
$$
 b_i\ge D\mathcal H(1,\max\{\rho(t),y(x_+)\}).
$$
Increase $b_*$ to the maximum of its old value and this bound. Repeat three times, always using $\rho(t)$ for the pointwise score comparison. In high.py divide $[0,1]$ into thousandths and let $A$ be the minimum over these intervals of $.381b_*/h_+$ plus the lower bound on the mark credit $c_2+rw_i-J(1-w_i)$ from the price grid. Here $r$ in the credit is the mark price. An impossible interval may receive any finite bound.

Set $L=\max(0,B-A)$. The verifier requires $L<MG_0$. For any trial allowing the insertion, the remaining trial increments have sum strictly below $G_0$, since $\gamma-A/m\le\gamma-A/M$. A nonpositive remaining budget is already a contradiction.

### 3.2. At least three high points

As in the 441-set proof, every trial of a single last bit allows the insertion. Use the selection proof of §3 of the 433-set proof with the present $Q,G_0$. It proves $b_i<.030$ for all points called low in that proof, so none of them is high. Every trial of a pair of low bits now allows the insertion as well. Indeed a fixed pair extends to at most two triples by §1 of the 441-set proof. The remaining increments in these trials are unchanged by the insertion. The proof yields a pair of weights at most $.285$ and $d$ bounds $.440,.510$ respectively. For final weight at most $.150$ one may add $.035$ to the second bound.

The general check is newforest.py. In the central check mid.py change the entropy budget constant from $5.280$ to $5.262$ and allow the small root bound $\epsilon$ up to $.155=Q-.440$. Both retain the low test $b_i+2.7w_i<.765$ and repeat the entire weight check. The original direct test in §1 also allows forest.py with the constants of the 425-set proof.

Charge $L$ in proportions $.46,.54$ using §2. Alternatively, split each weight range at $.125,.160,.195,.235$. With upper endpoints $b,y$ for the penultimate and final weights, the last $d$ is at least $d_2=Q-.030/f(y)$. If $b+y\le .405$, improve the first lower bound to
$$
 \max(.440,\min(d_2,Q-\epsilon(b+y))).
$$
Indeed, for penultimate $d<d_2$, equation (3) of the 425-set proof gives $.381 d(Q-d)f(b+y)<G_0$. By definition of $\epsilon$ the interval $[\epsilon,Q-\epsilon]$ is impossible. Round the bounds down to thousandths. In each rectangle independently the verifier tests splits of $L$ in integer percentages, requiring both charges at a common split.

## 4. At most two high points

Take the four lightest among ten non-high points. Their weights are at most $.143$. Any pair sums to at most $.250$, and only the pair of the third and fourth could exceed $.223$. These bounds follow by sorting and using total weight at most one. When all twelve points are non-high we instead use the first five among twelve. Then the four lightest have weights at most $.112$, pair sums at most $.200$ and triple sums at most $.273$. The first five have weights at most $.125$, pair sums at most $.223$ and triple sums at most $.300$. In particular the sum of weights three and five is at most $.200$, since among the last ten their average is at most the overall average there.

Use the following parameters in the two tests.

| Test | $b_0$ | $d_0$ | $e(.250)$ | $e(.223)$ | $e(.200)$ | Pair entropy cap $C$ |
|---|---:|---:|---:|---:|---:|---:|
| General | .036 | .540 | .086 | .074 | .066 | .038 |
| Central | .039 | .541 | .092 | .079 | .070 | .040 |

In light.py and strong.py the concavity check $.381 b(Q-b/f(.143))>\gamma$ at $b=b_0,.395$ gives $b_i<b_0$ for each selected point. Its certain-absence probability with the point last exceeds $d_0$.

### 4.1. The bad pairs form a matching

Consider a pair $i,j$ of total weight at most a listed $t$, with $i$ penultimate. Let $d$ be its certain-absence probability. As in the 425-set proof, the conditional entropy of this pair given the other bits is at least $(q_i-d)f(t)$. For $d\le d_0$, (2) therefore gives
$$
 .381 d(q_i-d) f(t)<\gamma .
$$
Testing at both endpoints excludes $[e(t),Q-e(t)]$. Call the small alternative **bad** and the large one **good**. The classification agrees in both orders and across applicable columns of the table. A bad order forces pair entropy at least $(Q-e(t))f(t)$, while a good order forces at most $\gamma/[.381(Q-e(t))]$, strictly smaller even at the weakest table values. For a good order also $q_i-d<e(t)$, by the pair entropy bound and the same endpoint test. In particular for a good pair of total weight at most $.223$ the pair entropy is less than $C$.

If two bad pairs share $i$, one has weight sum at most $.223$, the other at most $.250$. For a bad pair, outside the event of certain absence, a row missing $i$ either starts a diagonal fibre with only 00 and 11 present, or starts a complete edge in one of the two directions. Hence the two diagonal events intersect with probability at least
$$
 Q-e(.250)-e(.223)-3b_0/f(.143).
$$
There are only three possible directions of complete edges in this union of exceptions. From each common base, adjoining the lighter pair gives an injectively indexed lower endpoint of an edge in the remaining direction, by union with the other extension. Its entropy contribution per unit base mass is at least $\rho(.223) f(.143)$. In the central test use $\rho(.223)\exp(7\cdot.223w)f(w)$ for remaining weight $w$, since the raised score is at most $1-w$. The bound on the ratio decreases with the added weight up to $.223$. Test $w$ by thousandths using the lower endpoint in the exponential and the upper in $f$. The resulting entropy exceeds $b_0$ in both tests. Thus no two bad pairs meet.

### 4.2. One or two high points

Choose one high point. Among the four light non-high points at least four pairs are good, and at least one good pair does not make a triple with the chosen high point. Otherwise the graph of triples through that point on the four light points has at least four edges. Its maximum degree is two by the common-pair obstruction. A four-cycle is also impossible. In cycle.py use masks $7,13,25,19$ on five points with the shared point first. Just as in triple.py, enumerate all nonempty union-closed fibres stable under adjoining each mask. Each contains the full mask. On all 316,452 fibres the sum over traces of twice their size minus five is nonnegative, contradicting strict failure on summing over exterior traces.

Use the chosen high point immediately before this good pair, in either order. The remaining increments sum to less than $G_0$ by §3.1. The good alternative improves to penultimate $d\ge .526$ in the general test and $.530$ in the central test by the same concavity check with $G_0$ and $t=.250$. The sum of the two fully conditioned entropies is at most the conditional joint entropy, hence less than $G_0/(.381d_*)$ with the new bound $d_*$. Place the bit of smaller fully conditioned entropy last. Its certain-absence probability exceeds
$$
 Q-\frac{G_0}{2(.381)d_*f(.143)},
$$
which gives $.570$ and $.575$ respectively. Charge $L$ with shares $.48,.52$ in the two directions.

### 4.3. No high points

Among the first five of twelve we claim that there is a good final pair $i,j$ and a third point $k$ immediately before it with certain-absence probability $d\ge .055$. Here $d$ for $k$ depends on the whole remaining triple. We prove this without needing to forbid the triple itself.

**If there is a bad pair $k,l$ among the first four**, choose a good pair $i,j$ among the other three of the first five using the lightest of those three. This is possible by the matching property. Both pair sums are at most $.200$ by the weight bounds above. Suppose $d<.055$. The event of a base in the diagonal fibre of $k,l$ that also admits a $k$-present row with only $i,j,k$ allowed to change has probability at least
$$
 Q-e(.200)-.055-2b_0/f(.125).
$$
For each such base $A$ we have $A+k+l$ but lack $A+k$. Joining $A$ with the witness through $k$ gives $A+k+T$ for a nonempty subset $T$ of $\{i,j\}$ disjoint from $A$. Union now gives $A+k+l+T$. Thus lower rows $A+k+l$, indexed injectively by $A$, have a strict upper extension inside the final pair fibre.

To account for possible coincidences of the fibres, note that in a two-bit fibre the sum of the entropies charged to all such lower rows is bounded by the fibre entropy. For each lower row choose one strict extension. Add rows in decreasing size. At each insertion the total mass already inserted is at least the chosen extension's mass, so the entropy increases by at least the binary entropy of this pair. This gives at least $\rho(.200)f(.200)$ per unit base mass. The resulting pair entropy exceeds $C$, a contradiction.

**Otherwise all pairs among the first four are good.** Number them 1 through 4. Suppose $d<.055$ for point 1 before pair $2,3$ and also before $2,4$. Except on mass at most $.055$, a row missing 1 admits an extension through 1 using at most the first triple, by union with a witness. If the addition uses at most two points it is counted by one of the ambiguity events for pairs $1,2$ and $1,3$, of mass less than $e(.200)$ each. Thus except on these events the base misses all three and admits the whole triple as an addition. Apply the same argument to $1,2,4$. The common set of bases has mass at least
$$
 Q-2(.055)-4e(.200).
$$
Each such base $A$ misses all four points. The rows $A+1+2+3$ and $A+1+2+4$ are present, as is their union. The two lower rows are all distinct across the list, with each supporting an edge in the pair $3,4$. By the same entropy accounting the resulting pair entropy is at least the common mass times $2\rho(.273)f(.112)$, greater than $C$. This proves the claim.

For the chosen order, the final pair has conditional entropy below $C$ and certain-absence bounds $(.516,.540)$ or $(.525,.541)$ respectively. If $d\ge .420$, charge all three directions with these bounds and $.420$ for the first, weight limits $.125$ and shares $.29,.35,.36$ of $B$.

For $.055\le d<.420$ let $c=.305$ in the general test and $.354$ in the central test. Both are lower bounds on $f$ of the total weight of the three points. The joint entropy of the three bits given the others is at least $c(Q-d)$ by §2 of the 441-set proof. In each ambiguous history take the heaviest row missing $k$ and a row containing it. Their binary entropy pays at least $c$ times the former mass. Adding further missing rows in decreasing mass pays at least $2\log2$ times each added mass. By the chain rule the conditional entropy of $k$ is therefore at least $c(Q-d)-C$. Its increment pays at least
$$
 \eta=\min_{u\in\{.055,.420\}} .381u[c(Q-u)-C]
$$
by concavity. Charge the final pair with shares $.49,.51$ of $B-M\eta$, which suffices since $m\le M$ and a nonpositive remainder needs no further gain.

This exhausts the alternatives in (1). All scalar comparisons used in §4 are checked in light.py and strong.py. Every edge calculation uses lower bounds for the contributions, with the score interval subdivision and the local mark credit of the 425-set proof.

## 5. Verification

The tree certifies the real size interval $[441,449]$ at once. Of 1,944 accepted boxes, 168 use direct or pair estimates, 459 triangle estimates without final corrections, 29 just the empty correction, 267 one final coordinate, 311 the direct two-coordinate argument, and 697 and 13 the general and central selection tests respectively. There are 100 skips outside $p^2\le W\le p$, 996 uses of power prices and 552 half-grid boxes. For a half-grid split the triangle comparison uses the exact half-step and the final corrections use outward enlargement to thousandths. No quarter-grid splits were needed. The calculations exclude the proposed minimum and hence every strict failure through size 450. By the trimming argument of §5 of the 425-set proof, the third-largest degree among distinct nonzero columns of a strict failure is at least **225**.

From this directory, run the following with Bash and Python 3.10 or later. Leave assertions enabled.

~~~sh
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py 8 | diff -u replay.txt -
~~~

The [reference log](replay.txt) records both five-point checks, the selection calculations, the tree and supplementary moment tests. The verifier uses the Python standard library with directed integer bounds. Numerical linear programming was used to find coefficients. The replay pins three inputs from the corrected 401-set proof. Check that proof and the [425](../425/README.md), [433](../433/README.md) and [441](../441/README.md) extensions separately. The mathematical reductions, external results and translation into the verifier require independent review.
