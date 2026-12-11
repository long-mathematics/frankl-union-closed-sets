# Mean frequency for regular linear systems of nine-element generators

**Theorem.** Let $\mathcal E$ be a nonempty finite collection of nine-element sets. Suppose two different members of $\mathcal E$ share at most one point, and each point belongs to exactly $d$ generators. Let $V=\bigcup\mathcal E$ and let $\mathcal F$ consist of all distinct unions of subcollections, including the empty union. Then
\[
  P=\frac{1}{|V|\,|\mathcal F|}\sum_{A\in\mathcal F}|A|\ge\tfrac12.
\]
For $2\le d\le31$ the bound is at least $5034/10000$. In particular some point is abundant. Omitting the empty union only raises the mean.

The starting point is the edge-fiber count in [Long, Two entropy laws for distinct unions, Chapter V](https://github.com/long-mathematics/frankl-union-closed-sets/blob/main/generators/two-laws/counting/counting.md). The refinement keeps the exact number of full generators through a point and the way that number and the removability of the point change across each fiber. The certificate uses integer arithmetic alone.

## 1. Full generators and removable points

A generator $e$ is full at a row $B$ when $e\subseteq B$. For $v\in B$ let $t_B(v)$ be the number of full generators containing $v$. Each point in a row has a full generator supporting it. Conversely this condition suffices for membership in $\mathcal F$. A leaf is a point of coverage $t_B(v)=1$. A point is removable if $B\setminus\{v\}\in\mathcal F$.

Removing $v$ fails precisely when some other point $x$ has every full generator through $x$ containing $v$. By linearity there is at most one generator containing both. Hence $v$ is nonremovable precisely when a full generator through $v$ contains a leaf different from $v$. For $t_B(v)=1$, removability means that $v$ is the sole leaf of its generator. For $t_B(v)\ge2$ let $a_B(v)$ count the full generators through $v$ having at least one leaf. Removability means $a_B(v)=0$.

## 2. The fiber of a fixed generator

For a fixed $e$, group rows $A$ by $B=A\cup e$. The row $B$ occurs once in this fiber, and $e$ is full there. Write $L$ for its leaf set at $B$, $b=|L|$. Every other row of the fiber omits all of $L$, since no other full generator at $B$ can support a leaf. Define
\[
 \mathcal D=\{J\subseteq e\setminus L:B\setminus(L\cup J)\in\mathcal F\}.
\]
It contains $\varnothing$. Indeed, deleting $L$ can disable only $e$, and each nonleaf has another support. The family $\mathcal D$ is a down-set. Each omitted nonleaf has a full support at $B$ that meets $e$ only in that point, so it can always be restored on its own.

Call a nonleaf $v$ available if $\{v\}\in\mathcal D$. This occurs precisely when no full generator through $v$ other than $e$ has a leaf. To see this, a leaf of another such generator lies outside $e$ and loses its only support upon deletion of $v$. Conversely, a nonleaf of $e$ other than $v$ keeps a support avoiding $v$ by linearity. A point outside $e$ that loses all supports must be a leaf of another generator through $v$, by the same argument as in Section 1. Thus for $b=0$ availability means removability at $B$, and for $b>0$ it means $a_B(v)=1$.

Let $r$ be the number of available points, $z=|\mathcal D|$, and $s$ the number of rows other than $B$ in the fiber. Then
\[
 0\le r\le9-b,\qquad 1+r\le z\le2^r,\qquad s=z-\mathbf1_{b=0}.
\]
For each nonleaf $v$ put $w_v=|\{J\in\mathcal D:v\in J\}|$. For unavailable $v$, $w_v=0$. For available $v$,
\[
 \max(1,z-2^{r-1})\le w_v\le \min(\lfloor z/2\rfloor,z-r).
\]
The lower bound counts the singleton and uses the number of possible subsets avoiding $v$. The upper bound pairs omissions with restorations and counts the empty set and $r-1$ other singleton sets.

Here is the key transition. Write $t=t_B(v)\ge2$ and $R=\mathbf1_{\{v\text{ removable at }B\}}$. Among the $s$ other rows, $v$ is absent in $w_v$ rows. In all $s-w_v$ rows containing $v$, its coverage is exactly $t-1$. Only $e$ among the generators through $v$ can change, since the others meet $e$ at $v$ alone. In exactly $w_v-R$ of these rows, $v$ is removable. Indeed each row missing $v$ can restore it, and all removals arise this way. The restored row equals $B$ precisely once if $R=1$ and never otherwise.

## 3. An integer score for each incidence

For $2\le d\le31$ use the row of coefficients in [verify_nine.py](verify_nine.py). The entries are $G,A_1,B_1$ followed by $(A_t,B_t,C_t,D_t,E_t,F_t)$ for $t=2,3,4$. The block for $t=4$ is used for all $t\ge4$.

Assign a score to each triple $(A,e,v)$ where $A\in\mathcal F$, $e\in\mathcal E$ and $v\in e$. A missing point has score $G$. If $v$ is present and $e$ is nonfull, its score is
\[
 E_{t_A(v)+1}+\mathbf1_{\{v\text{ removable at }A\}} F_{t_A(v)+1}.
\]
If $e$ is full, use $t=t_A(v)$ and let $b$ count its leaves at $A$. For a leaf the score is $A_1+\mathbf1_{b=1} B_1$. For a nonleaf the score is $A_t$ plus the following adjustment.

| Condition | Adjustment |
| --- | --- |
| $b=0$ and available | $B_t$ |
| $b=0$ and unavailable | $0$ |
| $b>0$ and available | $C_t$ |
| $b>0$ and unavailable | $D_t$ |

**Point bound.** At any fixed row and point sum over its $d$ generators. For absence this sum is $dG\le-5034d$. For presence, let $t$ be coverage. At $t=1$ set $a=0$ for a removable leaf and $a=1$ otherwise. At $t\ge2$ put $a=a_A(v)$. The sum over full incidences is
\[
 \begin{cases}
 A_1+\mathbf1_{a=0}B_1 & t=1,\\
 tA_t+tB_t & t\ge2,\ a=0,\\
 tA_t+C_t & t\ge2,\ a=1,\\
 tA_t+aD_t & t\ge2,\ a\ge2.
 \end{cases}
\]
For instance if $a=1$ the unique full generator with leaves contributes $C_t$ in addition to $A_t$, and the others with no leaves are unavailable. Add $(d-t)(E_{t+1}+\mathbf1_{a=0}F_{t+1})$ for nonfull incidences. The checker verifies a total at most $4966d$ for every $1\le t\le d$, $0\le a\le t$.

**Fiber bound.** Sum over all rows of a fixed fiber and all points of $e$. Its leaves at $B$ contribute
\[
 b A_1+\mathbf1_{b=1} B_1 + bsG.
\]
For each nonleaf write $T$ for its full score from the table. Its total contribution by Section 2 is
\[
 T+w_v G+(s-w_v)E_t+(w_v-R)F_t.
\]
For each $b,r,z$ the checker uses the least possible contribution separately over available and unavailable nonleaves and multiplies by $r$ and $9-b-r$, respectively. It suffices to check $2\le t\le\min(4,d)$ because all larger blocks agree, and to check endpoints of the allowed $w_v$ interval because the score is affine. These independent minima give a lower bound even if unattainable simultaneously. The resulting total is nonnegative for every fiber.

Both summations count the same triples, so their total $S$ satisfies
\[
 0\le S\le d\,|V|\,|\mathcal F|\,(10000P-5034).
\]
This proves the asserted finite range. Running the checker with Python 3 verifies 5,950 occupied point cases and 56,130 fiber cases. The listed coefficients are fixed integer witnesses, so no numerical optimization assumptions enter the proof.

## 4. Remaining degrees

For $d=1$ the generators are disjoint and every point occurs in exactly half the unions. For $d\ge32$ use the counting argument from the cited Chapter V. Let $L_0$ count pairs of a row and an absent point whose addition fails, and $M_0$ pairs of a row and a present point whose removal fails. Pairing successful additions and removals gives
\[
 M_0-L_0=|V|\,|\mathcal F|\,(2P-1).
\]
In a fiber with $b>0$ the number of failed additions of points of $e$ is $b(z-\mathbf1_{b=1})$. Indeed every omitted nonleaf can be restored, and an omitted leaf can be restored only if it is the sole omission. Fibers with $b=0$ give no failures. Summing counts each failure $d$ times.

At $B$, every available nonleaf of an edge with $b>0$ is nonremovable, and it is counted by just this edge since $a_B(v)=1$. The leaves of an edge with $b\ge2$ are also nonremovable and counted just once. Thus the sum of $r+b\mathbf1_{b\ge2}$ over fibers with $b>0$ is at most $M_0$. For $1\le b\le9$ and $0\le r\le9-b$ one has
\[
 b(2^r-\mathbf1_{b=1})\le32(r+b\mathbf1_{b\ge2}),
\]
as checked in the final loop. Hence $dL_0\le32M_0$, which concludes the proof.
