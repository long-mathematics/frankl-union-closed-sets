# Recovering conditional divergence after an entropy charge

Research draft for independent review, 23 December 2026.

We extend the [empty-input estimate](../empty-input/README.md) to a branch with one low-entropy bit. The result uses the same parameter box, comparison, notation and interval $579\le m\le599$. For a given initial list suppose the free six contain a bit $L$ of simplex weight at most .200 with fully conditioned input entropy $b<.028$. Suppose each of the other five has fully conditioned entropy at least .028, with at least four at or above .155. Then the required residual gain holds on this branch. Other cases are open. In particular the calculation does not give a 601-set lower bound.

## The divergence retained by collapsing a block

For a final block $L$ of any size let $g$ be an occupied group of rows after erasing $L$. Write $\pi_A$ for the union law, $y_A$ for the reference mass, $\pi_g$ for the sum of $\pi_A$ on the group and $v_g=\|(y_A)_{A\in g}\|_{1/(1-\alpha)}$ with $0<\alpha<1$. For $D(x,y)=x\log(x/y)-x+y$, direct expansion gives
$$
 \sum_{A\in g}D(\pi_A,y_A)+\alpha\pi_g H(\pi(\cdot\mid g))
 =\sum_{A\in g}y_A-v_g+D(\pi_g,v_g)
 +(1-\alpha)\pi_g\mathrm{KL}\left(\pi(\cdot\mid g)\,\middle\|\,((y_A/v_g)^{1/(1-\alpha)})_{A\in g}\right).
$$
Use the norm drop for the edge calculation. The entire divergence $D(\pi_g,v_g)$ remains available on the projection. In the application $L$ is a single bit. The empty group consists only of the empty row by freeness, so omit it from this identity and keep the earlier empty-output credit.

Order four bits $U$ meeting the .155 condition immediately before $L$, and put the fifth high bit immediately before $U$. Apply the empty-input inequality to the family projected off $L$, with input the projected tilt and output reference $v_g$. Union commutes with projection, the probability of the empty projection is still $1/(mh)$, and all input and output histories used on $U$ are unchanged. The four entropy differences from conditioning on the two input histories instead of the union history are therefore available in full. The derivative argument of that note also applies, now with $d_i$ the mass of omission groups having no upward partner in the projection. Average the four orders with each bit last in $U$ once.

## Separate payments on the low bit

Use $\alpha=.1$. The [ambiguity bound](../six/README.md#selecting-the-bits-charged-to-edges) with no previous selections gives
$$
 \Delta_L\ge .381b\left(.594-b/\mathcal H(1,\exp(-8.32\cdot .2+3.27\cdot .2^2))\right)\ge .200b.
$$
Combining nine tenths of this inequality with one tenth of the definition gives
$$
 \Delta_L\ge .060b + (.9\cdot .133-.1\lambda)b+.1 b'_L.
$$
The last two terms, the norm drop and the unused row-price slack pay at least $.9707/m$ by the [one-direction edge calculation](../six/edges.py), including the five-edge order and mark allowance. Reserve the first term for the projection. No conditional divergence is used in the edge calculation.

## Checking the projected groups

Use $Y=my$ and $F=mh\mu$ on individual rows. Set $F_g=\sum_{A\in g}F_A$ and $Y_g=mv_g$. For $g$ in a fixed exterior fibre off $U$ after projection, write $j$ for its rank on $U$ and $u$ for the number of missing upward partners there. Use $G(x)=\exp(x)-1-x$ and $P(s,j)=15.570+46.2s-61s^2-13.067j$. In place of (3) of the empty-input argument use
$$
 F_g\left[9G(t+\log(Y_g/F_g))+7.2375u\right]
 +579\cdot .060 F_g H((F_A/F_g)_{A\in g})
 -\sum_{A\in g}\left[F_A P(s_A,j)+.078\right].
$$
The entropy term sums to $579\cdot .060 b$ after division by $mh$, at most the reserved amount in units of $m$ times gain. The terms involving $P$ and the constant are still counted per original row. Thus their expectations are unchanged. The minimization over $t$ and grid correction use the projected masses. The same transfer inequalities work on groups, with at most $j$ incoming edges per group.

[The integer check](mixed.py) uses the earlier singleton bounds. For a two-row group the ordered scores differ by at most .200. The code takes bins of width .005, including index differences up to 41, and combines the earlier thousandth enclosures. It uses
$$
 .933(Y_1+Y_2)\le Y_g\le Y_1+Y_2,\qquad
 F_g H((F_A/F_g)_{A\in g})\ge 2.772 F_1 F_2/(F_1+F_2).
$$
The first estimate follows from the norm inequality. For the second, binary entropy at $(1+x)/2$ equals $\log 2-\sum_{k\ge1} x^{2k}/(2k(2k-1))$. The coefficients sum to $\log 2$ by continuity at one. Bound every power by $x^2$ and use $\log 2>.693$. The lower bound increases in each input mass. The code brackets $\log(Y_g/F_g)$ by hundredths using lower and upper exponential tables and minimizes $G$ at the point nearest zero. Singleton and two-row groups share the transfers at every trial $t$.

The [log](replay.txt) gives five baselines worth more than 5.2965 at scale 599, plus more than .9707 and 2.2622 in units of $m$ times gain. Since $m\le599$, these exceed 8.4214, an upper bound on the requirement at scale 599. This is a sufficient test for the specified branch only.

Use the [previous prerequisites](../empty-input/README.md#arithmetic-and-replay) and run here with Python 3.10 or newer.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
```
