# Charging the order of five edges in several directions at once

Research note for independent review, 13 December 2026

This refines the [joint entropy calculation](stages/451/README.md) for a normalized smallest counterexample, minimizing the number of sets first and then the ground size. It uses the [five-edge structure](https://github.com/long-mathematics/frankl-union-closed-sets/blob/4fd419ae1f7f7dc29835f97ce62951487338e9b8/research/full-conjecture/projection/five-edges.md) and needs no additional search over families. The 471-set proof is independent of the refinement.

## Two extra sources of information

Fix a direction $i$ among $k=2$ or $3$ charged directions. Write $w$ for its weight. A lower endpoint $A$ of a complete edge satisfies $A,A+i\in\mathcal F$, $i\notin A$. It cannot equal any omission witness $M_j$ for $j\ne i$. Indeed $A+i$ would then be a larger member still missing $j$. Also $A$ is nonempty because there are no singletons. Hence, apart from $M_i$, each lower endpoint is an ordinary row in the price bound. Credit it with
$$
 (c_0-J(s(A)))/k .
$$
This is safe even when lower endpoints coincide, since each direction uses a row at most once as a lower endpoint. The edge at $M_i$ and its unused mark credit are counted separately as before.

When there are exactly five edges the lower endpoints have order
$$
 L\subsetneq D\subsetneq B,C\subsetneq M_i,\qquad B\cup C=M_i.
$$
In particular $s(B)+s(C)-s(D)\ge 1-w$ by inclusion-exclusion and the support of the weights on maximal columns.

## Simultaneous lower bound

Let $E(s,w)$ be the cost of an ordinary edge in units of $m$ times the gain. Include the preceding credit, the joint output charge, and the input term with coefficient $[9(.381)d_*-\phi(1-p_-)]/10$. Use the earlier factors $.965$ for two final directions or $.965\cdot.96$ for three. For each fixed weight interval $[l,h]$ let $A_0,A_+,A_-$ be lower bounds for the minima of $E$, $E+s/2$ and $E-s/2$ over $l\le w\le h$ and $0\le s\le 1-w$. Then the contribution in addition to the mark edge is at least
$$
 \min\{5A_0,\ \max(4A_0,\ A_0+A_++2A_-+(1-h)/2)\}.
$$
Indeed, six or more edges leave at least five ordinary lower endpoints, whose individual costs are nonnegative. At exactly five, price $L$ with $A_0$, $D$ with $A_+$, and $B,C$ with $A_-$. The score inequality pays the final term. No coupled optimization over the four scores is needed.

The [integer implementation](stages/471/Frankl-edge-shape.py) shares the two inputs and two output reference masses of each rectangle across all seven tests. It evaluates the concave binary cost by the previous lower chords. The grid upper bound for $J$ on a subinterval has the same curvature allowance as the global one. These allowances cancel in the lower bound on unused price. Rounding an upper weight limit up to the next cell only weakens a lower bound.

## Timing and strength check

In the [471-set directory](stages/471/), run the [timing script](stages/471/Frankl-edge-shape.py) with `python3 -B Frankl-edge-shape.py`. The [timing log](stages/471/Frankl-edge-shape-replay.txt) records two passes on each of three nearby boxes with the same comparison index. Timings vary by machine. The baseline uses repeated calls to the previous threshold test with binary search to estimate seven contributions to precision .0001. The new method makes a single pass on a .005 grid. These are local timings for estimating all seven contributions, excluding the shared price envelope.

For all three boxes, in units of .0001 nats, the seven baseline values were $(22,26,26,28,21,25,26)$ and the simultaneous lower bounds rounded down were $(25,28,28,30,23,27,28)$. Time was 0.027–0.039 seconds versus 0.40–2.27 seconds on this workstation. The comparison uses the same price vectors. It gives no estimate of the speedup of a full proof replay. These directional estimates still require the corresponding selection hypotheses.
