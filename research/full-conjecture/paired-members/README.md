# When two disjoint members force an abundant point

Let $A,B$ be disjoint, nonempty members of a finite union-closed family. Write $a=|A|\le b=|B|$. Suppose **every member that meets one of the two blocks partially meets the other block**. A partial intersection is nonempty and proper. Equivalently, on $A\cup B$ every trace is either a union of whole blocks or meets both blocks. It suffices to check this on generators because the allowed traces are closed under union.

Under this hypothesis a point of $A\cup B$ is guaranteed to occur in at least half the family **exactly** for the following sizes:

- $a=1$ or $a=2$, for any $b$.
- $a=3$ and $3\le b\le7$.

This is a classification for abundance on the two marked blocks. The examples for all other sizes have abundant exterior points.

## A restriction on hypothetical counterexamples

For every disjoint triple and member of size three through seven in a counterexample, at least one generator must meet one partially and miss the other. In particular, let $r$ triples be isolated components of the hypergraph of all triples, and let $q$ nonempty nontriple generators occur in a generating list that includes all triples. Give each isolated triple a word of length $q$. An exceptional generator gives symbol 0 if disjoint, 1 if its intersection is partial, and a wildcard if it contains the whole triple. Any two words must have an opposing 0 and 1, since no other triple can split an isolated triple. The binary subcubes represented by the words are therefore disjoint. If $f_T$ counts the wildcards for triple $T$, then
$$
\sum_{T}2^{f_T}\le 2^q,\qquad r\le 2^q .
$$
This condition does not force a contradiction for unrestricted $q$. Distinct binary words already satisfy the separation requirement.

## Positive cases

A singleton member gives an injection from sets missing its point to sets containing it. For a two-element member the same injection takes every set containing neither point to a distinct set containing both. The sum of the two degrees is at least the number of members.

For two larger blocks fix the exterior trace outside $A\cup B$. Adding $A$ or $B$ preserves this exterior. The whole-block patterns in the fibre form an upper ideal of the two-dimensional cube. In this part each block is full at least half the time, by flipping its coordinate from zero to one. Remove those patterns. Every remaining row meets both blocks.

**Two triples admit a direct count.** Write $N_{ij}$ for the number of rows meeting $A$ in $i$ and $B$ in $j$ points, across the whole family. Even without the hypothesis on partial intersections, one has
$$
\sum_{v\in A\cup B}d_v-3m
\ \ge\ N_{11}-2(N_{10}+N_{01})-N_{20}-N_{02}. \tag{1}
$$
In one exterior fibre let $e$ count rows meeting both triples in singletons. These rows contribute $-e$ to the left side. Let $x,y$ be the numbers of distinct left and right singletons they use. Adding the right triple forces $x$ singleton/full patterns, and their pairwise unions force $\binom{x}{2}$ double/full patterns. Their total positive contribution is $x+2\binom{x}{2}=x^2$. Exchanging the two triples gives another $y^2$, on disjoint patterns. Since $e\le xy$, the positive contribution is at least $2e$. The whole-block part contributes at least zero. The only remaining negative ranks are a singleton or a double on one side and an empty trace on the other. This proves (1). For a strict counterexample of odd size its left side is at most $-3$.

**A triple and a $k$-set.** For $3\le k\le7$ give weight $k$ to each point in $A$ and weight one to each point in $B$. Half the signed imbalance of one row, with nonempty traces $S,T$, is
$$
 k(|S|-2)+|T| .
$$
For each nonempty proper $T\subset B$, the possible $S$ form an empty family or a union-closed family of nonempty subsets of $[3]$ containing $[3]$. There are at most $2^7$ candidate families. At $T=B$, every remaining row has a proper nonempty $S$ and contributes $k(|S|-1)\ge0$.

For each singleton $T=\{j\}$ record which singleton left traces occur. If at most one occurs, record 0. Otherwise record its subset of $[3]$, one of the four masks $3,5,6,7$. Up to permuting the $k$ right points there are $\binom{k+4}{4}$ such records. The rows specified by a nonzero record must be present. Close them under unions and under adding either whole block. These operations give forced left traces at every $T$.

For each proper nonempty $T$, minimize the displayed imbalance over the at most $2^7$ left families consistent with its forced rows and its record, if $T$ is a singleton. For $T=B$ count only the nonnegative forced contributions. Adding these independent minima gives a lower bound for the fibre. The minima over all records for $k=3,4,5,6,7$ are all zero. This accounts for 35, 70, 126, 210 and 330 records, respectively. The weighted sum is thus nonnegative and one marked point is abundant. All minimizations are finite integer enumerations. [Checker](thresholds.py) · [Recorded output](checks.txt)

For $3+4$ there is also an **equal-weight result**. In every fibre the seven marked degrees sum to at least $7/2$ times the fibre size. For the nonbase part give each admissible trace $s$ a Boolean variable. Enforce union closure when the union stays in the nonbase part, and enforce adding either whole block in the same way. The full grid is already accounted for in the base. Request a total $\sum_s(2|s|-7)x_s\le-1$. The checker rewrites each negative coefficient using a complemented literal and encodes the resulting weighted budget by a recurrence on the remaining terms and budget. A forced node implies the applicable successor is feasible on either truth value of the current literal. The root asserts feasibility of the original budget. CaDiCaL 3.0.1 returned UNSAT, and the independent LRAT checker verified its proof against the generated 5,069-variable, 13,480-clause formula. [Formula generator](check.py) · [LRAT certificate](three-four.lrat.xz)

## Where the guarantee fails

**Two four-sets.** On eight bits let the blocks be masks 15 and 240. The closure of the masks $15,240,33,40,136,137,161$ and the empty union has 18 members of total rank 70. Every trace is permitted. Gurobi located this example. The verifier constructs it directly.

To make every marked degree deficient, use disjoint exterior labels and let each tag omit one exterior label. At empty exterior put the four whole-block patterns. At each of 32 tags put one copy of the 18 patterns. Use the eight permutations given by simultaneous cyclic rotation within both blocks and an optional block swap, each four times. At full exterior put the 228 allowed traces. Each tag family contains the whole-block patterns and is union-closed. Two distinct tags unite to full exterior. Direct enumeration gives 808 rows and degree 403 at each of the eight marked points. Each exterior point has degree 786. [All-pairs check](check.py)

**A triple and an eight-set.** Use the same tagging construction, with all four whole-block patterns at empty exterior and all 1,788 allowed traces at full exterior. For every three-subset $D$ of the right block, take 16 tags whose family consists of the whole-block patterns and all $S\cup T$ with $\varnothing\ne S\subseteq A$ and either $\varnothing\ne T\subseteq D$ or $T=B$. For each $i\in A$ take another 6,540 tags carrying the base and just $\{i\}\cup B$. These local families are closed under union, contain the base and have permitted traces. Every two distinct tags again unite to full exterior. Counting gives 152,756 rows, with degrees 76,371 on the triple and 76,335 on the eight-set, both below 76,378. Every exterior point is absent only at the empty exterior and its own tag, and hence is abundant. [Integer verification of all layer counts](thresholds.py)

Cloning points inside either marked block preserves member counts, all marked frequencies and the allowed trace property. The $4+4$ construction therefore covers all $b\ge a\ge4$. The $3+8$ construction covers every $a=3,\ b\ge8$. These examples concern a prescribed marked pair in an otherwise arbitrary union-closed family.

## Replay

Run the two Python 3 scripts with assertions enabled. To verify the independent equal-weight certificate, generate its CNF, decompress the proof and run the LRAT checker on those two files.

~~~sh
python3 -IB thresholds.py
python3 -IB check.py --cnf /tmp/frankl-three-four.cnf
xz -dc three-four.lrat.xz > /tmp/frankl-three-four.lrat
lrat-check /tmp/frankl-three-four.cnf /tmp/frankl-three-four.lrat
~~~
