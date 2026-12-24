# Dense fibres give a 587-member bound

Computer-assisted research draft for independent review, 23 December 2026.

**Claim.** Every finite union-closed family of distinct finite sets with nonempty union and all point frequencies strictly below half has at least **587 members**, counting the empty set if present. The [trimming argument](../../finite501/stages/425/README.md#5-consequences-without-minimality) then gives degree at least 293 for the third most frequent distinct nonzero column.

If there is a failure through 586, minimize its size and then its ground size. Use the normalization, [579-member proof](../six/README.md) and its prerequisites. The minimum size $m$ is odd, $579\le m\le585$, and the number of distinct nonzero columns is at least fifteen. The computation treats this interval together with fifteen marks and the same dimension correction as the 579-member proof. The following structural argument applies through 599.

## A gap between fibre sizes

Let $T$ be a free six, so the fibre with empty exterior contains just the empty member. Consider either the original family on the six directions, or its projection off one direction $e$ with $r$ complete edges, using the other five directions. In both cases the exterior is the complement of $T$. Projection keeps just one copy of each projected row. Put $k=6$ or $5$ respectively, $n=2^k$, and $D=(m-1)/2$. In the projection take $5\le r\le7$. Every exterior point has degree at most $d=D$ in the original family and at most $d=D-2$ in the projection by the [projection minimum argument](../../full-conjecture/projection/five-edges.md). Indeed, the original degree deficit plus the number of complete edges through that point is at least two.

Consider only nonempty exterior traces. List the sizes of the occupied fibres in nondecreasing order. A suffix of length $l$ with minimum $h$ and preceding size strictly less than $2h-n$ is special. Use preceding size zero for the entire list. Any two fibres in the suffix share at least $2h-n$ masks. Union with the same mask on both sides puts each such mask in the fibre over the union of their traces. Thus the suffix traces form a union-closed family.

Such a suffix has at most 35 entries since its minimum is at least 17 and the total is at most 598. Adjoin the empty trace. By the 579-member bound some exterior point belongs to at least $\lfloor l/2\rfloor+1$ suffix traces. Hence the sum of the smallest $\lfloor l/2\rfloor+1$ sizes in the suffix is at most $d$. This also follows by minimality whenever $l+1<m$.

Use the [cube boundary recurrence](../boundary/README.md#counting-unpaired-omissions) to compute $B_k(a)$, a lower bound on the number of boundary edges of a fibre of size $a$. The [profile check](witnesses.py) gives the following strict inequalities for every odd $579\le m\le599$.

| Directions | Sum of sizes with nonempty exterior | Sum of boundary sizes |
|---|---:|---:|
| Six | $m-1$ | $>36$ |
| Five after projecting off $e$ | $m-r-1$ | $>5(r-4)$ |

For each row of the table enumerate all nondecreasing lists with that total whose sum of $B_k(a)$ is within the proposed boundary cap. Recursively append a nonfull size at least as large as the previous one, subtracting its size and boundary cost. Whenever the remaining total is divisible by $n$, also test the completion by full fibres. Every completed list violates the suffix inequality. This finite enumeration involves only fibre sizes.

On six directions each point has at least as many unpaired omissions as unpaired occurrences on the nonempty exteriors, by strict failure after allowing for the empty row. Thus there are more than eighteen unpaired omissions on these exteriors in total. Some direction has at least four. On five projected directions, if there were no unpaired omissions on these exteriors, the boundary in each direction would be at most $2(D-2)-(m-r-1)=r-4$. This proves the existence of a nonempty unpaired omission in some projected direction.

## Completing the entropy estimate

Use the [five-coordinate proof](../README.md), the [six-coordinate proof](../six/README.md), the [ordered-edge lemma](../sixedges/README.md) and [witness prices](../boundary/README.md#pricing-the-witnesses), including their mathematical prerequisites. The new replay uses $M=585$ everywhere, with 579 in the union mass denominators. Use the old preliminary tests first. For the additional test, code 47, take the initial list of up to three points, then twelve outside it. Use the following two cases from the six-coordinate proof.

1. An absent nine-set in the lightest eleven gives a free six $T$ among them. Choose a lightest eligible low bit at each step.
2. Otherwise take any free six among the twelve. Every one of the lightest eleven has at least eleven complete edges. If the twelfth is in $T$ and initially low, select it first. It cannot become eligible later if initially high.

Build the low suffix backwards with threshold .018 as before. Put the rest of $T$ immediately before it. Write $H$ for the improved high-bit bound and $g$ for the required gain after the empty correction. The targets for one or two selected low bits are respectively
$$
 A=\max(H,g-5H),\qquad B=\max(H,(g-4H)/2).
$$
With at least three selections put $C=\max(H,(g-3H)/3)$. The first three targets are $C+e,C,C-e$ in case 1, where $e=.025/M$, and all $C$ in case 2. Later targets are $H$. Round the common targets and shift up separately, keeping the same shift with both signs.

**No selection.** If any bit of $T$ weighs at least .500 use the mark credit for this bit and the six baselines. The credit is bounded below by the mark envelope less the same envelope restricted to scores at most .500, using the same curvature allowance. Otherwise put a direction with four nonempty unpaired omissions last and use the four-witness argument, with the middle test through .350.

**One selection.** For weight at most .280 and five through seven edges, project off the selected bit. The five-direction result supplies the projected witness. Put its direction immediately before the low bit. The two weights sum to at most .667 in case 1. In case 2 the selected bit must be the twelfth, so they sum to at most .560. Use the projected payment from the boundary proof, including the middle test and the divergence after collapse. The slope test still uses the entire target $A$. For at least eight edges in the same weight range use seven ordinary edges and the mark. For weights above .280 use the ordered-edge bound alone.

**Edge calculations.** Use the direct test or the slope and edge test for each selected bit. With entropy coefficient $1/b$, combine $(b-1)/b$ times the slope with $1/b$ times the exact gain, verifying that the input coefficient stays positive. The [eighth](ordered.py) and [tenth](ten.py) calculations use the same four-base order estimate, with $t\ge9/4$ for degree slack. The latter uses the norm and discount of the original six-bit proof. For a given selection count the coefficient stays fixed across all charged bits. With one selection choose $b=8$ through weight .500 and $b=10$ above. With two use $b=8$ in case 1 and $b=10$ in case 2. Use $b=10$ for three or more. The discount and division of ordinary credit use one, two or six directions respectively.

For the slope test in case 1, with weight bin upper endpoint $u$ and $j$ previous selections, use the cumulative weight limit $(j+1)u$, also capped at .667 for two selections or .858 generally. The weights are nondecreasing because removing conditioning cannot decrease conditional entropy. After the first three selections use $j=5$ as a common upper bound. In case 2 use a cumulative limit of one after the first selection, and at most one, two or five previous selections for the second, third or later positions respectively. Every position after the first then has weight at most .500 and can use ten ordinary edges and the mark. These checks establish the gain in both cases without combining charges from different orders.

## Replay

Start with the [six-coordinate prerequisites](../six/README.md#replay). The [checker](run.py) uses the 1,302-leaf partition from the frontier calculation with its own [patch](patch.json) and [nine further Gram comparisons](extra.json). It verifies the fibre counts through 599. The entropy calculation here covers only 579 through 585. Run from this directory with Python 3.10 or newer and assertions enabled.

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB run.py ../frontier 8 | diff -u replay.txt -
~~~

The [recorded replay](replay.txt) checks 1,795 leaves. The final test with dense fibres handles 73 of them.
