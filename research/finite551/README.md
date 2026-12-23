# Five final coordinates and a proposed 551-member bound

Computer-assisted research draft for independent review, 23 December 2026

**Claim.** Every finite union-closed family of distinct finite sets with nonempty union in which every point lies in strictly fewer than half the members has at least **551 members**. Count the empty member when present.

## Scope and dependencies

This is an extension of the [521-member proof](https://hexagonmath.org/pdf/2612.01184v8). Use the [finite521 files at c5f8c76](https://github.com/long-mathematics/frankl-union-closed-sets/tree/c5f8c76dec11af78152b6fde354de157aa490a17/research/finite521), their notation and their prerequisites. The new check covers one interval $521\le m\le549$. It relies on the previous reductions, scalar quadratic bound, master price inequality, continuous comparisons and directed rounding guarantees. It does not redo the earlier interval.

If a failure exists through 550, minimize its size $m$, then its ground size $n$. Deletion of a minimal member at even size preserves strict failure. Use the previous normalization with the empty member, distinct nonzero columns, no singletons or pairs, all $n$ distinct omission marks and at least five complete edges in each direction. Then $m$ is odd in the stated interval and $15\le n\le(m-1)/2\le274$. The dimension correction in `check.cell` is affine in the excess over 15. We allow 284 extra columns, covering every $n\le299$. This replaces the original 244 and leaves the lower endpoint unchanged.

For the simplex weights of the previous proof write $s(A)$ for the sum of the weights in $A$, $F(s)=\exp(-1.78s-3.27s^2)$ and $h$ for its uniform mean. Draw $X$ with probability $F(s)/(mh)$ per row. Let $Z$ be the union of two independent draws, $p=E s(X)$, $W=E s(X)^2$, $\phi=(1+\sqrt5)/2$ and $\lambda=\phi(1-p)$. Every input marginal is at most $p$. Use natural logarithms. Write $Q=1-p_+$ and $d_0=1/(M h_+)$, with box endpoints indicated by signs and $a=521,M=549$.

For every initial list $I$ of at most three active points we must supply the residual gain $\gamma$ requested by the previous proof after the empty-output credit. Equivalently we need
$$
 \sum_{i\text{ after }I}\Delta_i+R_*+D_J\ge\gamma,
 \qquad \Delta_i=b'_i-\lambda b_i .
$$
Here $b_i,b'_i$ are entropies conditional on the respective preceding bits of $X,Z$. The divergence $R_*$ omits the empty row and $D_J$ is unused row-price slack. These and all increments are nonnegative. The sum of increments is independent of the order after $I$.

## Finding five points

Take the eight lightest among twelve points outside $I$. Any $j$ of the eight weigh at most $j/(4+j)$ in total, since the four omitted points each weigh at least the average of those $j$.

There is an absent six-set among the eight. Otherwise there are at least 26 six-sets with union the eight points, contrary to [Pulaj and Wood, Theorem 2.5](https://arxiv.org/pdf/2301.01331#page=6). The union of all members contained in the absent six-set has size at most five. Enlarge this union to a five-set inside the six-set.

On any five points all nonempty members contained there, if any, have a common point. Indeed at most two triples occur by [the four- and five-point thresholds in Pulaj, Theorems 8 and 9](https://arxiv.org/pdf/1903.02317#page=6). If there is no common point, with no triples one needs all five fours. With one triple one needs the three fours omitting its respective points. With two triples one needs the fours omitting the one or two points of their intersection. These four lists, up to permutation, occur in `freefive.py`. Each list covers all five points. In every occupied exact exterior trace the fibre is union-closed and stable under joining every listed member, hence contains the full five-set. Enumerate possible further masks in decreasing order. On including a mask each strictly larger required union must have already been included. This is exhaustive since later masks are smaller. For the supplied nonnegative nonzero weights the minimum of the total weight of occurrences minus that of omissions is zero in each enumeration. Summing over exterior traces contradicts strict failure. Thus removing a common point from the six-set, or any point if there are no nonempty members, gives five points $T$ containing no nonempty member.

## Conditional entropies

Order $T$ last. The all-zero history at every point in $T$ forces absence, with probability at least $d_0$. Let $d$ denote the full probability of histories forcing absence at the current point and $q_i$ its marginal absence probability. For $A(x)=H_2(x)/x$ with binary entropy in nats, the [fixed-entropy argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/c5f8c76dec11af78152b6fde354de157aa490a17/research/finite501/Frankl-fixed-entropy.md) yields
$$
 b'\ge 2db+v^2 A(x^2),\qquad v=q_i-d,\quad A(x)=b/v .
$$
At $b=0$ we need only nonnegativity. For each pair $(c,k)$ listed in `newscalar.py` divided by 1000, and also $(0,0)$, use
$$
 A(x^2)\ge A(x)(\phi+c-k A(x)).
$$
Below .62 the correction is nonpositive by $A(.62)>1.06$ and the golden-ratio inequality applies. Above .9999 put $L=-\log(1-x)>9.2$. The previous logarithm estimate gives a ratio at least $(1+x)(L-\log2+x^2)/(x(L+1))>2(1-.695/10.2)>\phi+.204$. On the remaining interval the checker encloses the decreasing function $A$ at both ends of 18,020 subintervals, using the previous integer logarithm routine. An interval where all corrections are nonpositive again needs only the golden-ratio inequality.

Since $q_i\ge1-p\ge Q$, $2-\phi>.381$ and $.381>c$, for every lower bound $d_*\le d$ we have
$$
 \Delta\ge b[.381d_*+c(Q-d_*)-kb]. \tag{1}
$$
For $0\le d_*\le Q$ the inherited quadratic estimate also gives
$$
 \Delta\ge b\left[.381d_*+
 \frac{[1.06(Q-d_*)-b]_+^2}{20(Q-d_*)}\right]. \tag{2}
$$
Use the continuous extension at $d_*=Q$.

Starting from an empty suffix, prepend any point in $T$ with entropy below $\theta$ conditional on all other points outside the current suffix. Stop when none remains. Place the remaining points of $T$ immediately before this suffix. Each remaining entropy is at least $\theta$ since it has less conditioning. For these high bits `high` bounds the gain below by $B$ using (1) with $d_0$ on thousandth intervals up to .120, taking the better of the valid lower bounds, then (2) for all larger entropies. The chosen threshold gives the same bound as .040.

## Summing over the low bits

Number the $r$ prepended points in order of selection, starting with the very last bit. Put $H_j=\sum_{\ell\le j} b_\ell$, the joint input entropy of the suffix at stage $j$ conditional on its exterior. Let $t_j$ be $j/(4+j)$ rounded up to a thousandth and
$$
 F_j=\mathcal H(1,\exp(-8.32t_j+3.27t_j^2)),
 \qquad\mathcal H(u,v)=(u+v)\log(u+v)-u\log u-v\log v .
$$
Then $H_j\ge F_j(Q-d_j)$. In an exterior fibre with both values of the new bit, start with every row containing it. Insert rows omitting it one at a time. The tilt ratio within this fibre is at least $\exp(-8.32t_j+3.27t_j^2)$ in either direction because the score range is at most $t_j$. Each insertion increases unnormalized entropy by at least the inserted mass times $F_j$. The total inserted mass is $q_j-d_j\ge Q-d_j$.

Put $H=H_r$. Applying (1) with $d_*=Q-H_j/F_j$ and summing yields
$$
 \sum_{j=1}^r\Delta_j\ge .381QH-(.381-c)\sum_j b_jH_j/F_j-k\sum_j b_j^2. \tag{3}
$$
For fixed $H$ both losses are maximized by filling the slots from $r$ down to 1 up to $\theta$, with at most one partial slot. Indeed
$$
 2\sum_{j\ge l} b_j H_j=H^2-H_{l-1}^2+\sum_{j\ge l} b_j^2 .
$$
This filling minimizes every $H_{l-1}$ and maximizes every tail sum of squares by concentrating the largest possible tail mass under the cap. The coefficients $1/F_j$ increase, so the weighted sum is a nonnegative combination of these tails. Between consecutive multiples of $\theta$ the two resulting losses are convex quadratics in $H$.

Thus `low` checks the endpoints of each thousandth interval, which cannot straddle a breakpoint in its interior. For each such interval one line in (3) either pays $x=\gamma-(5-r)B$ outright or gives a bound $D H$ throughout. The checker rounds $D$ down to a common thousandth over intervals needing the second alternative. When $x\le0$ nothing more is needed.

In the second alternative, combine nine tenths of the aggregate bound with one tenth of the exact sum. This gives input coefficient $(9D-\phi(1-p_-))/10>0$ on $H$ and one tenth of joint conditional output entropy. Use full edges for a lower bound on each input entropy. For output use the [joint collapse proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/c5f8c76dec11af78152b6fde354de157aa490a17/research/finite501/stages/451/README.md#2-joint-output-entropy) on $r$ bits. The norm is $\ell_{10/9}$. At the $j$th collapse, starting at zero, a block norm is at least $2^{-j/10}$ times its sum. Averaging over the orders gives edge coefficient at least $\sum_{j=0}^{r-1}.933^j/r$ since $2(.933)^{10}<1$. Exclude the empty output already charged. It has no complete edge.

Apply the [five-edge order](https://github.com/long-mathematics/frankl-union-closed-sets/blob/c5f8c76dec11af78152b6fde354de157aa490a17/research/finite501/Frankl-edge-shape.md) with ordinary lower-endpoint slack divided by $r$ and separate credits for the distinct omission marks. Each ordinary row is used at most once per direction. In `charge.py` the weight range ends at .200 and the table uses lower chords for binary entropy and the two-input norm drop. Row and edge allowances are in units of $m$ times gain. Require $r$ times the common minimum to be at least $Mx$. This charges $R_*$ and $D_J$ at most once.

## When all five entropies are high

If $5B$ falls short, strengthen the very last point $i$. For $b\le .350$ use (1) with $\max(d_0,Q-b/F_1)$, valid by the one-bit fibre argument. The checker `mid` uses the right endpoint to lower-bound this forced mass on each interval and also allows (2) with $d_0$.

For $b\ge .350$ there exists a nonempty member $A$ omitting $i$ for which $A+i$ is absent. Otherwise the $u$ nonempty omissions all have distinct partners. Since $d_i^{\rm degree}\le(m-1)/2$ and $m=1+u+d_i^{\rm degree}$, they are all the occurrences. In the family omitting $i$ every other degree is then at most $u/2$, strictly below half of $u+1$. This smaller union-closed family has nonempty union, a contradiction. Choose an inclusion-minimal such $A$. Every proper nonempty member inside it would have a partner, whose union with $A$ would supply $A+i$. So $A$ is a minimal nonempty member.

Consequently $d\ge d_0+F(s(A))/(m h_+)$ and $m\Pr(Z=A)=(2F(s(A))+F(s(A))^2)/(mh^2)$. The increased lower bound on $d$ is below $Q$ since $h_-\ge .070$. The derivative of (2) in $d_*$ is at least $b(.381-1.06^2/20)>.113$. The baseline (2) here pays at least $B$, since `high` used its minimum for $b\ge .120$. In units of $m$ times gain this adds at least $.113F(s(A))/h_+$. Additionally the divergence at $A$, with reference price $Y_0(s)$ in the same units, pays at least
$$
 (1-e^{-t})Y_0(s(A))-t\,m\Pr(Z=A),\qquad t\ge0 .
$$
The checker `last` uses score bins of width .005 and $t=0,.1,\ldots,5$. This branch has no low bits, so the divergence at $A$ was available in full. Both last-bit cases must cover the shortfall.

## Replay and consequences

Run with Python 3.10 or newer, assertions enabled, and a checkout of the dependency at the indicated commit. No solver is needed. The argument 8 selects the worker count and can be reduced to 1.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB verify.py /path/to/frankl-union-closed-sets/research/finite521 8 | diff -u run.txt -
```

`verify.py` pins the prerequisite manifest by SHA-256 and verifies its files. It reads the previous subdivision, replaces 33 nonempty leaves by the data in `patch.json` and checks every resulting box. The 49 empty boxes still violate the moment constraints. It uses 85 previously checked parent comparisons and verifies four additional signed Gram comparisons. The new script runs the inherited cell routine with the single dimension change specified above and the five-coordinate estimate replacing the suffix routine. The tests at mesh 4,000 give 255 direct passes, 283 passes with a comparison, five further passes with empty credit and 610 using the five-coordinate estimate, totaling 1,153. The separate fibre enumerations have minima zero. See `run.txt` for counts. Discovery used numerical optimization to choose prices. Only directed integer checks enter the extension.

By the [trimming argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/c5f8c76dec11af78152b6fde354de157aa490a17/research/finite501/stages/425/README.md#5-consequences-without-minimality), the third largest degree among distinct nonzero columns of any failure is at least 275. The calculation leaves 551 open and does not exclude all families on fifteen points.
