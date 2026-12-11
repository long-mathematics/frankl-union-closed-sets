# Replacing the traces of tight points

Research draft for review · 11 December 2026 · [Projection identities](tight.md) · [Replay](replacement_checks.txt)

**Proposed theorem.** Take a smallest counterexample with the empty member, minimizing the number of members and then the number of distinct nonzero columns. If exactly three points are tight, projecting out those three points must leave **at least 32 missing traces** over nonempty bases. Equivalently, for $m$ members and $q$ distinct projected rows,
$$
m\le 8(q-1)-31 .
$$

The proof uses the [151-member lower bound](../../../entropy/finite/universal-frontier/universal151/README.md). It changes the three marked coordinates into zero, one or two fresh coordinates. We allow different choices of traces at different bases while keeping the union constraints. It suffices to keep the degrees of all old exterior points below half for **every** possible way those points can occur in the defective bases.

## The information needed about each base

Use the notation of the [earlier argument](tight.md#a-gap-for-the-exact-three-case). Write $m=2D+1$ and let $T$ be the three points of degree $D$. The [two-deletion argument](../projection/README.md#exactly-three-tight-columns-of-a-minimum) ensures that every nonempty union-irreducible member meets $T$ in at most one point. No nonempty member is supported entirely on $T$. Write $Q$ for the distinct projected sets, called bases. Over each nonempty base $B$, let $L_B$ be the family of actual traces on $T$, and put $w_B=8-|L_B|$. Call the base defective if $w_B>0$. The empty base contributes the empty row alone and is excluded from all sums of missing traces. The earlier argument gives
$$
W=\sum_{B\ne\varnothing}w_B=8(q-1)+1-m\ge18.
$$

We use the following restrictions.

1. The traces over each nonempty base are upward closed within the cube on $U_B=\bigcup L_B$. Each available point can be added by adjoining a generator containing that point alone among the marks.
2. For **each** mark there is a nonempty base where it is unavailable. Otherwise adding that mark pairs all $D$ nonempty rows omitting it with all $D$ rows containing it. Erasing it leaves $D+1$ distinct rows and all remaining degrees at most $D/2$, a smaller counterexample.
3. For each mark the total imbalance over defective bases is zero. The imbalance of a trace family counts traces containing that mark minus traces omitting it. This follows because the original mark has degree $D$ among $2D$ nonempty rows and full cubes have zero imbalance.

The enumeration records only the multiset of defective trace families, called the profile. Occurrences are grouped by identical trace family, with ties ordered by increasing base size, breaking any remaining ties arbitrarily. Thus if two bases have the same trace family and one strictly contains the other, the smaller one has the earlier index.

## The replacement lemma

Choose $r\in\{0,1,2\}$ fresh points and put $R=2^r$. Keep the bare empty row. Over each nonempty full base use all $R$ traces on the fresh points. For each defective base choose a new trace family $K_B$, possibly empty, using only the profile and the parity of $q$. Write $v_B=R-|K_B|$. We will certify three conditions.

**Closure.** For trace families define $L*H=\{A\cup C:A\in L,\ C\in H\}$. Whenever two nonempty bases $B,C$ have union $E$, the original closure gives $L_B*L_C\subseteq L_E$. For every potentially occurring such triple we require $K_B*K_C\subseteq K_E$. Only a defective output needs checking. Represent all nonempty full inputs by a single extra type, which may stand for different bases. We skip a proposed triple if the same defective index is used twice as input and a different index as output. We also skip it if an input of the output's type is later in the chosen ordering, since that input cannot lie inside the output. All other triples passing the original inclusion are checked, including when an input is itself the output. This implies closure of the new family. Empty inputs preserve every row.

**Fresh degrees.** The total imbalance of each new point over the replacement traces at defective bases is nonpositive. The full fibres contribute zero, and the empty member makes the overall imbalance negative.

**Exterior degrees.** Fix an exterior point $x$. Write $\epsilon_B=1$ if $x\in B$ and $-1$ otherwise. Put
$$
u=2d_x(Q)-(q-1),\qquad
a=\sum_{\text{defective }B}\epsilon_B w_B,\qquad
b=\sum_{\text{defective }B}\epsilon_B v_B.
$$
The original imbalance over nonempty rows is $8u-a=2d_x-2D\le-2$ since $x$ is not tight. After replacement it is $Ru-b$. For **every** choice of signs on defective indices the checker requires
$$
Ru_*\le b,\qquad
u_*=\max\{z\in\mathbb Z:8z\le a-2,\ z\equiv q-1\pmod 2\}.
$$
This gives $Ru-b\le0$ for the actual $x$ and the empty row supplies strictness. The test uses no assumption about the incidence of an abundant point of $Q$ in the defective bases.

If all three conditions pass, we have a smaller counterexample provided at least one nonempty full base exists and $W<m-1$. Indeed the new size is at most $1+4(q-1)=1+(m-1+W)/2<m$. The number of nonempty bases is $(m-1+W)/8$, and the checker ensures that the number of defective indices is strictly less than $(150+W)/8$. Both conditions therefore hold over the tested range. This proves the lemma.

## Exhaustion and scope

For each even $W$ from 18 through 30 the [verifier](check_replacements.py) enumerates all multisets from the 40 possible defective trace masks satisfying the three profile restrictions. The absolute imbalance per coordinate of a mask is bounded by its number of missing traces, by comparison with a full cube. A partial profile with absolute imbalance exceeding the remaining missing mass can therefore be discarded. The verifier takes the least relabeling under all six permutations of the original marks. No permutation of the exterior ground is needed.

The [certificates](replacements.jsonl.gz) give one replacement for every resulting profile and each parity of $q$. Each JSON line is an array of the sorted original masks, the parity, $R$, and the replacement masks in corresponding order. Bit $j$ of a mask records the trace whose coordinate mask is $j$. A replacement mask of zero means no row over that base. For the exterior test the verifier accumulates all attainable signed pairs $(a,b)$ by starting at $(0,0)$ and adding either $(w_B,v_B)$ or its negative at each step. Equal pairs can be merged. The check passed on 2,706 profiles and both parities. This proves the claimed bound under the stated inputs. The general replacement test can also be used for larger missing mass or with more detailed information on base inclusions.

## The equality case

At $W=32$, the same calculation gives 2,520 profiles. The checker certifies 5,009 of their 5,040 profile and parity cases by replacement. Ten further cases contradict the product of two trace layers.

Indeed, suppose a trace $\{i,j\}$ occurs over a base $B$ where neither singleton $\{i\}$ nor $\{j\}$ occurs. Express $B\cup\{i,j\}$ as a union of generators and group them by mark, assigning any unmarked generators to the first group. Since each generator contains at most one mark, the two groups have unions $C\cup\{i\}$ and $D'\cup\{j\}$ with $C\cup D'=B$. Both $C,D'$ are nonempty proper subbases and they differ, since their union is $B$. Neither can have the empty trace, since joining that trace with the other group's row would produce a forbidden singleton at $B$. Thus two distinct defective indices supplying the required singleton traces must satisfy $L_C*L_{D'}\subseteq L_B$. The verifier checks this necessary condition in the remaining cases.

This leaves only **eleven profiles** and 21 choices of profile and parity, listed in the [replay](replacement_checks.txt). In each one, exactly five nonempty bases lack at least one available mark. At some other nonempty base the trace family is mask 254, the seven nonempty subsets of the three marks. These are necessary conditions for equality. We make no assertion that equality can occur.

To reproduce, from this directory run

~~~sh
python3 -IB check_replacements.py | diff -u replacement_checks.txt -
~~~

Only Python 3.10 or later and its standard library are needed. The arithmetic checks do not replace review of the mathematical reduction or implementation. This work was prepared with AI assistance.
