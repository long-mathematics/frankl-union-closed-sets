# How many different points must occur exactly n times?

Research draft for independent review · 12 December 2026

**Proposed result.** Let $m=2n+1$ be the number of distinct members of a finite union-closed family with nonempty union. Assume all degrees are at most $n$. A column is tight if its degree equals $n$. Count identical incidence columns only once. Then the following lower bounds hold.

| Odd size $m$ | Minimum number of distinct tight columns |
|---|---:|
| 203 or 205 | 8 |
| 207 or 209 | 7 |
| 211 or 213 | 6 |
| 215, 217 or 219 | 5 |
| 221 through 231 | 4 |

Together with the [203-member proof](../tilt/README.md), this rules out **exactly three tight columns through 231 members**. In particular, at 203 sets at least eight distinct points would have to occur in 101 sets apiece. This conclusion in the indicated range does not require the family to be the smallest counterexample. For larger sizes, the general first-counterexample question remains open.

## Inputs

Use the notation, entropy comparison and triangle estimates of the 203-member proof, included in the archive. The two size-check trees in that earlier proof are separate. The new computation only uses the analytic argument and reruns all the triangle estimates. For up to fifteen columns use [the corrected 229-member result](../../finite179/notes/crossed-splits.md) through 227, and [its 235-member extension](../../finite179/notes/rank-products.md) for 229 and 231, both with the [marked-output correction](../../finite179/notes/MARKED-OUTPUTS.md) and their earlier dependencies. The calculation on at least sixteen columns does not need these smaller-ground inputs.

For odd $m$, if the empty row is absent, replace an inclusion-minimal row by the empty row. This preserves closure, nonempty union and the degree cap. It cannot increase the number of distinct tight columns. Only previously tight points unaffected by the replacement can be tight, and columns that were equal stay equal. Merge equal columns and apply the dichotomy by ground size after the replacement.

## Spending a missing occurrence once

Suppose at most $T$ distinct columns are tight, where $3\le T\le7$. Choose a set $I$ of exactly $T$ points including every tight point. Among the sixteen selected omissions include $M_i$ for each $i\in I$. This can be done since there are at least sixteen columns. Let
$$
 a=\sum_{i\notin I} w_i,
$$
where the weight vector from the quadratic tilt is supported on maximal columns. Every exterior degree is at most $n-1$, so
$$
 E_U S\le(n-a)/m.
$$
For every point $i$, the omission $M_i$ loses exactly weight $w_i$. This follows because a positive-weight column is maximal and can be contained in the column of $i$ only when it is that column. Thus the selected omissions indexed by $I$ have total score deficit $1-a$. The remaining $16-T$ selected omissions have deficit at most $a$.

Keep the same function $J$ and $c_0$ as in equation (7) of the earlier proof. For any real $b$ put
$$
 c(b)=\max_{0\le s\le1}\{J(s)-b(1-s)\}.
$$
Take $r\ge0$ and $l\ge r-t$, where $t\ge0$ is the coefficient of $s$ in the majorant. In the numerator in equation (7) replace the contribution
$$
 nt+16c_2+r
$$
by
$$
 nt+T c(l)+(16-T)c(r)+l.
$$
Indeed, before simplification the term is bounded above by
$$
 (n-a)t+T c(l)+(16-T)c(r)+l(1-a)+ra.
$$
The coefficient of $a$ is nonpositive. The slope $l$ can be negative because the score deficit on the selected $T$ omissions is known exactly. The same free parameter $a$ quantifies both the missing occurrences and the loss on the chosen large rows. No assumption of equal weights is used.

All other bounds and checks are unchanged. Each test contains the integers $10^8(c,A,B,t,z,u,v,l,r)$, and the verifier replaces $l$ by $\max(l,r-t)$ before evaluating both its envelope and its contribution. The calculations bound $T$ from above in the excluded case, so the conclusion is at least $T+1$.

## Reproduction

Extract the [verification archive](Frankl-tight-counts-verification.zip) in its own directory and run

```sh
sha256sum -c SHA256SUMS
python3 -IB check.py
python3 -IB audit.py
```

The standard-library checker verifies the triangle table and five scalar partitions, one per threshold $T$. Each partition applies across the entire corresponding size interval starting at 203. See the [replay log](Frankl-tight-counts-replay.txt). The audit is the same diagnostic on the OR, weighted distance and omission identities as in the preceding proof. These are computer-assisted research results for independent mathematical review.
