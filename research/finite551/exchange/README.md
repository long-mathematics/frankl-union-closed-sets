# Exchanging the last two bits gives a 561-set bound

Computer-assisted research draft for independent review, 23 December 2026.

**Claim.** A finite union-closed family of distinct finite sets with nonempty union and all point frequencies strictly below half has at least **561 members**. Its third largest degree among distinct nonzero columns is at least 280 by [trimming](../../finite501/stages/425/README.md#5-consequences-without-minimality).

Assume the [557-set proof and its prerequisites](../frontier/README.md). We extend its first interval to $551\le m\le559$, with no change to the other three intervals. Use the same normalization, five points, symbols and natural logarithms. The [five-bit proof](../README.md) supplies equations (1) and (2) below by reference. Write $B$ for the common lower bound on a high bit's gain and $\gamma$ for the total gain still required after the empty credit.

## All five bits high

Try the 557 proof first. If needed extend the middle range from .350 to .400 using (2) with $d_0$. Above .400 the derivative in the forced mass is at least $.400(.381-1.06^2/20)>.129$. Thus both unpaired witnesses work with .129 in place of .113. This test is independent of the exchange below.

## When one low bit costs too much

Call a bit initially low if its input entropy given **all** other bits is below the threshold $\theta$. Choose low bits backwards as in the parent. If any order obtains at least two low bits, use it. All lengths from two through five are checked. With no initially low bit, use the all-high case.

Only when the ordinary one-low test falls short do we use the following argument. The verifier requires $.380\le p_-<p_+\le .410$, $.210\le h_-<h_+\le .233$ and $.018\le\theta\le .020$. Assume at least one initially low bit, and that no second low bit can be chosen after any such choice. We earn an extra amount $E$ above the four high-bit baseline $4B$, in addition to a modified one-bit charge. The verifier takes $E$ to be the minimum of the three bonuses below.

### Every bit initially low

Some ordered pair $i,j$ in the five, placed penultimate and last, gives $\Delta_i\ge .0025$. Suppose otherwise. Write $b$ and $d$ for the input entropy and forced omission mass at $i$ in any such pair. We have $b\ge\theta$. For $.018\le b\le .120$, inequality (1) of the [557 proof](../frontier/README.md) gives $d\ge .590-.020-b/.300$ since the two-bit tilt factor $F_2$ exceeds .300. Thus $.381bd\ge .0025$ by checking endpoints of a concave quadratic. For $.120\le b\le .400$, equation (2) of the five-bit proof with $Q=.590$ and $d_*=.007\le d_0$ gives the same result on thousandth intervals. One may use the smaller $Q$ because the squared positive-part term is nondecreasing in $Q$.

Therefore $b>.400$ and $d<.017$ by $.381bd<.0025$. In the event $X_i=0,X_j=1$, either the history outside the pair forces $i=0$, or there exists a positive row in this history. Union with that row supplies the partner with both bits set. Since $i$ is initially low and $F_1> .500$, the latter omissions have mass at most $.020/.500$ by the one-bit argument. This proves $\Pr(X_i=0,X_j=1)<.057$ for every ordered pair.

Pick a third bit $k$ of the five. It is revealed before the final pair. Predicting $X_i$ by $X_k$ has error below .114. Hence $b\le H(X_i\mid X_k)\le H(\mathbf1_{X_i\ne X_k})<.400$, a contradiction. Use the resulting pair and take bonus $.0025-B$. The other three bits are high since none could be selected second after $j$.

### Some bit initially high

Take an initially low $j$ and initially high $i$. Put $i$ last and $j$ penultimate. The preceding three bits are high because after selecting $j$ last they would all have been high even with $i$ known. If $j$ is now high use the all-high branch. Otherwise apply the one-bit charge below to $j$.

For final entropy at most .350 the bonus is the middle-range minimum minus $B$. For final entropy above .350 use the two witnesses and derivative .113, with the following adjustment for divergence shared with $j$.

Write $y$ for a witness's reference mass and $u$ for the upper bound on its actual output mass, both multiplied by $m$. For $y\ge1/8$ we may add $[y/4-.7u]_+$ in these units, alongside the original one-bit output charge. Indeed, if using this bonus, halve its reference mass before the entropy collapse. For actual scaled mass $a$ this releases $y/2-a\log 2\ge y/2-.7u$ in generalized divergence. By the [joint output argument](../../finite501/stages/451/README.md#2-joint-output-entropy) the edge payment for prices $x,z$ is
$$
 x+z-\|(x,z)\|_{10/9}.
$$
Its derivative in $x$ is $1-(x/\|(x,z)\|_{10/9})^{1/9}$. Throughout the reduction $x\ge1/16$ and $z\le16$ by the checked global price bound. The derivative is at most $1-257^{-1/9}<1/2$. One row touches at most one complete edge in this direction, so the loss is at most $y/4$. Apply the reductions successively even if the witnesses share an edge. No change is made at the empty row. This gives the third bonus, summed over the two witnesses including their derivative contributions and divided by 559 after taking the score minima.

## One low bit in either position

If $j$ is penultimate, each ambiguous history has at most two negative rows and at least one positive row. Their tilt ratios are bounded below by $\rho=\exp(-8.32t+3.27t^2)$ with $t=.334$. Thus $d_j\ge Q-b_j/F$ with $F=\mathcal H(1,\rho/2)$, also valid for $j$ last. The gain is at least $.381 b_j(Q-b_j/F)$. Put $x=\gamma-4B-E$. On $[0,\theta]$ choose a thousandth breakpoint such that this concave function pays $x$ from the breakpoint to $\theta$ by endpoint checks. Below it use the slope from the origin to the breakpoint rounded down to a thousandth. If necessary use the slope to $\theta$ on the whole interval. This is the routine `small`.

Combine nine tenths of this slope estimate with one tenth of the exact gain as in the five-bit calculation. The resulting input coefficient is checked positive. Conditioning on the additional bit $i$ can only decrease both the input and output conditional entropies, so complete $j$-edges still give the same lower bounds even with $j$ penultimate. The divergence adjustment above ensures that the original edge prices can be used. No gain from a different order is added to this order.

## Replay

Use all four [frontier checks at 1a12112](https://github.com/long-mathematics/frankl-union-closed-sets/tree/1a121128e5a93b1e0f3ad9810dfa8fe5ef8772b7/research/finite551/frontier) including verification of the ten Gram comparisons. Then run here with Python 3.10 or newer and assertions enabled.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB exchange.py ../frontier 7 | diff -u replay.txt -
```

The additional patch is relative to the original 1,153 leaves of the 551 proof. Of 1,223 resulting boxes, 30 need the exchange. In the [output](replay.txt) codes 22 and 24 use it, with 24 also needing the longer all-high middle range. Other codes are as in the 557 replay. The 601-set and 16-point goals remain open.
