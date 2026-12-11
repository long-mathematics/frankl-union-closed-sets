# Compression cubes outside a member

A four-set in a compressed minimum counterexample on 16 points with 147 members can have **at most five missing leaves below its centers**. The same cutoff holds on 17 points with 141 members. Applied after the three-component and mark-size restrictions, this removes 956 of 2,331 four-set placement types in the first case and 1,579 of 3,495 in the second. The rank inequalities below retain the same information before a column order is fixed. [Implementation and comparison driver](leaf_cubes.py)

The [subsequent triple-support argument](../../../../../research/feedback/triple-support.md) removes the size restriction in the triple-isolation consequence below.

## A member and its disjoint rows

Let a separating, union-closed family with $m$ members contain the empty set and be stable under column compression. Its components are stars. If a selected row contains a center and omits one of its leaves, adjoining that leaf gives another selected row. Fix any nonempty member $A$ of size $a$. Let $L_A$ be the leaves outside $A$ whose centers are in $A$, put $k=|L_A|$, and write $O=U\setminus(A\cup L_A)$. Let $H$ be the family of rows disjoint from $A$, including the empty row, $d=|H|$, and let $z$ count supersets of $A$. [Compression, marked sets and residual degrees](../../../rank-entropy/rank.tex)

Every $D\in H$ is a subset of $O$ since the presence of a leaf requires its center. Union closure followed by any sequence of leaf promotions gives all rows
$$
A\cup D\cup S,\qquad D\in H,\quad S\subseteq L_A.
$$
Intersecting the output with $O$ and with $L_A$ recovers $D$ and $S$ respectively. Thus $z\ge 2^k d$. If every point frequency is at most $t$, counting incidences on $A$ gives $at\ge m-d+(a-1)z$. In particular $((a-1)2^k-1)d\le at-m$. This argument applies also when $A$ is the union of any specified members.

For every exterior point $x\in O$, its frequency is at least $(1+2^k)\deg_H(x)$, from the original disjoint rows and their promoted copies. More generally, for a specified $P\subseteq O$, restrict both counts to rows containing $P$. For a point $y\in L_A$, the copies alone contribute $2^{k-1}d$ occurrences. If several pairwise disjoint nonempty members $T_1,\ldots,T_r$ avoid $A$, then $H$ includes their $2^r$ distinct unions. Subsets of any prescribed sizes can be counted by the coefficients of $\prod_i(1+x^{|T_i|})$. This gives lower bounds at each output rank, even if the $T_i$ have different sizes.

## Strengthening the incidence count with the marks

Now assume the family is a normalized minimum counterexample with $m=2t+1$ members. Every nonempty row meets at least three components and every leaf has frequency at most $t-5$. For the leaf bound, all lower endpoints of edges in its direction contain its center, and minimality gives at least five such edges. Let $h$ count the leaves inside $A$. Then
$$
(a-1)\bigl(2^kd+\max(0,n-a-k+1-d)\bigr)-d
\ \le\ at-m-a(a-2)-4h ,
\qquad n=|U|.
$$
[Three-component argument](../../size139/README.md) · [Minimum-counterexample edge bound](../../../rank-entropy/rank.tex)

Indeed, there is an omission mark $M_i$ for each point $i$, missing that point and its predecessors. Exactly $a$ of these marks miss a point of $A$, one for each $i\in A$. They all meet $A$ in at least two points because $A$ meets at least three components. Across these $a$ marks, each center of $A$ is missed once and each leaf of $A$ twice. Consequently their intersections with $A$ contribute $a(a-2)-h$ incidences in excess of one apiece. Also $\sum_{i\in A} f_i\le at-5h$. Keeping this excess in the incidence count gives the stated right-hand side.

For the bound on $z$, the top mark and the omission marks indexed by $i\in O$ contain $A$. Their intersections with $O$ are pairwise distinct. An omission mark there misses its own nonempty predecessor set wholly within $O$, and distinct points have distinct predecessor sets. This yields $n-a-k+1$ different exterior sets. At most $d$ of these can be the exterior of a promoted copy from $H$. Every remaining exterior gives at least one further superset of $A$. This proves the displayed inequality. At $a=4$, the empty row already implies $d\ge1$. For the two sizes in the opening paragraph this rules out $k\ge6$.

Two size thresholds follow. For a four-set with $k\ge1$, the left side is increasing in $d$, so substituting $d=1$ gives
$$
m\ge3\cdot2^k+3n-3k-3+4h.
$$
In particular a four-set with at least six missing leaves requires at least 219 members on 16 points and at least 223 on 17 points, taking oddness into account. For a triple, $h=0$. If $k\ge1$, the displayed incidence inequality gives $m\ge6d+9$. The avoidance bound gives $d\ge31$ on every normalized ground of at least 15 points and $d\ge33$ on 17 points. Hence all points of **every** triple are isolated star components through 193 members in the former range and through 205 on 17 points. This statement requires no uniqueness assumption on the triple. When disjointness is known separately, $J$ triples then require at least $3J$ singleton components. For example, four disjoint triples leave at most five possible star orders on 16 points and seven on 17 points, the partition numbers of four and five. [Disjoint-family lower bounds, with the empty row omitted from their count](../../../fifteen/avoidance/README.md) · [Triple disjointness in the size range tested](../../../rank-extension/README.md)

## Rank inequalities before a column order is chosen

Let $P_{a,k}$ count residual $a$-members with exactly $k$ such leaves outside, and let $H_{a,k,b}$ count ordered pairs consisting of such an anchor and a disjoint $b$-member, with $H_{a,k,0}=P_{a,k}$. For every $e\ge0$,
$$
\sum_{k,b:\,0\le e-b\le k}\binom{k}{e-b}H_{a,k,b}
\ \le\ \#\{(A,B):A\text{ residual},\ |A|=a,\ A\subseteq B,\ |B|=a+e\}.
$$
On the right, both residual and marked partners count. This is the injection above, restricted to outputs of rank $a+e$. The four-set contributions $H_{a,k,4}$ enter with their own binomial coefficients. Dropping the restriction on output rank would lose those individual bounds.

The marked-pair variables determine the first moment of the unknown $k$ distribution:
$$
\sum_k k P_{a,k}=\sum_{b<n,\ u>b}(n-u)W_{a,b,u}.
$$
For each omission mark missing part of the anchor, $n-u$ counts the omitted predecessors outside $A$. Each outside leaf below a center of $A$ is counted exactly once. The exporter combines this identity with the usual rank count $\sum_k P_{a,k}=F_a$, the rank counts of disjoint partners, the upper bound on $d$ proved above with $h=0$, the available exterior support, and the exterior-point frequency inequality summed over $O$. All are valid with continuous variables representing the integer counts in a hypothetical family.

## Size of the pruning

For the placement counts, the checker first removes star orders with a mark of size at most seven. In the triple-free case at most $1+\sum_{b=4}^7\binom7b=65$ members fit inside such a mark, while an omission mark contains at least $m-t$ members. The checker then counts orbits of four-sets meeting at least three components, giving one count per order and eligible four-set orbit. It tests the integer bound on $d$ with the actual values of $k,h$. These local exclusions can overlap eliminations found by a solver elsewhere.

The table compares integer four-set counts left by minimizing and maximizing $F_4$ in the order-free rank LP, with the archived entropy and Gram directions in both runs. The strengthened LP uses the new rows for anchor ranks three through seven. Each mark has size at least eight here, since even allowing five triples puts at most 70 members in a seven-point mark. Thus $F_4$ counts every four-set. Gurobi 14.0.0 solved the LPs on one thread. These numerical bounds describe early pruning, before subsequent order or fixed-count tests.

| Points | Members | Triples | Baseline range | With leaf cubes |
| ---: | ---: | ---: | ---: | ---: |
| 17 | 141 | 0 | 13–31 | 13–30 |
| 17 | 141 | 1 | 11–30 | 12–30 |
| 17 | 141 | 2 | 11–28 | 11–27 |
| 17 | 141 | 3 | 11–24 | 12–23 |
| 17 | 141 | 4 | 13–20 | 14–18 |
| 16 | 147 | 0 | 12–34 | 12–33 |
| 16 | 147 | 4 | 11–25 | 12–25 |

At 16 points and 147 members the integer endpoints for one, two and three triples were unchanged. To reproduce the placement count with standard Python, or the bounds for a particular triple count with Gurobi, run

```sh
python3 -B leaf_cubes.py 16 147
python -B leaf_cubes.py 17 141 --screen 4
```
