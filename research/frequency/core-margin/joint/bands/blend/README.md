# A common entropy interval for two clock nodes

[Previous bound](../clock/) · [Core output](checked.txt) · [Posterior output](posterior-checked.txt) · [Tail output](tail.txt) · [Research log](../../../../../ongoing.md)

**Computer-assisted research draft, 23 December 2026.** For a finite union-closed family of distinct sets with nonempty union we obtain the proposed lower bound on its maximum point frequency
$$
 \boxed{\displaystyle p_*\ge \frac{935723}{2314920}>0.40421396851.}
$$
The gain over the [previous fraction](../clock/) exceeds $0.00000082940$. This uses [Shao and Zhou, v1](https://aixiv.online/html/2612.04396v1) (SZ), their numerical certificate and the [labelled extension](../../../#2-equalizing-and-exposing-the-coordinates). Independent review of the mathematics is pending. The unrestricted $0.425$ target and Frankl's conjecture remain open.

## 1. Comparing the early nodes together

Keep the setup of the [additive surplus proof](../clock/) and take $\rho=.000048$. In SZ §3, fix all clocks on $R$ before drawing the auxiliary interpolation node. For one coordinate $i$ this fixes the ordinary prefix and hence **both** the ordinary entropy $e_i$ and a minimizing index $o$ for $g_i$. Resolve ties consistently. The node changes the coefficient of $g_i$, leaving its definition unchanged. We can thus require the two tables used in interpolation to have the same index and to certify intervals containing a common entropy.

For a table row $a$, write $[l_a,h_a]$ for its entropy interval and $z_a$ for its lower score on the left of SZ (3.8), including the unmarked mixture. Keep the revised R1 rows of the previous proof. Write $D=\min_{a\in R1}(z_a-\rho h_a)$. For $j=2,4$ define
$$
 F_j(u)=\min_{k,a,b}
 \big[(1-u)z_a+u z_b-\rho\min(h_a,h_b)\big],
$$
where $k\in\{0,1\}$, $a$ is in table $R(j+k)$, $b$ is in $R(6+k)$ and
$\max(l_a,l_b)\le\min(h_a,h_b)$. Here $k=0$ stands for $o=1$, and $k=1$ for $o=0$.

For clock time $T_i\in[0,.1]$ take $j=2$ and $u=10T_i$. For $T_i\in[.1,.2)$ take $j=4$ and $u=2-10T_i$. In both cases $u$ is the conditional probability of choosing the half node. The actual pair of rows is feasible in the minimum. Since $e_i\le\min(h_a,h_b)$, the expected surplus over $\rho e_i$ given the clocks is at least $F_j(u)$. This lower bound no longer depends on any other clock. The argument uses the local estimates with the transferred costs of SZ §3. The marginal probabilities of the nodes are unchanged, so the transfer identity and cancellation of the shifts still hold in expectation.

Each $F_j$ is concave as a minimum of affine functions. The mean surplus is therefore at least
$$
 .8D+.1\sum_{j=2,4}\int_0^1 F_j(u)\,du
 \ \ge\ .8D+\frac{.1}{16}\sum_{j=2,4}\sum_{a=0}^7
       \big[F_j(a/8)+F_j((a+1)/8)\big].
$$
The [rational calculation](check.py) gives a mean surplus at least $31848\cdot 10^{-11}$. This proves the required averaged inequality on $R$. The same calculation works for any interpolation among finitely many nodes with shared constraints. On a simplex of interpolation probabilities one may lower-bound the concave minimum by the affine interpolation of its vertex values.

## 2. Middle intervals

On $M$ use the [same corner comparison](../clock/#1-moving-two-interval-boundaries) with the following rows. Indices start at zero.

| Template | Index | Entropy interval | Common mask knot |
|---|---:|---|---:|
| M-b01c | 3 | $[.47,.471]$ | .735 |
| M-b01d | 0 | $[.471,.47666667]$ | .725 |
| M-b042 | 2 | $[.575,.57725]$ | .6725 |

The first two templates have constant marks and coefficient $.124$. Apply them to each record separately as in SZ §5. The third uses the original mixture with plain-s07. We use the original offsets and common-mask prices. The [three lines](coefficients.txt) list the new multipliers $G,A,C$ in that order, scaled by $10^{11}$. The [core check](checked.txt) also repeats the other 74 original intervals through $.575$.

For $e_i\in[.57725,.58]$ keep the [posterior argument](../#1-a-choice-before-sampling) except for $b_i^0\in[.300,.305]$, where $b_i^0$ is the mean posterior uncertainty after shifting. Outside that band the previous cases cover the required range and have rates above $.000054$. Inside it use the first M-b05 row throughout, with plain-s07 as before. Split the band at $.3025$ and take the tangent to $J(p,b)$ at the left endpoint of each piece. All choices depend on the forecast laws before sampling. Resolve ties by the earlier interval.

For each piece the [coefficients](posterior.txt) give four price values at $0,1/2,.67,1$, four endpoint multipliers and 324 ordinary multipliers, scaled by $10^{11}$. The [posterior replay](posterior.py) checks the price shape, the posterior vertices with a common choice of plane across both endpoints, and all ordinary corners. It also repeats the eight retained cases. Together these estimates prove SZ (2.3) at rate $\rho$.

## 3. Global conclusion

For SZ (2.4) repeat the [tail proof](../tail/#3-recovering-the-margin-inside-a-moment-band) with $\Delta=\rho-.000002$ and $C=2(1.515)(.5958)-.765-1+.124(.1316)-\rho=.0565444$. The [checks](tail.txt) certify 194 whole bands and refine 443. The small-end reserve $.00005$ still suffices.

By the [same cancellation](../tail/#6-global-conclusion), at pooled cap $.4042$ we have
$$
 (1+\delta)L\le(1-\nu)J+\nu Z,\qquad
 \delta=\rho/1.389=2/57875,\qquad \nu=889/1389.
$$
Here the rows are conditionally uniform on union-closed families given their labels, $L$ is the conditional input entropy, $J$ is the mean log size of a union product and $Z$ is the independent union entropy given both labels. For a single family of size $m>1$ take it with probability $t=\min(1,.4042/p_*)$ and the empty-set singleton otherwise. Then $L=t\ln m$ and $Z\le J=(2-t)L$, so $t\le1-\delta$. This proves the displayed frequency estimate. The one-row case is immediate.

## 4. Replay

Follow the [previous verification](../clock/#4-replay) with the pinned SZ archive and the same precautions for third-party code. Then run from this directory

~~~sh
set -euo pipefail
python3 -IBS check.py "$archive" | diff -u checked.txt -
python3 -IBS posterior.py "$archive" | diff -u posterior-checked.txt -
python3 -IBS tail.py "$archive" | diff -u tail.txt -
~~~

Linear programming was used to find the witnesses. The replay checks them by rational arithmetic. It does not check the mathematical reductions.
