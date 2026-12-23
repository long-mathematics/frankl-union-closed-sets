# Conditional divergence with several final coordinates

Research draft for independent review, 23 December 2026.

**Application.** Use the [six-coordinate calculation](../six/README.md), with $579\le m\le599$ and the [same box](../empty-input/cell.json) as in the [empty-input calculation](../empty-input/README.md). For a given initial list, suppose a free six outside it has **at least four** bits whose input entropy conditioned on all other bits is at least .155 nats. The required gain holds on this branch. The other two bits can have arbitrary weights and entropies. This includes cases with two low bits and extends the [one-low-bit calculation](../collapsed/README.md). It leaves other branches and boxes open.

## Splitting the reference mass

Order a free block last, with an initial part $U$ and a final part $L$. A group $g$ fixes all bits except $L$. Write $\mu_A=F_A/(mh)$ for positive input masses, $\pi_A$ for the law of the union of two independent inputs and $y_A=Y_A/m$ for the positive output reference. Let $b_i,b'_i$ be the input and output entropies given the respective preceding bits. Write $J_i$ for $b'_i$ minus the entropy of the output bit given both input histories.

On $L$ choose constants $0\le\alpha_i\le a<1$. At a leaf start with $V_A=Y_A$. Work back through $L$. At a node for bit $i$ set
$$
 V=\left(\sum_{c} V_c^{1/(1-\alpha_i)}\right)^{1-\alpha_i},
 \qquad Q_c=(V_c/V)^{1/(1-\alpha_i)},
$$
summing over occupied children. On $U$ do the same with $\alpha_i=0$. Thus at an exterior $E$ off $U\cup L$, $V_E=\sum_{g\mid E}V_g$.

For the divergence $R_*$ off the empty row, the quantity
$$
 R_*+\sum_{i\in L}\alpha_i b'_i
$$
splits into the following three terms.

1. The reference loss $\sum_g(\sum_{A\in g}Y_A-V_g)/m$.
2. The sum of divergences $D(\pi_E,V_E/m)$ over nonempty exteriors.
3. At each bit in the block the expected conditional divergence of the output transition from $Q$, multiplied by $1-\alpha_i$.

This follows by expanding the logarithms. The empty exterior contains only the empty row. Its loss and transition terms are zero. If the positive $\alpha_i$ are all .1, term 1 is at least the norm drop for the charged bits with all other bits fixed. Indeed, first sum over uncharged bits at their actual positions. Moving any such sum inside a charged norm can only decrease the result by the triangle inequality. Equivalently, the sum of norms over fixed uncharged patterns dominates the mixed norm. Thus the [joint edge charge](../six/README.md#joint-payment-for-any-subset) still applies.

Add $\sum_i(1-\alpha_i)J_i$ to term 3. This replaces the output transition in each divergence by its law given both input histories, averaged over the latter. Keep just the histories with exactly one input empty on the exterior. Freeness forces this input to be the empty row, and each output transition is the other input's. With $e=1/(mh)$ we obtain
$$
 2e\sum_{E\ne\varnothing}\mu_E K_E,\qquad
 K_E=\sum_{i\in U\cup L}(1-\alpha_i)
 \mathbb E_{\mu\mid E}\mathrm{KL}(p_i\Vert Q_i),
$$
as a lower bound, where $p_i$ denotes the input transition vector.

## A scalar bound for groups of any size

For a row $A$ let $p_i(A)$ be its chosen child probability and put
$$
 x_A=-\log\Pr_\mu(A\mid g),\qquad
 v_A=-\sum_{i\in L}\alpha_i\log p_i(A),\qquad 0\le v_A\le a x_A.
$$
Write $F_E=\sum_{A\mid E}F_A$, $\ell_A=\log(Y_A/F_A)$, $G(z)=\exp z-1-z$. Telescoping the transition logarithms gives, for any real $t$,
$$
 K_E+G(t+\log(V_E/F_E))
 =\frac{e^t V_E}{F_E}-1-t+
   \sum_{A\mid E}\frac{F_A}{F_E}(v_A-\ell_A)
 \ \ge\ \sum_{A\mid E}\frac{F_A}{F_E}G(t+\ell_A-v_A).
$$
Indeed Hölder at each node gives $V\ge\sum_c p_c^{\alpha_i} V_c$, so $V_E\ge\sum_{A\mid E} e^{-v_A}Y_A$. For the empty exterior the formula holds as well with $K_E=0$.

Suppose a singleton transfer check gives a lower bound on $F_A[C G(t+\ell_A)-P_A]$ depending only on the group's rank and missing upward neighbours. The same bound holds on summing
$$
 F_A[C G(t+\ell_A-v_A)-P_A+D x_A]
$$
over the group whenever $D\ge0$ and
$$
 D\ge .722\max\{0,\sup_A P_A+C[-a-\log(1-a)]\}. \tag{1}
$$
Here $C\ge0$. Fix a row and set $b=v_A/x_A$ (zero when $x_A=0$) and $p_A=e^{-x_A}$. For $z=t+\ell_A$, differentiating $e^xG(z-bx)$ gives $e^x(G-bG')$ at the shifted argument. Since $G-bG'$ has minimum $b+\log(1-b)$, integration from zero to $x_A$ yields
$$
 G(z-v_A)\ge p_A G(z)+(1-p_A)[a+\log(1-a)].
$$
Thus the shortfall from $p_A$ times the singleton bound, before paying for entropy, is at most
$$
 F_A(1-p_A)\max\{0,\sup_A P_A+C[-a-\log(1-a)]\}.
$$
Sum within the group. Its input probabilities are proportional to $F_A$ and sum to one. For any such probability vector
$$
 \sum_A p_A(1-p_A)\le .722 H(p).
$$
Indeed, splitting mass $r$ in proportions $u,1-u$ increases the left side by $2r^2u(1-u)$ and entropy by $r h(u)$. Use $h(u)\ge4(\log 2)u(1-u)$ from the [binary entropy expansion](../collapsed/README.md#checking-the-projected-groups) and $.722\cdot2\log2>1$. Start with one atom. This proves (1) suffices. The entropy payment averages to $D\sum_{i\in L} b_i$ under $\mu$. The argument permits a different $\alpha_i$ at each step, including zero.

## Applying the bound to the box

Here $p\in[.405,.406]$, $h\in[.221,.222]$, $W\in[.178,.179]$. Choose four bits as in the hypothesis for $U$. From the other two prepend to $L$ any bit with conditional input entropy below .018 given the bits outside the enlarged $L$. Stop when no such bit remains. Order any unselected bits of the six immediately before $U$. Their entropies are at least .018 by monotonicity under conditioning. Each bit of $U$ has entropy at least .155 in every order.

All the fixed-entropy lower estimates for $\Delta_i=b'_i-\lambda b_i$ apply to $\Delta_i-J_i$ because they condition on both input histories. Use the improved baseline $B$ with threshold .018 for unselected bits and $U$. On $U$ average orders putting each of its bits last once, just before $L$. As in the [four-bit transfer](../empty-input/README.md#an-application-using-four-of-the-six-coordinates), the derivative .05 gives an additional
$$
 7.2375\sum_{i\in U}d_i-579\cdot .05d_0
$$
in units of $m$ times gain. Here $d_i$ counts input mass in omitting groups without an upward partner **after erasing $L$**, and $d_0=1/(599\cdot .222)$. The nonnegative differences $d_i-d_0$ allow the lower endpoint 579. The conditional divergence estimate is unchanged across these orders since the transitions on $U$ have weight one and their sum is a chain rule.

### Selected weight at most .667

Reserve $.031 b_i$ on every selected bit. Use the previous transfer with $C=9\le 2/h$, $a=.1$, $D=579\cdot .031$ and
$$
 P_A=15.570+46.2s-61s^2-13.067j+.078/F_A-7.2375u,
$$
where $s$ is the row score, $j$ the rank on $U$ and $u$ the number of missing upward neighbours on $U$ in the projection. The replay bounds $P_A$ from above on thousandth intervals by dropping the negative $j,u$ terms. It uses $-a-\log(1-a)\le a^2/(2(1-a))$, giving (1).

For each exterior take $t$ the nearest tenth to $\log(F_E/V_E)$. This lies on the old grid since $V_E\le\sum Y_A$ and $V_E\ge4^{-.1}\sum Y_A$ by the norm bound on groups of at most four leaves. Indeed all the nested norms dominate the common norm of exponent $10/9$. On this box $-6<\ell_A<7$ directly from the price polynomial (the increasing quadratic part has maximum $-5.03412113+14.484426-3.03$ and the two power terms together are below .01 above score .5, while below .5 their sum is at most 3.71). The rounding cost is at most $9\cdot .0014$. Apply the old singleton inequalities to every row with the group's $j,u$. By (1) they give the same transfers for each group. A group has at most $j$ incoming and exactly $4-j-u$ outgoing edges. The [previous integer transfer](../empty-input/transfer.py) thus gives the same extra gain, exceeding 2.262, after the derivative and grid corrections. The reserve covers the entropy cost because $m\ge579$.

For each bit of $L$, apply the [six-bit ambiguity bound](../six/README.md#selecting-the-bits-charged-to-edges) with at most one previous selection and weight limit .667. The replay checks intervals of width .0001. Either $\Delta_i-J_i\ge .031b_i+1.050/599$, or $\Delta_i-J_i\ge .188b_i$. In the first case take $\alpha_i=0$. In the second take $\alpha_i=.1$ and use
$$
 \Delta_i\ge .9 J_i+.031b_i+(.9\cdot .153-.1\lambda)b_i+.1 b'_i.
$$
The edge table with discount and ordinary slack division for two charges gives at least $1.050/m$ per charged bit using term 1 above. It uses the mark for that direction and the ordinary lower endpoints. Unselected bits also give at least $1.050/599$ apiece. The total at scale 599 exceeds $4(1.0593)+2(1.050)+2.262>8.4214$, sufficient by the [log](replay.txt).

### Selected weight greater than .667

Both bits must be selected. For any positive simplex weight $w_i$, the common active marginal gives $W\ge p w_i^2$, so a single weight is below .667. Here we omit the transfer and the reserve. The original six-bit slope check through .018, using weight limit one, gives either $B$ directly or slope at least .158. In the latter case charge the edge as before with .158 replacing .153. In the direct case keep the unused slack of the direction's own mark.

For clarity, let $s_i$ denote the slack in units of $m$ on mark $M_i$, with $s_i\ge c_2+r w_i-J(1-w_i)$ in the notation of the [master calculation](../../finite401/manuscript/main.tex). The replay finds a positive lower bound $b_0$ on $s_i+1.7 w_i$ from the price grid and its interpolation allowance. The thirteen other marks therefore pay at least $13b_0-1.7(1-w_1-w_2)$. The two selected marks have already been included separately. No other mark can be an ordinary lower endpoint of a charged direction, since a lower endpoint missing that direction lies in its own maximal omission. The replay checks pairs of weight bins of width .005 whose upper endpoints sum to at least .667 and whose lower endpoints sum to at most one. For each bin it takes the smaller of the edge price and $599B$ plus the individual mark slack. Together with the other thirteen marks and four baselines this suffices.

## Reproduction

Use the [six-bit prerequisites](../six/README.md#replay) including the scalar checks. Run here with Python 3.10 or newer. This checks one branch on one box, with no change to the unrestricted bound.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
```
