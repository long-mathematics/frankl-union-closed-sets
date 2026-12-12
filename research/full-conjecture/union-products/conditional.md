# Conditional union entropy and a test using nested projections

Research draft for independent review · 11 December 2026 · [Superset counts](../entropy-cubes/supersets.md) · [Projection formulation](equivalence.md) · [Exact checks](conditional_checks.txt)

Let $F$ be a finite union-closed family of $m$ rows. Let $X,Y$ be independent uniform rows. Write
$$
 L=\log m,\qquad K=H(X\cup Y\mid Y),\qquad p_i=\Pr(i\in X),\quad D=m\max_i p_i .
$$
Use natural logs. Identify equal incidence columns and discard unused points. We assume the union is nonempty.

We give a **lower** bound on $K$ that takes account of every joint frequency. We also pose an **upper** bound that would prove Frankl, verify it through five points, and disprove a seemingly natural strengthening already on six points.

## 1. A lower bound with a positive correction for dependence

For $n\ge2$ distinct columns define
$$
 d_T=\#\{A\in F:T\subseteq A\},\qquad
 r=\min_{|T|\ge2}\frac{D-d_T}{|T|-1},
 \qquad C=\sum_{i=1}^n h(p_i)-L ,
$$
where $h$ denotes binary entropy. The total correlation $C$ is nonnegative.

**Theorem.**
$$
 \boxed{\qquad mK\ge(m-D)L+r C,\qquad r\ge1 .\qquad} \tag{1}
$$

For the combinatorial bound fix $T$. Sort its points in nondecreasing order of degree, breaking ties arbitrarily. For each point except the last take the union of all rows missing it. This row exists since a later point has some occurrence without it, by the degree ordering and distinctness. The union contains every later point. The resulting $|T|-1$ rows are distinct, all contain the last point, and none contains all of $T$. Thus $D-d_T\ge |T|-1$.

For the entropy bound let $H(S)=H(X\cap S)$ be the entropy function on the ground $V$. We use [Abo Khamis, Kolaitis, Ngo and Suciu, *Bag Query Containment and Information Theory*, Lemma 3.10](https://homes.cs.washington.edu/~suciu/bag-containment-pods-2020.pdf#page=7). Applied to this polymatroid, the lemma provides numbers $z_T\ge0$ for nonempty $T\subseteq V$ with
$$
 \sum_{T:T\cap S\ne\varnothing} z_T\le H(S)\quad(S\subseteq V),
 \qquad \sum_T z_T=L,\qquad \sum_{T\ni i}z_T=h(p_i).
$$
These are the coefficients of a normal polymatroid below $H$, agreeing with it on the whole ground and singletons. In particular $\sum_T (|T|-1)z_T=C$.

Condition on $Y=A$. The output reveals exactly the projection of $X$ onto $V\setminus A$. Hence
$$
 mK=\sum_{A\in F} H(V\setminus A)
 \ge\sum_T (m-d_T)z_T
 \ge(m-D)L+rC.
$$
The coefficient $r$ is best possible for the stated mask family if the input $X$ is allowed to be an arbitrary random bit vector, with $L$ and $C$ computed for that input and $Y$ unchanged. Take identical fair bits on a minimizing $T$ and constants elsewhere. This sharpness claim does not impose a common input law.

**Optimization with more information.** One can minimize $\sum_T (m-d_T)z_T$ subject to the two equalities above and nonnegativity. The resulting lower bound on $mK$ is at least (1). It is exact for the relaxation specifying just total entropy and the single-coordinate entropies, with arbitrary finite alphabets. To attain the minimum, for each $T$ take an independent variable of entropy $z_T$ and give an identical copy to each coordinate in $T$. A variable of any prescribed finite nonnegative entropy exists by continuity between a point mass and a sufficiently large uniform law. Each projection reads exactly the variables whose labels it meets.

In particular, for any $u$ and prices $v_i$ satisfying
$$
 \sum_{i\in T}v_i\le D-d_T+u\quad(\varnothing\ne T\subseteq V)
$$
one has $mK\ge (m-D-u)L+\sum_i v_i h(p_i)$. Taking $u=v_i=r$ gives (1). Extra upper bounds on projection entropies can be imposed on the sums of the corresponding $z_T$ as well.

## 2. A finite test from the two interval sizes of each row

Write $f_A$ for the number of rows containing $A$ and $b_A$ for the number contained in $A$, including $A$ itself. Put $B_A=0$ at the top. Otherwise write
$$
 m-b_A=(f_A-1)s_A+t_A,\qquad 0\le t_A<f_A-1,
$$
and set
$$
 B_A=m\log m-b_A\log b_A-
 (f_A-1-t_A)s_A\log s_A-t_A(s_A+1)\log(s_A+1).
$$
Then
$$
 \boxed{\qquad
 \sum_A B_A\ \ge\ m^2 K\ \ge\ m(m-D)L+mr C.
 \qquad} \tag{2}
$$
Indeed, given $Y=A$, the image is exactly the upper interval of $A$ by union closure. The output $A$ itself has $b_A$ preimages. The other $f_A-1$ positive class sizes sum to $m-b_A$. Entropy is maximal when they differ by at most one, by convexity of $x\log x$. This gives $H(X\cup A)\le B_A/m$. One may use the easier bound $B_A/m\le\log f_A$ to obtain
$$
 \prod_A f_A\ \ge\ m^{m-D}\exp(rC).
$$
This strengthens the [projection estimate](../entropy-cubes/supersets.md) whenever $C>0$. Inequality (2) can also use the optimized lower bound of Section 1. A search can use upper bounds on the $d_T$ and on $D$, subject to preserving each lower bound on $m-d_T$. The near-equal class sizes in this calculation need not be attainable by an actual union operation.

**Simultaneous constraints.** With the same nonnegative variables as in Section 1 impose one condition per row,
$$
 \sum_{\varnothing\ne T\subseteq A}z_T\ge L-B_A/m .
$$
Indeed the complementary sum of coefficients is at most $H(X\cup A)$. This retains the individual interval data. When a complete family is known one can replace $B_A/m$ by that exact entropy. The simultaneous constraints, the total, and the singleton equations form a linear feasibility test. A contradiction excludes the proposed data. To implement this test on partially specified rows, every constraint used must hold for all completions under consideration.

## 3. The proposed upper bound

**Update.** The [permuted product construction](conditional-obstruction.md) disproves (3) in general. It even violates the weaker upper bound $(D/m)L$. The implication below explains why the question was of interest.

Order the points so $p_1\ge\cdots\ge p_n$. Set $M_0=1$ and $M_j=|\{A\cap[j]:A\in F\}|$. Consider the question
$$
 \boxed{\qquad K\ \stackrel{?}{\le}\
       G=\sum_{j=1}^n p_j\log(M_j/M_{j-1}) .\qquad} \tag{3}
$$
Ties do not matter by telescoping. Each increment is nonnegative and they sum to $L$. Thus $G\le(D/m)L$. For any family satisfying (3), inequality (1) yields
$$
 (2D-m)L\ge rC .
$$
Consequently (3) would imply Frankl. If no point exceeds half, then $C=0$, so the coordinates are independent by equality in entropy subadditivity. Every nonconstant coordinate takes both values, whence the reduced family is a full cube. Constant ones already exceed half. The case of a single point follows directly.

The inequality passes an [exact check](check_conditional.py) on five labelled points. It is also preserved by Cartesian products on disjoint grounds, since the two conditional entropies add and the two ordered lists can be merged without changing any projection ratio. Thus it holds on products of arbitrarily many factors of up to five points. Inserting fixed or duplicate coordinates leaves (3) unchanged. The general counterexamples use a further union of such products.

The [one-exception proof](one-exception.md) establishes (3) in arbitrary dimension when all points except possibly one can be added freely to every row. It gives an explicit error estimate for general families.

The expression $G$ is the maximum of $\sum_i p_i w_i$ over nonnegative weights totalling $L$ subject only to the **nested** constraints $\sum_{i\le j}w_i\le\log M_j$. This follows by summation by parts. Requiring these constraints on all subsets leads to a different question.

## 4. A stronger comparison fails on six points

Let $P$ be the maximum weighted frequency subject to **all** the projection constraints
$$
 w_i\ge0,\qquad \sum_i w_i=L,\qquad
 \sum_{i\in S}w_i\le\log|\{A\cap S:A\in F\}|.
$$
The [equivalent formulation of Frankl](equivalence.md#4-an-equivalent-condition-on-the-projections-of-one-family) asks for $P\ge L/2$ on every family. The stronger proposed estimate $P\ge K$ fails. In fact it can fail while (3) holds.

Take the empty row and all sets containing a fixed point $x$ on a ground with $a$ other points. Put $b=2^a,\ m=b+1$, with $a\ge1$. We have $p_x=b/m$, and each other point has half that frequency. The constraints omitting just one of the other points give a lower bound $d=\log(m/(1+b/2))$ on each of their weights. All can be set to $d$ at once, assigning the rest to $x$. Indeed $d\le\log 2$ handles subsets missing $x$, and $\log(1+2^j)$ has increasing increments in $j$, handling subsets containing $x$ by taking the last increment $d$ for every omitted point. Thus
$$
 P=\frac b{2m}(2L-ad),\qquad G=\frac b{2m}(L+\log2).
$$

Given $Y$ containing $x$ and $i$ other points, there are $2^{a-i}$ classes of size $2^i$ before including the empty input. That input enlarges one such class by one. For $Y$ empty every class has size one. Consequently
$$
 m^2(L-K)=
 \sum_{i=0}^a\binom ai
 \big[(2^i+1)\log(2^i+1)+(b-2^i)i\log2\big].
$$
For $I$ binomial with parameters $a,1/2$, put $J=\mathbb E[(2^I+1)\log(1+2^{-I})]$. Expanding gives
$$
 m(K-P)=L-\tfrac12ab\log(1+1/m)-(b/m)J,
$$
$$
 m(K-G)=L+\tfrac12b\log(1+1/b)-\tfrac12 b\log2-(b/m)J.
$$
Here $1\le J\le1+(3/4)^a/2$, since $u\le(1+u)\log(1+u)\le u+u^2/2$ by integrating the derivative for $u\ge0$. For $a\ge6$ the first difference is strictly positive because
$$
 a(\log2-1/2)-1-(3/4)^a/2>0
$$
already at six and increasing. For $a\ge4$ the second is negative since $L\le(a+1)\log2$ and $b/2\ge a+2$. The [integer comparison](check_conditional.py) handles the small cases. Thus $K>P$ precisely for $a\ge5$, while $G>K$ throughout this example.

Even with just the nested constraints, replacing $K$ by the mean log **size** of the upper interval is too strong. Take $\varnothing,\{1\},\{2\},\{1,2\},\{1,2,3\}$. Here $5G=\log80$ but the product of the five upper interval sizes is $5\cdot3\cdot3\cdot2\cdot1=90$.

## 5. Computing the correction

One need not enumerate all subsets to compute $r$ on a supplied incidence matrix. For a trial rational $s\ge0$, the assertion $r\ge s$ asks whether
$$
 \max_{|T|\ge2}\left(s|T|-\#\{A\in F:T\nsubseteq A\}\right)
 \le D-m+s .
$$
Give each point a reward $s$ and each row a cost one. Selecting a point forces selection of every row missing it. This gives exactly the displayed objective after optimizing the row choices. For each pair of points force both to be selected, and take the best result over the pairs.

Each problem is a minimum cut. Use arcs of capacity $s$ from the source to points, unit arcs from rows to the sink, and arcs from points to rows missing them of capacity greater than $ns+m$. Use the same large capacity for additional arcs from the source to the forced points. The source side gives the selection, and the cut value is $ns$ minus its net reward. A cut selecting everything costs only $m$, so no large arc is cut. The optimum ratio is among the fractions with numerator in $[0,D]$ and denominator in $[1,n-1]$, allowing exact binary search. The same method checks the price constraints in Section 1 by forcing one point, using each point’s own reward $v_i$, and treating negative rewards as costs.

## 6. Replay and scope

Run `python3 -IB check_conditional.py | diff -u conditional_checks.txt -` with Python 3.10 or later. Enumeration decides rows in decreasing mask order. When inserting a row, all unions with rows already inserted have been decided. A representative marks all its permutations. The traversal counts 2,771,103 nonempty labelled families, represented by 29,327 orbits. All 674 labelled equality cases in (3) become cubes after deleting constant and repeated columns. The replay checks the upper interval bound of (2) throughout. For (1) the replay uses families with at least two distinct varying columns and no constant one, giving 2,747,370 labelled cases. It computes $r$ directly from subsets on this small ground.

The checks compare products of integer powers after clearing denominators. These are checks of finite cases. The general form of (3) is false. The unrestricted conjecture remains open. The proof and code were prepared with AI assistance for independent review.
