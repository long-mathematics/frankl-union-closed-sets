# A density of 199/300 forces Frankl-completeness on a marked set

Research draft for independent review · 23 December 2026 · [Research log](../../research/ongoing.md) · [Exact checks](check.py) · [Output](checked.txt)

**Theorem.** Let $J$ be a nonempty finite set. Let $C_*$ be **any** collection of at least $(199/300)2^{|J|}$ distinct subsets of $J$. There exists a fixed nonempty $T\subseteq J$ such that every finite union-closed family $\mathcal F$ containing $C_*$ satisfies
$$
       \sum_{A\in\mathcal F}|A\cap T|\ \ge\ |T|\,|\mathcal F|/2.
$$
In fact the mean on $T$ is at least $|T|/2$ **in each nonempty fibre with all points outside $T$ fixed**. Thus some point of $J$ occurs at least half the time, with no restriction on the number of extra points or extra sets. One may choose $T$ to maximize
$$
                |C_*\cap 2^T|/2^{|T|}
$$
over nonempty subsets of $J$. No closure of $C_*$ is needed.

This improves the explicit constant in [Jaime Nistal, *Linear stability for union-closed size and dense Frankl-complete configurations*, 4 December 2026, Theorems 5–6](https://conjectures.nist.al/papers/all-m-uc-stability/paper.pdf#page=7). His uniform average on **all** marked points is sharp at $2/3$. His existential result gives $2/3-\varepsilon$ with a very small explicit $\varepsilon$. We take $\varepsilon=1/300$. The argument uses his relative rising idea. A Fourier estimate finds a direction of large influence. A coloring of the missing sets then forces two overlapping downward closed families that cannot fit in the available space. The proof below does not use the constants in the stability lemmas of that manuscript.

The [ambient density result](../README.md) concerns the entire ground. Here the ambient density can tend to zero.

## 1. A local statement

All masses below are counts divided by $N=2^n$ on an $n$-point cube, unless a different cube is specified. Set
$$
 c=199/300,\quad z=1/c-3/2=3/398,\quad
 \beta_0=\frac{c}{1+2z},\quad s_0=(1/2-z)\beta_0,\quad r=1-c-s_0.
$$

Suppose $G$ is union-closed and has mass $a\ge c$. Suppose also that the mass of its rows containing each individual point is at least $c/2$. We will prove that **every nonempty upper subset $H$ of $G$ has mean size at least $n/2$**. Upper means that supersets in $G$ of members of $H$ belong to $H$.

This suffices. Choose $T$ as in the theorem and put $C=C_*\cap 2^T$. If $|T|=1$, $C$ contains the singleton and adjoining it injects omissions into occurrences in each fibre. Otherwise the choice of $T$ applied to $T\setminus\{i\}$ shows that at least half of $C$ contains $i$, for every $i\in T$. Fix any occupied exterior and write $H$ for its traces on $T$. Take $G=H\cup(\mathcal F\cap 2^T)$. It is union-closed, $H$ is upper in it by adjoining pure members, and $C\subseteq G$ supplies both mass conditions.

## 2. The cube estimates

For an increasing set $V$ of density $\beta$ in the cube, let $I_i$ be the probability under a uniform input that flipping bit $i$ changes membership, and $I=\sum_i I_i$. Thus $I_i=y_i-x_i$, where $x_i,y_i$ are the densities in its zero and one sections. Counting edges gives
$$
 I=\frac4N\sum_{A\in V}(|A|-n/2).
$$
We need the following lower bounds, also valid for decreasing events after reflecting the bits.
$$
 \begin{array}{c|cccc}
 \text{density }t &t\le 2/3 &t\le 1/3 & t\le 1/6 & t\ge 1/3\\ \hline
 \text{total influence at least} &2t&4t&6t&2(1-t)
 \end{array}                                                       \tag{1}
$$

Here are details. Write $W(m)=\sum_{0\le j<m}\operatorname{popcount}(j)$. By the cube edge-isoperimetric inequality, $m$ vertices span at most $W(m)$ edges. See [Balla, Bollobás and Eccles, §2](https://www.igorballa.com/nov-30-UC.pdf#page=3) or the [downset argument](../../tensor/decision-trees/ranks/#3-a-comparison-for-downsets) for monotone events. Thus total influence is at least $2(nm-2W(m))/N$. For $m\le N/3$ we have $2W(m)\le(n-2)m$. For $m\le N/4$ use the bound on the $(n-2)$-cube, where the first $m$ binary integers form a downset with at most $(n-2)m/2$ edges. Otherwise write $m=N/4+v$, $v\le N/12$, and use $W(m)=W(N/4)+v+W(v)$ and induction in dimension $n-2$. Dimensions zero and one are immediate. Applying this estimate in one lower dimension gives the bound for $t\le1/6$. For $m\le N/2$ the $(n-1)$-cube bound gives $2W(m)\le(n-1)m$. For $N/2<m\le 2N/3$ split off $N/2$ and use the $1/6$ estimate on the remainder. Complementing the event gives the last column.

One further estimate uses the largest influence $M$. For $\beta>0$ and $I>0$,
$$
                       M\ge 8\beta(1-\beta)/I-1.                    \tag{2}
$$
Indeed expand $2{\bf1}_V-1$ in the orthonormal basis of products of independent uniform signs, with bit one represented by $+1$. The squared coefficients off the constant sum to $4\beta(1-\beta)$. Their sum weighted by degree is $I$ by taking the squared differences under each bit flip and dividing by four. The singleton coefficients are the $I_i$ by monotonicity. All other nonconstant terms have degree at least two. Hence $I\ge 8\beta(1-\beta)-\sum I_i^2\ge 8\beta(1-\beta)-MI$.

## 3. A low mean would force many shifts

Assume for contradiction that $H$ has mean below $n/2$ and write $\beta=|H|/N$. Then $\beta<2/3$. This follows from the average-size argument of Balla, Bollobás and Eccles. Explicitly, the [sharp size bound](../../tensor/decision-trees/ranks/) for a family of $N-b$ rows with $b\le N/3$ gives total size at least $nN/2-b-W(b)$. The binary estimate above gives $2W(b)\le(n-2)b$. This applies to $H$ because upperness and closure of $G$ give closure of $H$.

Use [Reimer's rising map](https://doi.org/10.1017/S0963548302005230) on $G$. For each $A\in G$ scan the coordinates in one common order, adding a point whenever the largest member of $G$ in the new set would still be $A$. Write $\phi(A)$ for the final set. The intervals $[A,\phi(A)]$ are disjoint, and $U=\phi(G)$ is increasing. For the latter fact, add one missing point to an image and start the scan at the largest row inside this enlarged set. Every desired addition is allowed. Every unwanted addition is blocked by the same row that blocked it in the original scan, since that row used the attempted point and the new scan contains the earlier state at this step. See the [full proof for blocks](../../research/full-conjecture/union-products/rising.md#1-a-block-rising-map).

Put $V=\phi(H)$. For $E$ the upward closure of $H$ in the full cube we have $V=U\cap E$, since a row in $H$ below an image lies below its original row. In particular $V$ is increasing. The uniform cube inequality for two increasing events gives $|E|/N\le\beta/a$. This correlation inequality also holds for two decreasing events, by conditioning on a bit and inducting.

Let $d$ be the sum of the lengths $l_A=|\phi(A)\setminus A|$ over $A\in H$, divided by $N$, and let $s$ be the mass of those starts with $l_A>0$. Their intervals lie inside $E$, including the singleton intervals for the other starts. Thus
$$
  2d+\beta-s\ \le\ N^{-1}\sum_{A\in H}2^{l_A}\le\beta/a,
  \qquad d+\beta\le\beta/a .
$$
The total influence $I$ of $V$ is strictly below $4d$ by the low mean assumption. With $\eta=I-2\beta$ we obtain
$$
    0\le\eta<4\beta z,\qquad s>\beta(1/2-z)+\eta/2.                 \tag{3}
$$

### The large-influence direction

We claim $\beta\ge\beta_0$. Suppose $\beta<\beta_0$. Choose $i$ of maximum influence in $V$, and write $x,y$ for its section densities. By (2) and (3),
$$
  y=\beta+M/2>\beta+\frac{2(1-\beta)}{1+2z}-\frac12>\frac56.
$$
The middle expression decreases with $\beta$, and at $\beta_0$ its excess over $5/6$ is $8851/3060300$. Total influence is $M=y-x$ plus the average of the section influences. If $x\ge1/3$, equation (1) gives
$$
 I\ge y-x+1-x+3(1-y)=4-4\beta.
$$
This is impossible because $I<(2+4z)\beta$ would imply $\beta>2/(3+2z)=c$. Thus $x<1/3$ and
$$
 I\ge y-x+2x+3(1-y)=2\beta+3(1-y).
$$

The mass of $G$ containing $i$ is at most
$$
                       \beta-s+1-y.                                 \tag{4}
$$
Indeed unshifted $H$ contributes at most $\beta-s$. Shifted starts of $H$ containing $i$ lie outside $V$ by disjointness of the intervals, so they contribute at most $(1-y)/2$. The remaining starts in $G\setminus H$ that contain $i$ have distinct images containing $i$ outside $V$, giving at most another $(1-y)/2$. Thus
$$
 c/2\le\beta-s+1-y
 <\beta(1/2+z)-\eta/2+\eta/3\le\beta(1/2+z),
$$
contradicting $\beta<\beta_0$. This proves the claim. In particular $s>s_0$.

## 4. Coloring the first shifts

For each $i$ let
$$
 D_i=\{Y:i\notin Y,\ \text{no member of }G\text{ containing }i
                               \text{ lies in }Y\cup\{i\}\}.
$$
These families are downward closed. Three facts make it possible to color directions without counting the same missing set twice.

* $D_i$ misses $U$. If $Y=\phi(A)$ omits $i$, the failed attempt to add $i$ was blocked by a row containing $i$ inside $Y\cup\{i\}$.
* Every shifted start in $H$ belongs to $G\cap D_i$ for its first added point $i$. Also $|D_i|/N\le(1-c)/2$ since at least $cN/2$ distinct rows containing $i$ forbid their deletions.
* For $Y\in G\cap D_i$, the set $Y\cup\{i\}$ is missing from $G$. These missing sets are distinct as $(Y,i)$ varies. Two different single deletions present in $G$ would have the missing set as their union.

Color each shifted start by its first added point. Divide the colors into two groups so that each receives mass at least $s/3$. Indeed each color has mass at most $(1-c)/2<2s_0/3$. Use a color with mass at least $s/3$ if there is one. Otherwise accumulate until first reaching $s/3$.

Write $L,R$ for the two unions of the $D_i$ in their respective groups. Divide $L\cap R$ into the mass $u$ outside $G$ and the mass $v$ inside $G$. Then
$$
                 0\le u,v\le1-c-s<r .
$$
For $u$, use that $U^c$ contains both all the shifted starts and $L\cap R$. For $v$, the sum of the masses of $G\cap D_i$ is at least $s+v$ and at most $1-a$, by the injection above.

Both $L,R$ have mass at least $s/3+u$ and the sum of their masses is at least $s+2u+v$. For fixed sum the product is smallest at an endpoint. Positive correlation of decreasing events now gives
$$
      u+v\ge (s_0/3+u)(2s_0/3+u+v).
$$
The left side minus the right side increases in each variable on $[0,r]^2$ since $s_0+3r<1$. Yet at $u=v=r$ it equals
$$
   2r-2(s_0/3+r)^2=-2\cdot\frac{517201}{8262810000}<0.
$$
This contradiction proves the local statement and the theorem.

## 5. Verification and scope

From this directory run

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The checker uses rational arithmetic for the constants. It checks the interval, influence and section counts on every nonempty upper subset of every nonempty union-closed family on four labelled points. It checks both color groups for every assignment of the four directions, using the shifted starts of the whole family for the count. A fixed scan order suffices for these checks up to simultaneous relabelling. The unrestricted proof is analytic. The tests do not certify the proof or resolve the unrestricted conjecture.

The result also applies to increasing probability weights within any extension. Condition on the exterior and write the weights as a positive mixture of indicators of upper subsets of that fibre. Each nonempty such subset remains upper in the same $G$, so the local result applies with the same $T$. The constant concerns the density of a collection of **pure rows**. It does not increase the universal frequency bound.
