# The last two sizes on sixteen columns

Computer-assisted research draft for independent review, 23 December 2026.

**Claim.** If a strict counterexample with at most 600 members exists, minimize the number of members and then the number of distinct nonzero columns. The normalized minimum has **exactly fifteen columns** and odd size from **579 to 599**. In particular, proving the sixteen-element bound would now imply the 601-member bound.

Use the [ordered-edge proof through 595](../sixedges/README.md) and the [seventeen-column proof through 599](../seventeen/README.md), including their mathematical prerequisites. It remains to exclude $m=597,599$ for at least sixteen columns. Use both sizes together with $M=599$, lower endpoint 597, sixteen marks and the same dimension adjustment. The verifier uses the same preliminary tests as the ordered-edge proof. We describe the additional test, code 46.

As there, after any initial list of at most three points take thirteen others. Among the lightest twelve take a free six $T$, meaning that only the empty member is contained in $T$. Any $j$ points of $T$ have combined simplex weight at most $j/(j+1)$. Build the low suffix backwards, each time selecting a lightest eligible bit of $T$ with input entropy below .018 given all bits outside that bit and the suffix. Stop when none remains. The other bits of $T$ go immediately before this suffix. Write $H$ for their [improved high-bit bound](../six/README.md#high-bits-and-the-last-bit) and $\gamma$ for the required gain after the empty correction.

## Counting unpaired omissions

Let $B_k(a)$ bound below the number of cube edges with exactly one endpoint in a specified collection of $a$ vertices of the $k$-cube. Starting with $E_0(0)=E_0(1)=0$, use
$$
 E_k(a)=\max_{i+j=a}\big(E_{k-1}(i)+E_{k-1}(j)+\min(i,j)\big),\qquad
 B_k(a)=ka-2E_k(a),
$$
with $0\le i,j\le2^{k-1}$. Indeed $E_k$ bounds internal edges from above by slicing along one coordinate. For $k=5,6$ the [integer check](witnesses.py) verifies
$$
 B_k((a+b)\bmod 2^k)\le B_k(a)+B_k(b)
$$
for all residues, with $B_k(0)=B_k(2^k)=0$. Thus the sum of the boundaries on any list of exterior fibres is at least the bound for the total size modulo $2^k$.

**No low bit.** On the six bits the fibre with empty exterior contributes six boundary edges. The remaining $m-1$ rows contribute at least 40 or 42, respectively. Each direction has at least one more unpaired omission than unpaired occurrence by strict failure. Thus the total number of unpaired omissions, summed over the six directions, is at least $(6+40+6)/2=26$. Choose a bit with at least five and put it last. At least four nonempty rows omit that bit and have no upward partner.

**Exactly one low bit $e$.** Suppose there are $r=5,6$ or $7$ complete edges in its direction. Project off $e$, retaining each distinct row once, and discard the empty row temporarily. There are $m-r-1$ remaining rows. In each of the five other directions the projected degree is at most $(m-1)/2-2$ by the [projection minimum argument](../../full-conjecture/projection/five-edges.md) since $\delta_i+j_i\ge2$. If every omission among these rows had a partner in all five directions, their total boundary would be at most
$$
 5\big(2((m-1)/2-2)-(m-r-1)\big)=5(r-4).
$$
But $B_5((m-r-1)\bmod32)$ exceeds this by 14, 10, 6 at size 597 and by 14, 6, 4 at size 599, in order of increasing $r$. Thus some direction has a nonempty unpaired omission on the projection. Put it immediately before $e$. Its entropy is at least .018 by the stopping rule.

## Pricing the witnesses

Use $X$ for the tilted draw with mass $F(s)/(mh)$ per row, $F(s)=\exp(-1.78s-3.27s^2)$, and $Z$ for the union of two independent draws. After projection use the pushforward of each law. Write $b$ for the conditional entropy of the chosen high bit and $d$ for the input mass forcing its omission. For $.018\le b\le.350$ use the [middle check](../six/README.md#high-bits-and-the-last-bit) with the following lower bound in the linear estimates. Put $Q=1-p_+$ and $D(t)=\mathcal H(1,\exp(-8.32t+3.27t^2))$, where $\mathcal H$ is unnormalized binary entropy. In the two cases respectively use
$$
 d\ge\max\{1/(Mh_+),\,Q-b/D(.500)\},
 \quad
 d\ge\max\{1/(Mh_+),\,Q-b/D(.667)-.013\}.
$$
The second follows from the [ambiguity estimate](../six/README.md#selecting-the-bits-charged-to-edges) since the two weights sum to at most $2/3$ and $.722\cdot.018<.013$. In the quadratic term the empty contribution alone suffices.

For $b\ge.350$ use the [two-witness derivative argument](../frontier/README.md#two-witnesses-for-the-last-high-bit). Each distinct nonempty unpaired omission of score $s$ contributes at least $.113 F(s)/h_+$ above $mH$ in units of $m$ times the gain. For a projected witness take the smaller score among its lifts, so the group has at least the mass used in this estimate. The new lower bound on $d$ is at most $5/(597h_-)$, checked below $Q$.

In either family an unpaired omission has only unpaired omissions as subrows, since a partner of a subrow would give one for the row itself by closure.

* Without projection choose the first four nonempty unpaired omissions in nondecreasing size. For the $j$th, of score $s$ and tilt $f=F(s)$, an upper bound on $m\Pr(Z=A_j)$ is
$$
 \frac{2jf+f^2+(j-1)(j-2)\exp(-1.78s-3.27s^2/2)}{mh^2}.
$$
There are at most $j$ proper subrows including the empty row. Ordered pairs of distinct nonempty proper subrows producing $A_j$ have scores adding to at least $s$ and squared scores adding to at least $s^2/2$.
* With projection choose one minimal nonempty unpaired omission. It has only the empty projected row as proper subrow. The latter has one lift since there are no singletons. The chosen row has at most two lifts with total tilt at most $2f$. The corresponding upper bound is $(4f+4f^2)/(mh^2)$.

For the projected charge, use the [collapse identity](../collapsed/README.md#the-divergence-retained-by-collapsing-a-block) with $\alpha=1/8$ on the single low bit. The norm drop goes to the edge payment. The remaining divergence on each projected row has reference equal to the $\ell_{8/7}$ norm of its lift references. This is at least the reference of the lift with smaller score. There is no projection charge on the empty row.

In both cases, given an upper bound $z$ on the scaled union mass and a lower bound $y$ on the scaled reference, the divergence pays at least $(1-e^{-a})y-az$ for each $a\ge0$. This follows by minimizing $D(x,Y)+ax$ in $x$ and using $Y\ge y$. The checker uses the inherited score intervals and the best tenth from 0 to 5. With no low selection it adds the four separate minima to $6H$ after division by $M$. With one low selection it keeps the smaller extra payment from the middle and witness tests, beyond the chosen high bit's baseline.

## Low selections

Use the [ordered-edge test](../sixedges/README.md#selecting-and-pricing-the-low-bits), including the degree slack check $4t\ge9$. For each selection test the direct gain first and use the slope and joint edge calculation if necessary. The number of low selections below counts direct payments too.

* For one selection, the target is $\max(H,\gamma-5H)$. If it pays directly, nothing else is needed. For at least eight edges, use the mark and seven ordinary edges, without a projected witness. For five, six or seven, add the projected extra payment above to the ordered-edge payment. The slope test uses the entire target before any projected payment.
* For two selections, both targets are $\max(H,(\gamma-4H)/2)$. Use the discount and division of ordinary slack for two charges.
* For at least three, take $T_0=\max(H,(\gamma-3H)/3)$. Use targets $T_0+\epsilon,T_0,T_0-\epsilon$ for the first three in selection order, with $\epsilon=.050/M$. Every later target is $H$. Use the discount and division for six. Round the common target and the shift separately upward, using the same rounded shift with both signs.

As in the previous calculation the weights in selection order are nondecreasing. With weight upper endpoint $u$ use $\min((j+1)u,.858)$ as a bound on the total selected through this step. Use $j=0,1,2$ respectively on the first three selections and $j=5$ for later ones. Thus all cases supply the required gain with no repeated use of divergence or degree slack.

## Replay

Use the [earlier verification through 595](../sixedges/README.md#replay) and its prerequisites. The new [checker](run.py) starts with the earlier 1,302 boxes, applies its own [patch](patch.json) and checks the six [Gram comparisons](extra.json) it uses in addition to those in the frontier proof. Its [edge table](ordered.py) changes the auxiliary edge count for the one-low selection to eight. The eleven-edge test for earlier codes still uses the original table in the six-coordinate directory. Run with Python 3.10 or newer and assertions enabled.

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB run.py ../frontier 4 | diff -u replay.txt -
~~~

The [recorded replay](replay.txt) covers 1,421 leaves. The projected boundary test handles the 82 leaves that reached code 46.
