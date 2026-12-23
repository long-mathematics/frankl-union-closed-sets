# The empty input and conditional divergence

Research draft for independent review, 23 December 2026.

**Scope.** We give a general inequality and a test on one parameter box of the [six-coordinate proof](../six/README.md). Throughout $579\le m\le599$ the test pays the full required gain on that box **if the six final coordinates each retain at least .028 nats of input entropy given all other coordinates**. The remaining cases and other boxes are open. There is no new unconditional size bound here.

## A conditional term in the entropy gain

Let $X,X'$ be independent draws from a strictly positive law $\mu$ on a finite union-closed family containing the empty set. Write $Z=X\cup X'$, $e=\mu(\varnothing)$, and let $U$ be a free set of coordinates, meaning that no nonempty member lies inside $U$. Use a positive reference mass $y_A$ for each row, without requiring normalization. Write
$$
 R_*=\sum_{A\ne\varnothing}D(\Pr(Z=A),y_A),\qquad D(x,y)=x\log(x/y)-x+y.
$$
Order $U$ last, and let $J_i$ be the difference between the entropy of $Z_i$ given its output history and that given both input histories. For each occupied exterior $E$ off $U$ let $\mu_E$ be the conditional input law on the fibre, and $\nu_E$ the normalized restriction of $y$. Then
$$
 \sum_{i\in U}J_i+R_*\ \ge\ 2e\sum_E\Pr(X\setminus U=E)\,\mathrm{KL}(\mu_E\Vert\nu_E). \tag{1}
$$

To see this, split the divergence on each nonempty exterior into the divergence of the total masses and the conditional divergence multiplied by the output mass. Discard the former. Apply the chain rule to the latter. In each position, adding $J_i$ replaces the conditional output law in the first argument of the relative entropy by the law given both input histories, averaged over those histories. This follows by expanding the logarithms, since the output history is a function of the two input histories. The empty exterior has only the empty row, so it costs nothing.

Keep only histories in which one input has empty exterior and the other does not. This event is visible before the first bit of $U$. The first input is then forced to be empty and the conditional bit law is that of the second input. Summing by the chain rule and allowing either choice of empty input proves (1).

The fixed-entropy estimate starts **after** conditioning on the two input histories. It therefore leaves all of $J_i$ available. The separate price for the empty output is also untouched.

## An application using four of the six coordinates

Use the simplex scores $s=s(A)$, $F(s)=\exp(-1.78s-3.27s^2)$, $\mu(A)=F(s)/(mh)$ and output prices $y_A=Y(s)/m$ of the previous calculation. Take
$$
 .405\le p\le .406,\quad .221\le h\le .222,\quad .178\le W\le .179
$$
with $p=\mathbb E_\mu s$, $W=\mathbb E_\mu s^2$ and every input marginal at most $p$. For the [chosen comparison](cell.json) the reference has
$$
 \log Y(s)=-5.03412113+12.704426s-6.3s^2
             +2.29702030(1-s)^{14}+1.41274425(1-s)^{16}.
$$
For any requested initial list, choose a free six as before. Assume the six fully conditioned input entropies are each at least .028. Less conditioning only raises the input entropies. In any order the improved high-bit baseline $B$ thus applies with threshold .028.

If fewer than four fully conditioned entropies are at least .155, at least three are in $[.028,.155)$. One of those points weighs at most $1/3$. Put it last. The one-bit ambiguity factor at .334 exceeds .309, so for this bit with entropy $b$ the gain is at least $.381b(.594-b/.309)$. The minimum on the interval occurs at an endpoint. This and five baselines suffice by [the replay](replay.txt).

Otherwise choose four such high-entropy coordinates $U$ and order them last. Put $d_0=1/(599\cdot .222)$. For $i\in U$ let $d_i$ be the input mass of rows omitting $i$ whose partner with $i$ is absent. When $i$ is very last, this is the mass of histories forcing omission. The derivative of the improved quadratic gain in the forced mass is bounded below by
$$
 .155(.3819-1.074^2/20)>.05.
$$
Hence we get $.05(d_i-d_0)$ beyond the baseline at this position. Average over four orders with each bit last once. The sum of the six actual entropy increments is independent of the order. The right side of (1) is also independent of these orders, so this leaves, in units of $m$ times gain, at least
$$
 9\,\mathbb E_E\mathrm{KL}(\mu_E\Vert\nu_E)
 +7.2375\sum_{i\in U}d_i-579\cdot .05d_0. \tag{2}
$$
Here $2me=2/h\ge9$, and we use $m\ge579$ on the nonnegative forced-mass improvement. We need no separate divergence charge on unpaired rows.

## A check using one scalar per fibre

Write $j=|A\cap U|$, and let $u$ count positions in $U$ missing from $A$ for which the upward neighbour is absent. Thus $\mathbb E_\mu u=\sum_i d_i$. Define
$$
 L(s,j)=15.570+46.2s-61s^2-13.067j,\qquad
 G(r)=\exp(r)-1-r,\qquad \ell(s)=\log(Y(s)/F(s)).
$$
For each fixed exterior fibre, dividing the minimum over real $t$ of $\sum_A F(s)G(t+\ell(s))$ by $\sum_A F(s)$ gives its relative entropy in (1). The minimum is at $t=\log(\sum_A F/\sum_A Y)$ by differentiation. Since $|\ell|<10$, the minimum is inside $[-10,10]$. Replacing it by the nearest tenth increases the normalized expression by $G(\delta)\le.0014$ for $|\delta|\le.05$, using $G(\delta)\le .05^2/(2(1-.05))$.

For each such grid value $t$ we check that the following expression sums to a nonnegative number on every fibre.
$$
 F(s)\big[9G(t+\ell(s))+7.2375u-L(s,j)\big]-.078. \tag{3}
$$
Indeed let $a_j,b_j$ be uniform lower bounds for (3) at $u=0,4-j$ respectively. For each $j$ choose a nonnegative transfer $z_j$ along every present upward edge starting at rank $j$. With $z_{-1}=z_4=0$, it suffices to have
$$
 a_j+(4-j)z_j\ge jz_{j-1},\qquad b_j\ge jz_{j-1}.
$$
Linearity in $u$ gives the corresponding inequality with $4-j-u$ outgoing edges. There are at most $j$ incoming edges. On summation all transfer terms cancel. [transfer.py](transfer.py) chooses the smallest nonnegative $z_j$ satisfying the first inequality rounded up to the working grid. This check works for any occupied set of masks in the fibre.

Divide the sum of (3) by $mh$, use the grid correction, then take expectations. Since $\mathbb E_\mu j\le4p$ and $\mathbb E_\mu[1/F]=1/h$, (2) is at least
$$
 15.570+46.2(.405)-61(.179)-13.067\cdot4(.406)
 +.078/.222-9(.0014)-579\cdot .05d_0>2.262.
$$
This exceeds the residual requirement $599(\gamma-6B)<2.066$. The comparison is conservative since the additional gain was multiplied by $m\le599$.

## Arithmetic and replay

Use units of $10^{-12}$ for the transfer calculation. On each thousandth score interval the endpoints of $\ell$ are computed to within four units by integer division. Its absolute second derivative is at most $6.06+182(2.298)+240(1.413)<900$. The deviation from the chord is at most $900\cdot10^{-6}/8$, covered with rounding by the allowance .000120. Minimize $G$ at the point nearest zero in this enclosure. To bound exponentials from below use $(1+x/2^{38})^{2^{38}}$ with a positive base and round down at scale $10^{36}$ on each squaring. For the upper bound on $F$ invert the lower bound on $1/F$. The two units of slack for $-\log F$ cover the floors in its endpoint evaluation. The sign of the bracket in (3) determines which endpoint bound on $F$ is used.

Use the [six-coordinate replay and its prerequisites](../six/README.md#replay), then run here with Python 3.10 or later and assertions enabled.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
```
