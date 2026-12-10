# Whole stars in the maximal member disjoint from a triple

Let $T$ be the unique triple of a normalized smallest counterexample on $n\ge15$ points. Let $H$ contain all rows disjoint from $T$, including the empty set, and let $B=\bigcup H$, of rank $r$. Then **every star inside $B$ has size at most $r-7$**. If $m\le184$, **$B$ contains at least five whole star components**. In particular, a rank-eight $B$ consists of eight isolated points. These restrictions rule out entire column orders before solving a rank model. [Compression and triple isolation](../../../sixteen149/one-triple/README.md) · [Full-fiber and avoidance lemmas](../../../../fourteen/context/frankl_restrictions.md)

## Proof

A member containing a leaf contains its center. Stability lets us adjoin any missing leaf whose center is already in a member. Every nonempty member meets at least three star components, so $T$ consists of three centers. Each star met by $B$ lies outside these three components. If $B$ missed a leaf of a center it contains, adjoining that leaf would produce a strictly larger member still disjoint from $T$. Consequently $B$ is a union of whole exterior stars.

For each $x\in B$, at least 14 nonempty members avoid $T\cup\{x\}$. Choose the center $x$ of an internal star of size $b$. Every such avoiding row is contained in the remaining $r-b$ points. These rows have rank at least four because $T$ is the only triple. On at most six points there can be at most six four-sets by the Frankl-complete cap, at most six five-sets and at most one six-set, for a total of 13. Hence $r-b\ge7$. [Rank caps](../../../../rank-extension/check.py)

At least four components meet $B$, since every nonempty member meets three and some nonempty pure row omits each given center. Suppose there are exactly four. Fix one center $x$. For each of the other three centers $y$, the 14 nonempty pure rows avoiding $y$ contain $x$. The three classes are disjoint because a nonempty pure row cannot avoid two centers. The row $B$ adds one more, so $x$ occurs in at least 43 rows of $H$. Adjoining $T$ to each gives 43 distinct additional occurrences of $x$. The full cube above $B$ gives six more, one for each nonempty proper trace on $T$. Thus $x$ has frequency at least 92. Strict failure requires $m\ge185$.

When $T$ consists of isolated centers, write $C=[n]\setminus(B\cup T)$. Each other star either lies in $B$, where its size is at most $r-7$, or in $C$, where its size is at most $n-3-r$. Thus for $n\ge15$ **every omission mark has rank at least**
$$
n-\max(1,r-7,n-3-r)\;\ge\;10.
$$
Indeed $8\le r\le n-3$. Singleton leaf omissions and those of the three isolated centers are coatoms. This improves the rank-eight bound from the elementary 71-row omission capacity. It applies at all the tested sizes 143–149.

There is a further incidence bound when the triple centers are isolated. Let $d_H(x)$ count the pure rows containing $x\in B$. If $C$ is nonempty, the only ordinary marked row that could lie in $B\cup T$ is the omission row deleting all of $C$. This happens precisely when $C$ is one exterior star. Indeed every omission deletes either one entire star or a single leaf, and $C$ is a union of whole stars. Write $\delta=1$ in the one-star case and zero otherwise. An internal center lies in $n$ marked rows, and a leaf in $n-1$. Counting the pure rows, their $T$-joins, the six further rows over $B$ and these marked rows therefore gives
$$
2d_H(x)+6+n-\mathbf 1_{\{x\text{ is a leaf}\}}-\delta
\;\le\; \lfloor(m-1)/2\rfloor .
$$
If $C$ is empty, the pure rows, their $T$-joins and the six further rows still give $2d_H(x)+6\le\lfloor(m-1)/2\rfloor$.

## What the two elementary tests remove at 143 members

At this size the unique triple must be isolated, every omission mark has rank at least eight, and $8\le r\le n-3$. For each surviving normalized order, a whole-star placement chooses how many exterior stars of each size lie in $B$. Permuting stars of the same size gives equivalent placements. The final column applies the five-component and $r-7$ tests to **orders that already passed the earlier packing screen**. [Packing screen](../packing.md) · [Placement enumerator](screen.py)

| Points | Eligible orders / placements | After earlier packing | After both screens |
| ---: | ---: | ---: | ---: |
| 17 | 123 / 1,182 | 99 / 1,083 | 81 / 380 |
| 18 | 164 / 1,940 | 136 / 1,816 | 115 / 678 |
| 19 | 219 / 3,115 | 165 / 2,823 | 160 / 1,165 |
| 20 | 285 / 4,857 | 223 / 4,494 | 218 / 1,940 |

For example, on 20 points one star of size 12 and eight singleton stars passes the earlier packing screen. After the triple is selected, only five exterior singleton stars remain. Taking the large star would leave fewer than seven points of $B$ outside it. Omitting the large star would leave $r\le5$.

A separate calculation excludes **every** normalized 143-member, one-triple case on 17–20 points. It uses the order-independent disjoint-cube model and covers the seven, eight, nine and ten possible ranks $r$, respectively. It does not depend on the new placement counts. Gurobi 14.0.0 reused directions from the 141-member certificates, selected additional directions as needed, and found the 34 integer certificates in 102.97 seconds on one CPU thread. Standard Python verifies the inequalities and multipliers. [Order-independent cube proof](../../one-triple/disjoint-cube/README.md) · [Saved certificates](certificates.json.gz)

```sh
python3 -B check.py
```


## Marked rows from the whole-star partitions

For each $r$, the strengthened LP selects a partition of $r$ into at least five stars of size at most $r-7$ and a partition of $n-3-r$ into the remaining exterior stars. Each of the two groups of nonnegative selectors sums to one. A genuine family chooses its two partitions with one selector in each group equal to one. For an internal star of size $s$, its omission mark has $(|A\cap B|,|A\cap C|,|A\cap T|)=(r-s,|C|,3)$, and its $s-1$ leaf omissions have type $(r-1,|C|,3)$. The exterior stars give the corresponding counts with the second coordinate reduced. Three marked coatoms omit triple points, and the top belongs to both the family and the marked set. This determines all the marked type populations exactly, including the multiplicity of coatoms. The upper bound on $d_H(x)$ is summed over the points of $B$. [Star-partition inequalities](constraints.py)

When $B$ is the full exterior, a single selector gives the whole exterior partition. The cube and all ordinary marks can be placed simultaneously on the same labeled ground. For each harmonic degree, form the layer vectors of three groups of rows. They represent residual members, the eight known cube rows, and ordinary marks. A cube row can belong to the residual or ordinary marked group. Its occurrence in more than one vector is valid because each vector is a sum over the indicated rows. Residual pair coordinates give the first diagonal block, and their two kinds of partner counts give the cross blocks. The remaining entries are computed from actual pairs of the eight cube rows and ordinary marks for each candidate partition and multiplied by its selector. A real family realizes the corresponding Gram matrix. Every integer linear combination of its layer vectors therefore has nonnegative squared norm. [Joint Gram entries](joint.py) · [Independent check using explicit sets](higher.py)

At 149 members, the original cube-rank LP did not close the full-exterior branch on 17 or 18 points with 20 rounds of Gram and entropy cuts. Adding the star restrictions but retaining separate cube projections still left both after 35 rounds. Joining all three groups of vectors produced exact certificates after 11 and 16 rounds, in 4.50 and 9.98 seconds. On 19 and 20 points the analogous full-exterior cases closed in 10.67 and 8.59 seconds. Each result uses integer multiplier verification.

## Coverage above 143 members

| Members | Points | Maximal-base ranks covered | Certificates |
| ---: | --- | ---: | --- |
| 145 | 17–20 | 34 of 34 | [Integer multipliers](certificates145.json.gz) |
| 147 | 17–20 | 34 of 34 | [Integer multipliers](certificates147.json.gz) |
| 149 | 17–21 | 45 of 45 | [Integer multipliers](certificates149.json.gz) |

Each row excludes exactly one triple for a normalized smallest counterexample. In each of the 68 cases at 145 or 147, recomputing the multipliers in the first LP with previously discovered directions sufficed. Direct substitution of the earlier multipliers from 141 and 143 did not give a contradiction. The successful discovery runs for 145 and 147 took 107.95 and 119.07 seconds, respectively, on one core. The following command checks all 113 integer certificates and compares the marked-type and Gram calculations to explicit unions of labeled sets. It finished in 8.05 seconds on the workstation.

```sh
python3 -B higher.py --audit-joint
```
