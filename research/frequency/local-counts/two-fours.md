# Sharp frequencies forced by two intersecting four-sets

[Local counts](README.md) · [Exact search](two_fours.py) · [Results](two_fours.txt) · [Related triple systems](../../../entropy/finite/fifteen/triples/) · [Research log](../../ongoing.md)

**Research draft, 12 December 2026.** Suppose a finite union-closed family $F$ contains two distinct four-element members $E,G$ with nonempty intersection. Put $C=E\cap G$, $P=E\triangle G$, $U=E\cup G$, $c=|C|$, $m=|F|$, and write $d_i$ for the degree of point $i$ in $F$.

**Theorem.** In each row of the table,
$$
 \max_{i\in U} d_i/m > p_c,\qquad
 a\sum_{i\in C}d_i+b\sum_{i\in P}d_i\ \ge\ hm .                 \tag{1}
$$
The frequency infimum $p_c$ is sharp even allowing any number of exterior points. Equality in the weighted inequality forces some point of $U$ to have frequency at least $\gamma_c$.

| $c$ | $a$ | $b$ | $h$ | $p_c=h/(ac+b(8-2c))$ | $\gamma_c$ | Zero-score families |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 35 | 18 | 63 | $63/143$ | $3/5$ | 36 |
| 2 | 99 | 68 | 214 | $107/235$ | $13/23$ | 9 |
| 3 | 11 | 11 | 25 | $5/11$ | $7/11$ | 10 |

Thus the right side of the weighted inequality can be increased to $hm+1$ in a counterexample. The version with $hm$ can be used separately at each fixed trace outside $U$, with counts taken only on that trace.

In particular, if $2/5<p\le 63/143$, the maximum number of four-sets on $n$ designated points of frequency at most $p$ is **exactly $\lfloor n/4\rfloor$**. Two of them cannot intersect. Take a Cartesian product of the [four-point constructions](README.md#5-a-matching-construction) and pad with unused points if needed. Only the designated points must have the stated frequency bound. At $0.425$, twelve tags per block suffice.

## 1. The finite test

Identify $U$ with $8-c$ bit positions. In integer masks $E=15$, $C=2^c-1$, and $G$ consists of $C$ and every position outside $E$. For a row $x\subseteq U$ write
$$
 v(x)=a|x\cap C|+b|x\cap P|-h,\qquad v(D)=\sum_{x\in D}v(x).
$$
Every nonempty fibre $D$ of $F$ at an exterior trace, with that trace removed, is union-closed and stable under adding $E$ and $G$. In particular $U\in D$. The checker proves the following statements about **all** such nonempty stable families.

1. $v(D)\ge0$. There are exactly the numbers in the last column of the table with equality. Write $\mathcal Z$ for their list.
2. Every $D\in\mathcal Z$ contains the empty set, and
$$
 \min_{D\in\mathcal Z}\max_{i\in U}
       \min_{\substack{B\in\mathcal Z\\B\subseteq D}}
          \frac{|\{x\in B:i\in x\}|}{|B|}
   =\gamma_c .                                                    \tag{2}
$$

Summing the first statement gives the weighted inequality. If equality holds, let $D$ be the fibre over the union of all exterior traces, which is occupied by union closure. Since $\varnothing\in D$, union with this particular row takes every other fibre into $D$ without changing any point of $U$. Therefore every fibre is one of the $B$ tested for this $D$ in (2). One and the same point has frequency at least $\gamma_c$ in all fibres. Since $\gamma_c>1/2>p_c$, this proves strictness in (1) even when the weighted sum is tight.

## 2. Why the integer search is exhaustive

There is no row of zero individual cost in any of the three cases. We branch on rows of negative cost. At a node let $I$ be the required rows and $O$ the excluded rows. Start with $I=\{U\}$ and $O=\varnothing$. The following steps maintain union closure and stability of $I$.

* Choosing an optional negative row $x$ forces every row in
  $$
    J(x)=\{x\cup y:y\in I\cup\{\varnothing,E,G,U\}\}.
  $$
  Indeed the family on the right inside the braces for $y$ is union-closed and contains $\varnothing$. Thus $I\cup J(x)$ is already closed and stable. If $J(x)$ meets $O$, discard this choice of $x$.
* Let $N$ be the remaining optional negative rows. Start the lower bound at $v(I)+\sum_{x\in N}v(x)$. Give each $x$ a supply of $-v(x)$ integer units and each optional positive row $y$ capacity $v(y)$. A unit of supply may be sent to $y$ only if $y\in J(x)$. Add the number of sent units to the bound. This is valid for any feasible flow. When $x$ is omitted, the removal of its negative cost pays for its sent units. When $x$ is taken, the forced positive rows pay for them, without exceeding any capacity.
* A strictly positive bound excludes all solutions of score at most zero. Otherwise branch on including or excluding a member of $N$, updating $I$ or $O$. If $N$ is empty, $I$ is a minimum choice at this node, and any additional row allowed has strictly positive cost. The checker verifies $v(I)\ge0$ there and records $I$ precisely when it has zero score.

This gives both the bound and the complete lists needed for the strict inequality. The [checker](two_fours.py) finds flows by augmenting paths. Flow optimality and the order chosen for branching affect only the amount of work.

## 3. Sharpness of the infima

For each equality family, record the mean frequency on $C$ and the mean on $P$. The [recorded profiles](two_fours.txt) include the following pairs.

| $c$ | Lower mean on $C$ | Higher mean on $C$ |
| ---: | ---: | ---: |
| 1 | $(9/25,7/15)$ | $(3/5,7/18)$ |
| 2 | $(7/23,13/23)$ | $(3/5,7/20)$ |
| 3 | $(13/33,6/11)$ | $(7/11,2/11)$ |

Both profiles in a row lie on the line $acx+b|P|y=h$ and have first coordinates on opposite sides of $p_c$. A rational mixture gives $(p_c,p_c)$. Average also under all permutations preserving the unordered pair of four-sets. These act transitively within $C$ and within $P$, so every point of $U$ now has frequency $p_c$ in the mixture.

Choose integer multiplicities for the families proportional to their mixture masses divided by their sizes. With one tag per occurrence, place each occurrence on the trace containing all tags except its own. Add $\{\varnothing,E,G,U\}$ on the empty trace and all subsets of $U$ on the full trace. Use at least two tags. This is union-closed by stability and because two distinct traces missing one tag have full union. It contains $E,G$ without tags. Multiplying all multiplicities by a common integer tending to infinity leaves the two extra layers of bounded size. Every frequency in $U$ tends to $p_c$, proving sharpness. The tags themselves become abundant.

## Verification

Run with Python 3.10 or newer.

~~~sh
python3 -IB two_fours.py | diff -u two_fours.txt -
~~~

The three searches together visit 2,269 nodes. We used numerical optimization to identify the weights, then checked them by integer search. A separate local C++ search using cuts on the full implication graph produced the same 55 labelled equality families. The supplied Python replay is self-contained. These are computational checks within the project. Independent review is pending.
