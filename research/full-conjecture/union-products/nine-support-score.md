# The contribution of the distinct supports on nine blocks

Research draft for independent review · 11 December 2026 · [Nine-block theorem](nine-general.md) · [Checks](nine_general_checks.txt)

Let $G$ be a union-closed family on nine indices. Suppose it contains the full set and all nine sets of size eight, and has no sets of size one or two. We show
$$
 \boxed{\sum_{\varnothing\ne S\in G}(2|S|-9)\ge-31.} \tag{1}
$$
This counts each support just once. A negative sum is possible. For example take all sets of size at least three on seven fixed indices, all nine eight-sets, the full nine-set and the empty set. The sum is $-21$.

For a subset of $n$ indices restrict to members **contained in** it. Write $a_k$ for the number of members of size $k$ in the restriction, omitting zeros outside the displayed ranges. We use these three linear forms.

| $n$ | $a_3$ | $a_4$ | $a_5$ | $a_6$ | $a_7$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| 6 | $-1/2$ | $-1/3$ | $5/6$ | $10$ | |
| 7 | $-2$ | $-1$ | $5/3$ | $10$ | $50$ |
| 8 | $-10$ | $-4$ | $5$ | $20$ | $50$ |

The form at seven is the sum of the forms on its six-subsets plus $50a_7$. At eight the form is the sum of those on its seven-subsets. Indeed each $k$-set is counted $n-k$ times when omitting one index.

## 1. A restriction without any member of size $n-1$

If the full set is also absent then the union of all present sets has size at most $n-2$. When the full set is present, consider the incidence columns on the $n$ indices. Every inclusion-minimal column occurs at least twice. Otherwise, for an index with a unique minimal column, every other index occurs in some member missing it. Their union gives a forbidden $(n-1)$-set.

Group the indices by assigning each one to a minimal column contained in its column. All copies of that minimal column are assigned to its own group. A group of size $r$ has at least two such copies. If a member meets either of two fixed copies, it contains the entire group. The generating polynomial for choices of a trace on this group is therefore bounded coefficient by coefficient by
$$
 (1+x)^{r-2}+x^r .
$$
Multiplying over groups bounds the layer sizes. When there is only one group, all proper members lie on at most $n-2$ indices. For two or more groups the following are the coefficients at degrees three and four, by multiplication.

| Group sizes | $a_3$ bound | $a_4$ bound |
| --- | ---: | ---: |
| $2,2,3$ | 3 | 1 |
| $2,5$ | 4 | 3 |
| $3,4$ | 2 | 3 |
| $2,2,2,2$ | 0 | 6 |
| $2,2,4$ | 4 | 4 |
| $2,3,3$ | 4 | 3 |
| $2,6$ | 8 | 7 |
| $3,5$ | 5 | 4 |
| $4,4$ | 4 | 3 |

## 2. Lower bounds on the forms

**Six.** If the full six-set is present, each missing five-set contains at most four triples, since their union must be proper within it. Counting triple incidences with five-sets gives $3a_3\le 4(6-a_5)+10a_5$. Thus $a_3\le8+2a_5$. With $a_4\le15$ the form is at least $1-a_5/6\ge0$.

Without the six-set, the union has size at most five. At size five the form is at least $-10/2-5/3+5/6=-35/6$. At size at most four the bound is immediate.

**Seven.** Excluding the term $50a_7$, the form is at least $-35$. If at least one six-set occurs this follows by summing the six-index bounds, with at most six negative contributions. If none occurs, Section 1 gives either $a_3\le10,\ a_4\le5$ from a common five-index ground for the proper members, or the stronger table bounds.

**Eight.** The form is at least $-230$. If a seven-set occurs, the seven-index bounds give $-8\cdot35+50=-230$. If there is no seven-set, the table suffices unless the proper members all lie on at most six indices. Then $a_3\le20,\ a_4\le15$. For $a_3\le17$ this is enough. For $a_3\ge18$ all six five-subsets of this six-index ground occur, since a missing one would exclude at least six of the twenty triples. Their contribution gives $-200-60+30=-230$.

## 3. Summation

Sum the eight-index forms over all nine deletions. The result is twenty times the score of the members of sizes three through seven. The nine eight-sets and the full set contribute $72$ to the original score. Thus the score is at least
$$
 72-9\cdot230/20=-31.5.
$$
It is integral, proving (1). The [replay](check_nine_general.py) verifies the group table, incidence coefficients and numerical inequalities. The argument is independent of the computation.
