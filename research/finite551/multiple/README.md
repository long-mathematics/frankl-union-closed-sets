# Several projected witnesses give a 591-member bound

Computer-assisted research draft for independent review, 23 December 2026.

**Claim.** Every finite union-closed family of distinct finite sets with nonempty union and all frequencies strictly below half has at least **591 members**. Count the empty member if present. Its third largest degree among distinct nonzero columns is at least 295 by [trimming](../../finite501/stages/425/README.md#5-consequences-without-minimality).

Use the [587-member proof](../dense/README.md), including its reductions and numerical prerequisites. It suffices to exclude a normalized minimum of size 587 or 589. We keep the same fifteen marks, dimension correction, two ways of choosing the six final bits and threshold .018. Set $M=589$. In the [replay](run.py) the additional test is code 48.

## More unpaired omissions

Use the [dense fibre argument](../dense/README.md#a-gap-between-fibre-sizes) for odd $587\le m\le599$. We again work on nonempty exterior traces. For six directions the total boundary exceeds 60. On projecting off one direction with $r$ complete edges, the total on the five remaining directions exceeds
$$
 5(r-4)+10\,1_{r\le7}\qquad(5\le r\le10).
$$
These are the assertions of the [integer profile check](witnesses.py). For a direction on $N$ rows with degree $d$ and $u$ unpaired omissions, the boundary is $2u+2d-N$. Before projection $2d-N\le0$, and after projection $2d-N\le r-4$. Thus some direction has at least six unpaired omissions in the first case. In the projected case some direction has at least two for $r\le7$, and at least one for $8\le r\le10$.

Use the [witness payment](../boundary/README.md#pricing-the-witnesses) with the following changes. The middle test ends at .320. At higher entropies the derivative in the forced mass is at least $.320(.3819-1.074^2/20)>.103$. One may use the improved quadratic estimate there even if the middle test uses the old one. Use 587 as the lower size endpoint. The new forced mass lower bound is at most $7/(587h_-)$, checked below $Q$. In the unprojected case take the first six nonempty unpaired omissions in order of increasing size. The same counting formula works for every index through six.

In the projected case take the first one or two. For index $j$ there are at most $j-1$ proper nonempty subrows in the projection and every union producing this projected row uses the row itself. The empty row has just one lift and each other projected row has at most two. Thus if $s$ is the smaller lift score and $f=F(s)$, the scaled union probability is at most
$$
 \frac{4(2j-1)f+4f^2}{587h_-^2}.
$$
Indeed the unnormalized input weight of all proper subrows is at most $1+2(j-1)$ and that of the row itself is at most $2f$. Use just the lift of score $s$ in the lower bounds on forced mass and reference. Distinct witnesses use disjoint projected groups. Take the smaller of the sum of witness payments and the middle surplus for the chosen bit.

## Charging the final bits

Write $g$ for the required gain after the empty credit, $H$ for the improved high-bit baseline and $A_i=\max(H,(g-(6-i)H)/i)$. All remaining high bits keep their baselines. Use the same direct tests, slopes and edge calculations as in the preceding proof. These are the changes.

* **No low selection.** A bit weighing at least .400 gives enough mark credit. Otherwise use the direction with six witnesses last and .400 as the middle-test weight cap.
* **One selection.** Its target is $A_1$. Through weight .500 use the eighth coefficient. For $r\ge11$ use the mark edge and ten ordinary edges. For weight at most .330 and $r\le7$ use the ordered-edge payment plus the two-witness projected payment. For the same weights and $8\le r\le10$ use the mark and seven ordinary edges plus one projected witness. In case 1 the chosen pair of directions has total weight at most $2/3$. In case 2 the selected bit is the heaviest of the twelve whenever $r\le10$, so the two weights sum to at most .660 in this range.
* For selection weight from .330 through .500 and $r\le10$, use the ordered-edge payment with the smaller of one projected payment and the mark credit for weight at least .167. Indeed, if the two weights sum to more than .667, the unselected direction has weight greater than .167. Its mark is separate from every ordinary base of the selected direction. For weight above .500 use just the ordered-edge bound with the tenth coefficient.

In multiple selections the table gives target adjustments in units of $1/M$, in selection order. The common target is $A_i$ for the first $i$ positions and later positions receive $H$. The discount and division of ordinary slack use the last column. The cases are those of the [587-member proof](../dense/README.md#completing-the-entropy-estimate).

| Case | Selections | $i$ | Adjustments | Entropy coefficient | Direction count |
|---|---:|---:|---|---:|---:|
| 1 | 2 | 2 | +.040, −.040 | 1/8 | 2 |
| 1 | 3 | 3 | +.040, 0, −.040 | 1/8 | 3 |
| 1 | 4 to 6 | 4 | +.048, +.029, 0, −.077 | 1/10 | 6 |
| 2 | 2 | 2 | −.075, +.075 | 1/10 | 2 |
| 2 | 3 to 6 | 3 | −.040, +.020, +.020 | 1/10 | 6 |

The checker rounds targets upward and reuses the same integer shifts with both signs. In the last row it rounds the two positive halves up sufficiently to cover the first shift. In case 1 use nondecreasing weights and bound the first $j$ weights by $j/(j+1)$, rounded up to a thousandth, and by $j$ times the bin upper endpoint. After the fourth selection use the bounds for six. In case 2 use the actual bin upper endpoint for the first selection and one for the cumulative weight at all later steps. Each later step has at least eleven edges. Each table row supplies the entire required gain.

## Replay

Run the [587-member verification and its prerequisites](../dense/README.md#replay) first. The same partition and nine Gram comparisons are used here. The new profile assertions cover 587 through 599. Only the two sizes 587 and 589 are tested in the entropy calculation.

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB run.py ../frontier 8 | diff -u replay.txt -
~~~

The [recorded replay](replay.txt) covers 1,795 leaves. The multiple-witness test handles the last 127.
