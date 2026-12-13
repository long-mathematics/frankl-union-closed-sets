# One weighting for every upper subfamily

Research draft · 12 December 2026 · [Two-family equivalence](../equivalence.md) · [Integer checks](checked.txt)

**Update.** The [common weighting theorem](../../../../tensor/amplification/descent/weights/) now applies at any positive universal frequency bound and to increasing probability laws. It also gives an [estimate on balanced separators](../../../../tensor/amplification/descent/weights/separators.md).

Let $F$ be a union-closed family of at least two rows on its union $V$. Call $A\subseteq F$ **upper** if $X\in A$, $Y\in F$ and $X\subseteq Y$ imply $Y\in A$. Take only nonempty upper subfamilies. They contain the same top row $V$ and are themselves union-closed. Put $a_A=\ln|A|$, $L=\ln|F|$ and let $q_i(A)$ be the uniform proportion of rows of $A$ omitting $i$.

**Theorem.** Frankl's conjecture is equivalent to each of the following statements over all $F$.

1. For every distribution on the upper subfamilies, with $A,B$ independent copies and $\mathbb E a_A>0$,
$$
       \max_i\mathbb E p_i(A)\ \ge\
       \frac12+\frac{\mathbb E|a_A-a_B|}{4\mathbb E a_A},
       \qquad p_i(A)=1-q_i(A).                                       \tag{1}
$$
2. There is **one** probability vector $w$ on $V$ and one nonnegative nonincreasing step function $h$ on $[0,L]$ with integral one, constant between consecutive log integers, such that **every** upper $A$ of size at least two satisfies
$$
 \boxed{\quad
    \sum_i w_i p_i(A)\ \ge\
      \frac12+\frac{a_A}{2}
          \int_0^L\left(h(t)-\frac{{\bf1}_{[0,a_A]}(t)}{a_A}\right)^2dt .
       \quad}                                                         \tag{2}
$$
Endpoints of intervals can be ignored. Both formulations involve only sizes and point counts in one poset. The second forces all upper families tight at half for this choice of weights to have **the same size**. If all frequencies of $F$ are at most half then (2) forces $h=1/L$ almost everywhere.

The [overlap refinement](overlap.md) distinguishes upper families of equal size. It gives a strictly convex problem and common weights for which at most one nontrivial upper subfamily can be tight at half.

The **constant profile** $h=1/L$ gives the particularly simple requirement
$$
                  \sum_i w_i q_i(A)\le\frac{\ln |A|}{2\ln |F|}.          \tag{3}
$$
We prove (3) for distributive lattices, their extensions by an arbitrary increasing condition on one extra point, and products and upper restrictions of such families. We also give a short integer verification of (3) through four points. We do not know whether (3) always holds or whether it follows from Frankl. The exact equivalence uses the free profile in (2).

## 1. The quadratic problem

Each product $A\vee B$ is contained in $A\cap B$ by upperness. Under Frankl the [averaged product theorem](../equivalence.md) gives
$$
 2\min_i\mathbb E q_i(A)\,\mathbb E a_A
  \le\mathbb E\ln |A\vee B|\le \mathbb E\min(a_A,a_B).
$$
Expanding the minimum proves (1). Conversely the law concentrated on $F$ gives Frankl. One-row families with nonempty union are immediate.

Drop the one-row upper family, whose omissions and log size are all zero. By homogeneity (1) says that for all nonnegative masses $y_A$ on the remaining upper families normalized by $\sum_A a_A y_A=1$,
$$
 \tfrac12\left\| \sum_A y_A e_A\right\|^2
       \ge \min_i\sum_A y_A q_i(A),\qquad e_A={\bf1}_{[0,a_A]}.        \tag{4}
$$
The norm and inner product are those of $L^2[0,L]$. The identity $\langle e_A,e_B\rangle=\min(a_A,a_B)$ is what permits a convex minimization here.

Minimize the left side minus the right side over the compact normalized simplex. For a minimizer $y$ put $h=\sum_A y_A e_A$ and let $I$ consist of the minimizing points on the right at $y$. For every other feasible vector $z$, the right directional derivative toward $z$ is nonnegative,
$$
 \max_{i\in I}\ \sum_A(z_A-y_A)(\langle h,e_A\rangle-q_i(A))\ge0.
$$
By the finite minimax theorem there is a probability vector $w$ on $I$ making this inequality hold in weighted mean for **all** $z$. Indeed it is a matrix game with one side choosing $i\in I$ and the other choosing a vertex of the normalized simplex. Write $Q_A=\sum_i w_i q_i(A)$. Testing the vertex of mass $1/a_A$ at $A$ gives
$$
 \frac{\langle h,e_A\rangle-Q_A}{a_A}\ \ge\
 \|h\|^2-\min_i\sum_B y_B q_i(B)\ \ge\ \tfrac12\|h\|^2 .
$$
Rearrange and complete the square to get (2). The normalization gives $\int h=1$ and the required step form is automatic.

Conversely (2) gives $Q_A\le\langle h,e_A\rangle-a_A\|h\|^2/2$. Multiply by $y_A$ and sum. With $g=\sum_A y_Ae_A$, the right side becomes $\langle h,g\rangle-\|h\|^2/2\le\|g\|^2/2$, proving (4).

## 2. The constant profile and a construction rule

Equivalently give unnormalized weights $v_i=Lw_i$ with total $L$. Condition (3) becomes
$$
                 2\sum_i v_i q_i(A)\le\ln |A|                         \tag{5}
$$
including the singleton top. The same condition implies $2\sum_i v_i\Pr(i\notin X)\le H(X)$ for every probability law increasing under inclusion on $F$. Decompose the probabilities by their positive level sets, each a uniform law on an upper family with mixture mass equal to the level increment times the family size. Apply (5) and entropy concavity. Conversely these laws include the uniform law on each upper subset, allowing zero probabilities below it.

**Adjoining a point.** Start with a family $G$ satisfying (5) and an upper set $E$ in $G$. Write $f=|E|/|G|$. Add an optional point $z$ to obtain
$$
                 F=G\cup\{X\cup\{z\}:X\in E\}.
$$
This is union-closed. Keep the previous weights and give $z$ weight $\ln(1+f)$. They work whenever for each nonempty upper $U$ of $G$, writing $r=|U\cap E|/|U|$, we have
$$
                (1+r)\ln(1+r)-r\ln r\ \ge\ 2\ln(1+f).               \tag{6}
$$
In particular it suffices that $r\ge f$. The left side is increasing, and $-f\ln f\ge f(1-f)\ge(1-f)\ln(1+f)$, with the endpoint by continuity.

To prove the rule, take any upper $A$ of $F$. Its two sections after erasing $z$ are upper in $G$, and the one section contains the intersection of the zero section with $E$. If the zero section is empty we are done. Otherwise let it be $U$ and let $s$ be the size of the one section divided by $|U|$. Then $s\ge r$. Average the old inequalities in the proportions of the section sizes, ignoring a missing section. The unused part of $\ln|A|$ is the entropy of the section bit, exactly $((1+s)\ln(1+s)-s\ln s)/(1+s)$. This pays the new term $2\ln(1+f)/(1+s)$, proving (5).

The rule can allow negative correlation. Start with the empty set, all three pairs on three points and the top. Equal weights $v_i=(\ln 5)/3$ satisfy (5). For a proper upper family of the top and $j$ pairs the test is $5^{2j}\le(j+1)^{3(j+1)}$ for $0\le j\le3$, and the full family has omission probability $2/5$ at each point. Take $E$ to consist of one pair and the top. Here $f=2/5$, while the minimum $r=1/3$ is attained by the other two pairs and the top. Inequality (6) reduces to $4^4 5^6\ge3^3 7^6$ at this minimum.

## 3. Distributive lattices and closure properties

The uniform law on order ideals of a finite poset has nonnegative correlation for any two increasing events. Here is a proof. Condition on the intersection and union of two independent uniform ideals. The connected components of the comparability graph on their difference are independently assigned to the first or the second ideal by fair bits. Indeed comparable elements cannot lie on opposite sides, and every such assignment works. For two increasing events the probability of both on the first ideal is at least the probability of the first event on the first ideal and the second event on the second ideal. Conditional on the intersection and union this follows because the first ideal increases with the bits while the second decreases, and their conditional laws agree. The fair-bit correlation inequality follows by induction conditioning on one bit. Averaging proves the assertion.

Build the ideal family in any linear extension, starting with the one empty row of total weight zero. At each step the new element may be included exactly when all its strict predecessors have been included. The condition is increasing, so the preceding correlation argument gives $r\ge f$. This proves (5) for all ideal families. The same proof allows one final arbitrary increasing condition, even if the resulting family is no longer an ideal family.

For a finite distributive union-closed lattice under inclusion, the meet is allowed to differ from intersection. The [generator argument](../ideals.md#3-why-distributivity-rules-out-the-obstruction) gives an isomorphism with the ideals of the join-irreducibles and a distinct point reading each membership bit. To apply it first erase the common bottom row, which is the meet of all members, to obtain the empty row. Transfer the ideal weights to the reading points, with zero elsewhere. This also allows a further optional point as above.

**Products.** On disjoint grounds use the original unnormalized weights on each factor. A uniform row $X$ of an upper subset of the product is uniform on an upper section of each factor given the others. Apply (5) conditionally. The sum of the conditional entropies of the factors given their complements is at most $H(X)$ by the chain rule.

**Upper restrictions.** An upper subfamily has only upper subfamilies of the original family as its own upper subfamilies. Keep the same normalized weights in (3), since the denominator can only decrease. The union of the rows is unchanged.

## 4. Replay

Run `python3 -IB check.py | diff -u checked.txt -` here with Python 3.10 or later. The [checker](check.py) uses no solver. It suffices to include the empty row, since adjoining it leaves the original family upper. The program generates union-closed families by their two compatible sections, removes point permutations, and lists upper subfamilies by considering larger rows before smaller rows. For weights $w_i=c_i/d$ it tests
$$
 |F|^{2\sum_i c_i |\{X\in A:i\notin X\}|}\le |A|^{d|A|}.
$$
The [replay](checked.txt) checks 4,455 upper sets of size at least two across 183 representatives. Denominators at most four suffice for these examples. This is a check of the constant profile only. The general equivalences, constructions and code were prepared with AI assistance and await independent review.
