# Frequencies in subfamilies omitting two points

A union-closed family of **at least 31** distinct members on at most 13 physical points, containing the empty set and having every nonempty member of size at least four, has **maximum point frequency at least 18**. For a family of **33 members** meeting those conditions, maximum frequency exactly 18 requires **exactly eight distinct nonzero incidence columns**. Physical set sizes in both statements are measured before identifying points that occur in the same members.

For the fifteen-point minimum-four branch, suppose a normalized 151-member counterexample has a point $t$ of frequency 75. The subfamily omitting $t$ has 76 members. If $x$ has largest frequency $b$ in that subfamily, let $H$ consist of the $76-b$ members omitting both points. For $b=42,43,44,45$, the maximum frequency in $H$ must be at least 18, improving the half-frequency bounds $17,17,16,16$ respectively. At $b=43$, attaining 18 forces eight distinct nonzero columns in $H$. Equivalently, the marked-point search can select a third point $y$ distinct from $t,x$ satisfying
$$
d(y)-d(t,y)-d(x,y)+d(t,x,y)\ge18,
$$
where $d(I)$ counts full-family rows containing every point of $I$. These conditions alone leave the 151-member case open.

## A short transfer covering 32 or more rows

Delete inclusion-minimal nonempty members until 32 remain. Such a member cannot be the union of two retained proper subsets. Closure, the empty set, and the minimum-size condition are preserved. Point frequencies can only decrease.

Suppose the resulting maximum frequency is at most 17. Peng’s Proposition 6.2(a) gives at most seven distinct nonzero columns. If all thirteen physical points are present, two have the same column. Deleting one of that pair preserves the 32 distinct rows and closure and decreases each set size by at most one. We now have 32 rows on at most twelve points, every nonempty member of size at least three, with maximum frequency at most 17. The published reduction and the repository’s 25 verified SAT cases exclude precisely this configuration. No ambient triple or additional avoidance constraint is used by that particular 32-row exclusion. [Peng, Proposition 6.2(a)](https://doi.org/10.5281/zenodo.24386036) · [The 32-row exclusion](../avoidance/README.md#excluding-29-universally-and-3031-on-support-of-size-at-most-twelve)

For families of at least 32 members, the same conclusion holds if nonempty members have size at least $s\ge3$ and the physical support has size at most $s+9$. With at most seven column classes, every point removed until twelve remain can be chosen from a block of equal columns of size at least two. At most $s-3$ points are removed, so the new minimum is still at least three.

## The sharp 31-member threshold

Consider 31 distinct rows under the same physical conditions, and suppose their maximum frequency is at most 17. Peng’s Proposition 6.2(a) bounds the reduced rank by seven, and Theorem 1.3 forces rank five if the maximum is at most 16. Rank five is impossible even at maximum 17. With only one of the 32 cube masks absent, four or more singleton masks are present. Each would require four physical points, and a fifth nonzero block needs at least one. This leaves reduced rank six or seven and maximum 17. [Peng, Theorem 1.3 and Proposition 6.2(a)](https://doi.org/10.5281/zenodo.24386036)

Mark a point of degree 17. The fourteen rows omitting it have a point of degree $b\ge7$ by the half-frequency theorem at this rank. Choose such a section maximum and promote it to a maximal full-family column; a strict dominator would have the same section frequency. As in the two-mark argument below, their codegree $j$ satisfies $k-1\le j\le17-b$. The four layer counts are $14-b,b,17-j,j$. There are 21 cases for six columns and 15 for seven columns. Each has a checked DRAT refutation, with the block-size budget set to thirteen and the physical minimum set to four.

Deleting minimal nonempty rows transfers the result from 31 to every larger family. The 30-row example below shows that 31 is the smallest threshold with this conclusion. The twin-deletion argument also extends the 31-member conclusion to physical minimum $s\ge4$ on at most $s+9$ points. Under a cap of 17 Peng bounds the reduced rank by seven; discard duplicate physical points until at most thirteen remain, losing at most $s-4$ from the size of any row.

## A direct check at 33 members

Thirty-three rows require at least six distinct nonzero columns. At maximum frequency at most 17, Peng gives at most seven, and the half-frequency theorem on at most seven points forces the maximum to equal 17. Correia’s Lemma 2 supplies two distinct degree-17 columns with codegree $j\le9$. Both columns are maximal under inclusion. In a separating family, the top and the largest members omitting each of the other $k-2$ columns all contain these two points and are distinct. Thus $j\ge k-1$. The four counts for neither mark, the first mark only, the second mark only, and both are $j-1,17-j,17-j,j$. There are nine cases across $k=6,7$. All nine CNFs were refuted with checked DRAT proofs. [Correia, Lemma 2](https://doi.org/10.5281/zenodo.24870551) · [Peng’s staircase lemma](https://doi.org/10.5281/zenodo.24386036)

## If the maximum equals 18

Normalize to one point per nonzero column class. Peng’s top-fibre lemma gives a 31-member subfamily of the same reduced rank and maximum 18. Proposition 6.2(b) then bounds the reduced rank by eight. Choose a point $z$ of frequency 18 in the 33 rows. In the 15 rows omitting $z$, choose a point $y$ attaining maximum frequency $b'$, breaking ties to make its column maximal in the full 33 rows. Any strict dominator of $y$ differs from $z$ and has at least as large a frequency in that section, which justifies the choice. Let $j$ be the codegree of $y,z$. We have $b'\ge8$ by the half-frequency theorem and $k-1\le j\le18-b'$ by the same marked-row count. The four layer sizes are $15-b',b',18-j,j$. The 21 cases at $k=6$ and 15 at $k=7$ were all refuted with checked DRAT proofs. This leaves $k=8$ as a necessary condition for attaining 18. Peng’s rank-preserving reduction to 33 also extends this exact-rank condition to larger families satisfying the same physical-size hypotheses and still having maximum 18. [Peng, Lemma 6.1 and Proposition 6.2](https://doi.org/10.5281/zenodo.24386036)

In fact, the 15-row section of such a degree-18 point has maximum at least **nine**. It retains minimum size four and lies on at most twelve physical points. Suppose a family with these parameters had maximum at most eight. The twelve-point theorem forces the maximum to be eight. Choose a maximum point. The seven rows omitting it have largest frequency at least four, so the two-mark argument just given bounds the reduced rank by $8-4+1=5$. Rank four would select fifteen of the sixteen cube masks. At least three singletons would be present, each requiring four physical points, and the fourth block requires another point. Rank five forces section degree four and codegree four. The checker refutes this one case. Thus at rank eight for the 33-row family one must have $9\le b'\le11$ and $7\le j\le18-b'$.

Nine is attained for the 15-row bound. Use five blocks of physical sizes $(4,3,3,1,1)$ in the order of increasing bit position. Select the masks
`0,1,12,13,14,15,17,18,19,22,23,27,29,30,31`.
Taking the union of the indicated blocks gives fifteen distinct union-closed rows with minimum nonempty size four and maximum point frequency nine. The checker verifies the witness directly.

## The adjacent 30-member size

The smallest possible maximum frequency at 30 rows with minimum nonempty size four and at most thirteen physical points is **17**. By Peng’s Theorem 1.3, maximum frequency at most 16 would force five distinct nonzero columns. Only two masks could be missing from that five-cube. At least three singleton masks remain, requiring at least $3\cdot4+2=14$ physical points. [Peng, Theorem 1.3](https://doi.org/10.5281/zenodo.24386036)

For attainment, use six blocks of physical sizes $(2,3,2,1,1,4)$, again in increasing bit order. The selected masks are
`0,3,5,6,7,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,55,56,57,58,59,60,61,62,63`.
Their block frequencies are $(17,17,17,15,17,17)$. The verifier checks the size, closure, minimum physical row size and maximum frequency of this second witness as well.

## Replay

Each CNF has one selector per mask on the reduced columns. It enforces the four layer sizes, closure, distinguishable columns and the degree caps. The ordinary columns can be ordered by nondecreasing full-family frequency. The largest row omitting an ordinary point then contains every later ordinary point and both maximal marks. To encode physical size, equip every column with three ordered bits denoting block size at least two, three and four. The total number of true bits is at most the physical budget minus the reduced rank. For each selected mask of fewer than four labels, the bits must raise its physical size to at least four. Truncating any larger block at four preserves these inequalities.

Run `python check.py` with Python 3.10 or later, `python-sat==1.9.dev27`, Kissat and DRAT-trim on PATH. The program runs all 82 cases sequentially, checks each regenerated CNF against its SHA-256 digest, asks Kissat for a proof and independently checks that proof. [CNF generator and verifier](check.py) · [CNF checksums](cnf.sha256)
