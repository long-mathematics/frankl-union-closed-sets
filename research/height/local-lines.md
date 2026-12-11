# A local version of the five-point line condition

Research draft for review · 11 December 2026 · [Five-point proof and notation](five-lines.md)

The [five-point theorem](five-lines.md) allows a stronger form. Retain height at most seven and the assumption that every pair with a closure generates a rank-two line after identifying equal columns and taking complements of the nonempty members. The following conditions suffice in place of the global size cap on lines. They use $K(X)$, the intersection of the maximal proper closed subsets of $X$, and $d(X)$, the minimum number of points generating $X$.

| Closed member | Required property |
| --- | --- |
| Rank five $H$, $d(H)=3$, with core a line | The core has at most five points. When it has five, for each strict closed extension $X$ with $|X\setminus H|\ge9$, every line in $X$ meeting $H$ in exactly one point has at most five points. |
| Rank six $X$, $d(X)=3$, with core a line | The core has at most eight points. |
| Rank six $X$, $d(X)=3$, with rank-three core of at least nine points | Every line contained in the core has at most five points. |
| Rank six $X$, $d(X)=4$, with core a line | The core has at most $\max(5,|U\setminus X|)$ points. |

Thus even with all pair closures of rank two the only possible obstructions have to involve large lines in specific positions. For example, a six-point line by itself has no effect on the proof unless it occurs in one of the configurations described by the table.

## Proof

Follow the five-point argument with these changes.

* In Section 1 the basic inequality $3b/(2(2b-1))\le1$ holds at every $b\ge2$. A larger rate requires a rank-five $H$ with five-point core and at least nine active points in $X\setminus H$. Its receiving line contains $c\in H$ and $y\notin H$, so the first condition gives the bound $b\le5$ exactly when needed.
* In Sections 2 and 3 the net surplus calculation at rank five uses only the bound on the core itself. For a rank-six $X$ with $d(X)=3$ and core line of size $t\le8$, use the $\binom{|U\setminus X|}2\ge3$ undefined joins at maximal $X$ as well. We have $3(t+1)+3\ge\binom t2$. These undefined joins have not been charged elsewhere.
* In Section 4 a rank-three core of size $t\le8$ has the same direct count. For $t\ge9$ its internal lines have size at most five. Thus the proper trace estimate and the bounds involving $p$ are unchanged. For the lines crossing the core use $q\ge t$, since lines joining a fixed exterior point to the $t$ core points are distinct. Together with the pair-saving bound $q\ge tg-\binom g2$ and its improvement at $l=3$, this still rules out all 33 parameter cases. In particular $10p+14q-t>0$ in the bound excluding $t\ge15$.
* In Section 5, a core line of size $s\ge6$ now has $|U\setminus X|\ge s$, so undefined joins pay for all its pairs. The only remaining charges are from core lines of size four or five as before. A receiving plane of size $b$ may now contain longer lines. Its exact surplus is the same sum with $2\le j\le b-1$. Every term is nonnegative, so for $b\ge14$ we can keep only those with $j=4,5$ as before.

For $5\le b\le13$, list the line sizes in nonincreasing order. Retain only lists giving the pair count $\sum_j c_j\binom j2=\binom b2$ and $jc_j\le b\lfloor (b-1)/(j-1)\rfloor$ for each $j$. For each initial segment consisting of all lines of size at least some $j\ge3$, the sum of its sizes less the number of pairs of lines in the segment is at most $b$. Also the two largest sizes sum to at most $b+1$. Equality forces these lines to cover the entire plane, so all remaining lines have size at most two. The [checker](check_local_lines.py) verifies that the supply covers the demand from Section 5 in each of 1,934 remaining profiles containing at least one four- or five-point line. [Recorded output](checks_local_lines.txt)

If there is a line of more than two points then rank-two surplus is untouched. Otherwise the [earlier result](seven-lines.md) applies, completing the proof. This is a research argument with AI assistance and finite arithmetic checks, awaiting independent review.

## Example with a long line

Let $X=\{1,\ldots,6\}$ and take a disjoint set $L$ of any size at least nine. As the complementary family use $L$, its singletons, all mixed pairs with one endpoint in each part, and all subsets of $X$ satisfying the implication $\{1,2,3\}\Rightarrow 4$. It is intersection-closed and has height seven including its empty bottom. Pairs on $L$ generate $L$, and all other pairs are closed. All rank-five and rank-six sets lie inside $X$, where lines have size two. Thus the local conditions hold. The exceptional degree grows with $|L|$. Also the join of $\{1,2\}$ with 3 has rank four and has two further strict extensions. Thus even the earlier unit-rank-growth criterion need not hold.
