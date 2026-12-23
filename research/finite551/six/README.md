# Six final coordinates give a 579-set bound

Computer-assisted research draft for independent review, 23 December 2026.

**Claim.** A finite union-closed family of distinct finite sets with nonempty union and all frequencies strictly below half has at least **579 members**, counting the empty set when present. By [trimming](../../finite501/stages/425/README.md#5-consequences-without-minimality), the third largest degree among distinct nonzero columns is at least 289 in every such family.

Assume a failure through 578. Minimize size, then the number of points, and apply the normalization and lower bound in the [551 proof](../README.md). The size is odd with $551\le m\le M=577$ and $15\le n\le299$. We use the same master inequality, comparisons, dimension adjustment, price estimates and rounding guarantees. We use the [frontier proof](../frontier/README.md) for the five-coordinate test and two witnesses, including its ten additional Gram comparisons. The calculation does not assume a solution on fifteen points.

## Finding six coordinates

Call a subset free if it contains no nonempty member. Every eight points contain a free five by the [five-point argument](../README.md#finding-five-points). Consequently any absent nine-set contains a free six. Indeed, choose a point missed by the union of all members inside the nine-set. Adjoin this point to a free five in the other eight.

**Every twelve points contain a free six for $m\le599$.** Otherwise on some twelve-set $V$ every nine-set is present, and closure gives all ranks nine through twelve. These 299 rows contribute
$$
 9\cdot220+10\cdot66+11\cdot12+12=2784
$$
incidences on $V$. If the other $m-300$ nonempty members each have at least three points of $V$, the total is at least $2784+3(m-300)>6m$. Hence some nonempty member $A$ has at most two points in $V$. It meets the exterior by the exclusion of singletons and pairs. At least $\binom{10}{7}=120$ nine-sets in $V$ contain $A\cap V$. Their unions with $A$ give distinct additional rows with nine points in $V$. But $2784+9\cdot120>6\cdot599$, again impossible.

For any initial list $I$ of at most three points, take twelve points outside it, ordered by nondecreasing simplex weight. Write $L$ for the first eleven. There are two cases.

1. If a nine-set in $L$ is absent, use a free six $T$ inside it. Any $j$ points of $T$ have total weight at most $j/(j+1)$ since the twelfth point weighs at least their average.
2. Otherwise take any free six $T$ among the twelve. Each point of $L$ has at least eleven complete edges. For a given point, the ten nine-sets of $L$ omitting it have their partners, as does the ten-set omitting it. These eleven edges are distinct. Each point in $L$ weighs at most $1/2$.

## High bits and the last bit

Use the notation of the [five-coordinate calculation](../README.md). We require gain $\gamma$ after the empty credit. For each bit of $T$ in the last six positions, the empty history forces omission. Write $b,b'$ for the respective conditional input and output entropies in nats, $\Delta=b'-\lambda b$, $Q=1-p_+$, and $d$ for the probability of histories forcing omission. The high-bit estimate $B$ for $b\ge\theta$ uses the same thousandth checks and the same forced mass $d_0=1/(Mh_+)$ as before.

When no bit is initially low given all others, put a lightest bit of $T$ last. Its weight is at most $1/6<.200$, so the one-bit middle estimate through .350 applies. For larger entropies use both unpaired witnesses and derivative .113 from the frontier proof. The verifier requires these estimates if $6B<\gamma$. This is the only six-bit branch using divergence for the witnesses.

In two boxes we use a stronger version of the [fixed-entropy calculation](../../finite501/Frankl-fixed-entropy.md) in computing $B$ above .120. In its equation (1) replace .381 by .3819 and 1.06 by 1.074. Indeed $2-\phi>.3819$. For $A(x)=h(x)/x$, with binary entropy $h$, we check
$$
 A(x^2)\ge A(x)\left(\phi+[1.074-A(x)]_+^2/20\right).
$$
The correction vanishes below .6185 since $A(.6185)>1.074$. Above .99 the previous tail bound $2(1-.714/5.6)$ exceeds $\phi+1.074^2/20$. Between these endpoints [quadratic.py](quadratic.py) uses the same decreasing-function and integer logarithm bounds on 51,261 intervals. The same monotonicity proof applies, and $.350(.3819-1.074^2/20)>.113$. The old middle estimate remains valid separately. The old or improved estimate is used consistently for the six high-bit baselines within one attempt.

## Selecting the bits charged to edges

Prepend bits backwards to a suffix as long as the next input entropy conditional on all remaining bits is below $\theta$. In case 2 give the twelfth point priority if it belongs to $T$ and is initially low. If initially high, it stays high as conditioning is removed. Thus every low selection after the first lies in $L$. The other bits of $T$ come immediately before the suffix and are high. Index the low selections by $j$ starting with the last bit, so the previously selected bits have joint conditional entropy $H_{j-1}< (j-1)\theta$ for $j>1$ and $H_0=0$.

Here is a refinement of equation (1) of the frontier proof. For any upper bound $t$ on the weight of the $j$ selected bits, put $F(t)=\mathcal H(1,\exp(-8.32t+3.27t^2))$ as there. Then
$$
 q_j-d_j\le b_j/F(t)+.722 H_{j-1}.
$$
Indeed a distribution with largest atom $\alpha$ has entropy at least $2\log 2\,(1-\alpha)$. Sort its probabilities $p_1\ge\cdots\ge p_s$ and write it as the mixture of uniform distributions on the first $k$ atoms with weights $k(p_k-p_{k+1})$, taking $p_{s+1}=0$. Use concavity, the common maximizing atom, and $\log k\ge 2\log 2\,(1-1/k)$, which is equality at 1 and 2 and follows by differentiation for $k\ge2$. In an ambiguous history with negative mass $u$ and largest relative negative atom $\alpha$, the bit entropy pays at least $u\alpha F(t)$ as in the frontier proof. The entropy of the negative branch pays for the rest since $.722\cdot 2\log2>1$. Sum over histories.

Reduce $B$ if necessary to the upward-rounded $\gamma/6$. For the first selection set the individual target to $\max(B,\gamma-5B)$ and for each later selection use $B$. **A low bit may pay directly.** For a bit with at most $a$ earlier selections, equation (1) of the five-coordinate proof yields
$$
 \Delta\ge b\max_{c,k}\{.381Q-(.381-c)(.722a\theta+b/F(t))-kb\},
$$
using the same lines including $(0,0)$. This uses a lower bound on $d$ which may be negative. The coefficient is nonincreasing. Starting at $\theta$, the routine `slope` checks intervals of width .0001 downwards. If the coefficient at the right endpoint times the left endpoint pays the individual target, continue. At the first failed test, round this coefficient down to a thousandth $D$. Every smaller entropy including that interval then has $\Delta\ge Db$. Use the direct payment on passed intervals and charge only the remaining bits to edges.

| Selection | Weight of this bit | $t$ | $a$ | Minimum edges |
|---|---|---:|---:|---:|
| First | 0 to .200 | .200 | 0 | 5 |
| First | .200 to .500 | .500 | 0 | 5 |
| First | .500 to 1 | 1 | 0 | 5 |
| Later in case 1 | 0 to .500 | .858 | 5 | 5 |
| Later in case 2 | 0 to .500 | 1 | 5 | 11 |
| Second in case 1 if all six are charged | 0 to .500 | .667 | 1 | 5 |

The two rounded bounds in case 1 use $6/7$ and $2/3$ respectively.

## Joint payment for any subset

Let $J$ be the charged bits, $r=|J|$. For each combine nine tenths of $Db$ with one tenth of $b'-\lambda b$. The input coefficient is positive by the replay and full edges still lower-bound the input entropy. The sum of the charged output entropies is at least the joint entropy of the bits in $J$ conditional on **all** other output bits. To see this, add every uncharged bit to the conditioning for each charged term, then use the chain rule in the original order. This allows the [joint collapse](../../finite501/stages/451/README.md#2-joint-output-entropy) on $J$ alone even if the charged positions are interspersed.

Use the parent's discount $\sum_{i=0}^{r-1}.933^i/r$ and divide ordinary lower-endpoint slack by $r$. In the eleven-edge case we can charge the mark edge and ten ordinary lower endpoints, since only the direction's own omission mark can be a lower endpoint. The [table](edges.py) minimizes this expression separately from the five-edge expression. The empty output has no edge. No divergence or row slack is counted twice.

If $6B\ge\gamma$, require each charged bit to pay $B$ using the discount and slack division for six, valid for any smaller number. Otherwise, with $r>0$ and the first selection charged, require its payment and $r-1$ later payments to cover $\gamma-(6-r)B$. When $r=6$ the second selection uses its special bound in case 1. If the first selection paid directly, $r\le5$ and we require each later payment to cover $B$. With no charged bit the individual targets suffice whenever there was a low selection. The case of no low selection was handled separately.

## Replay

Use the [frontier checks](../frontier/README.md#integer-verification) and their prerequisites, including the ten Gram verifications. Then run here using Python 3.10 or newer with assertions enabled. The last argument is the worker count.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB six.py ../frontier 7 | diff -u replay.txt -
```

The [log](replay.txt) covers 1,236 boxes after 74 replacements in the 1,153-leaf tree. Code 11 uses the frontier estimate. Codes 16 and 26 use the six-bit proof with the original quadratic estimate, and 27 uses the improved one. The other codes are inherited. This covers all dimensions in one size interval. The separate [fifteen-point calculation](../planes/README.md) is conditional and is not a premise of this argument.
