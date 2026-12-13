# Simultaneous splits against one distribution of partners

Research draft · 12 December 2026 · [Averaged equivalence](../equivalence.md) · [One-sided splits](../splits.md) · [Exact replay](checked.txt)

**Main reduction.** If Frankl fails, there is a probability distribution of union-closed families in which every point has mean frequency exactly half. Every nontrivial partition of every positive atom into union-closed pieces must satisfy a strict inequality against **the same distribution**. Two further versions work entirely inside any smallest ordinary counterexample.

For one-point splits we can drop the balancing and the singleton partners to obtain a simpler necessary condition. It is impossible on at most four points by a [short integer certificate](cuts.txt). It **is possible on five points**. Keeping the balance eliminates that example even when arbitrary singleton partners are allowed. We give a further exclusion in every dimension using the [optional point theorem](../optional/). The unrestricted problem remains open.

Use natural logarithms except where indicated. Let $x$ be a probability distribution on nonempty union-closed families on a common finite nonempty ground. Write $A,B$ for independent draws, and put
$$
 \ell(A)=\ln |A|,\quad L=\mathbb E\ell(A),\quad J=\mathbb E\ell(A\vee B),
 \quad P_i=\mathbb E p_i(A),\quad P=\max_i P_i.
$$
Here $A\vee B$ consists of the distinct unions of a row from each input, $p_i(A)$ is the uniform fraction of rows containing $i$ and $q_i(A)=1-p_i(A)$. We call a family nontrivial if it has at least two rows. An atom means a family of positive mass.

## 1. A balanced maximum

Suppose the [equivalent inequality](../equivalence.md) $J\ge2(1-P)L$ fails on this ground. This happens in particular for a deterministic Frankl counterexample. The following operations preserve strict failure.

* Use unnormalized masses. Write $M$ for total mass, $P_i,L$ for the corresponding linear sums and $J$ for the quadratic sum. The gap is $2(M-P)L-J$, homogeneous of degree two.
* For each $i$ add mass $P-P_i$ on the one-row family whose row is $\{i\}$. Now every load equals the old maximum. If the added mass totals $t$, then $L$ stays fixed and $J$ increases by at most $2tL$. Adjoining a fixed row cannot increase a family size, and products of two singleton families have log size zero.
* If $M<2P$, add mass $2P-M$ on the family consisting of just the empty row. If $M>2P$, add mass $M-2P$ on the family consisting of just the full ground. The first changes $J$ by twice the added mass times $L$, and the second changes neither $J$ nor $M-P$.

Normalize to probability. Now every $P_i=1/2$ and $J<L$. Choose $J/L<c<1$ and **maximize**
$$
                          cL-J                                                   \tag{1}
$$
over probability laws with these same means. This finite-dimensional compact problem has a positive maximum.

**Theorem.** At a maximum, for every atom $A$ and every random nonempty union-closed family $C$ with $\mathbb E p_i(C)=p_i(A)$ for each $i$, independent of $B$,
$$
  \mathbb E_B\ell(A\vee B)-\mathbb E_{C,B}\ell(C\vee B)
       \le \frac c2\big(\ell(A)-\mathbb E_C\ell(C)\big).                          \tag{2}
$$
Indeed move a small positive mass from $A$ to the law of $C$. The derivative of (1) is nonpositive, and the symmetric quadratic term contributes twice the one-sided change. This argument applies to all the replacements at the original maximum. In particular, partition $A$ into nonempty union-closed pieces $C_j$ and use probabilities $a_j=|C_j|/|A|$. The loss on the right before multiplying by $c/2$ is the entropy $-\sum_j a_j\ln a_j$, strictly positive for every proper partition.

**Additional tests.** Choose a maximizer with as few atoms as possible. For each nonzero real vector $v$ on its support with $\sum_A v_A=\sum_A v_Ap_i(A)=0$ for all $i$,
$$
                 \sum_{A,B}v_Av_B\,\ell(A\vee B)>0 .                               \tag{3}
$$
Indeed both signs of a small displacement are feasible, so the linear term vanishes and the displayed quadratic form is nonnegative. Equality would make the objective constant all the way to an endpoint where an atom disappears.

At a minimum ground size admitting failure each point must have an edge in at least one atom, meaning two rows differing only there. Otherwise projection off that point preserves all family sizes and remaining frequencies while product sizes can only decrease. At one point the absence of an edge would already force $L=0$.

## 2. What has to happen on every varying bit

For a varying bit $i$ of $A$, let $A_0,A_1$ be its sections **retaining the bit**. Put $p=p_i(A)$, $r=1-p$, $h=-p\ln p-r\ln r$, and
$$
 D_i(A\mid B)=\ell(A\vee B)-r\ell(A_0\vee B)-p\ell(A_1\vee B),\qquad
 s_i(A,B)=D_i(A\mid B)-q_i(B)h .
$$
Equation (2) gives
$$
                 \mathbb E_B s_i(A,B)\le -(1-c)h/2<0.                             \tag{4}
$$
A partner constant at $i$ has nonnegative score. If always present this follows from inclusion. If always absent the two products are disjoint, so the log of their combined size is at least the weighted log average with weights $r,p$ plus $h$, by concavity of the log applied after dividing the two counts by $r,p$.

Dropping all one-row families and renormalizing therefore yields a nonempty set $T$ of nontrivial union-closed families and a **single** positive probability vector $y$ on $T$ with
$$
            \boxed{\quad \sum_{B\in T}y_B s_i(A,B)<0
                        \quad(A\in T,\ i\text{ varying in }A).\quad}               \tag{5}
$$
No balance is asserted after this operation. One may take $y$ rational by strictness. If $p\ge1/2$ then $s_i(A,A)\ge r^2\ln r-p^2\ln p\ge0$. Indeed $A_1\vee A=A_1$ and $A_0\vee A\subseteq A$. For the sign put $z=p/r\ge1$ and use $z^2\ln(1+1/z)-\ln(1+z)\ge0$, whose derivative is $2z\ln(1+1/z)-1>0$. Thus an abundant varying bit requires a **different** partner varying there.

There is also a restriction before dropping singletons. As $A_1\vee B$ lies in the positive section of the output,
$$
        D_i(A\mid B)\ge -p\ln p_i(A\vee B).
$$
For $p\ge1/2$, (2) implies
$$
      \prod_B p_i(A\vee B)^{x_B}\ \ge\ \exp[-ch/(2p)]\ \ge\ 2^{-c}>1/2 .          \tag{6}
$$
So the geometric mean of this point's frequencies in the products must strictly exceed half, even though its arithmetic mean in the partner families is half.

## 3. Two versions inside an ordinary counterexample

Suppose $F$ is a counterexample of minimum cardinality among those containing the empty row. The constructions below guarantee an abundant **varying** bit in every nontrivial block that occurs.

Choose any occurring point of $F$. Write $p$ for its frequency and $q=1-p$. Split at this point into $F_0,F_1$. With probabilities $q,p$ these give
$$
                    J-L=pq\ln(p/q)<0
$$
by $F_0\vee F_1=F_1$ and $F_j\vee F_j=F_j$. We may erase this bit in the two fibres and in all subsequent refinements since it is fixed on each fibre and on each product. Keep the fibre label if needed. Choose $J/L<c<1$ at this initial split.

**Minimality detail.** Each subsequent block lies within an initial fibre. A singleton occurrence of the chosen point would mean its only containing row was the top. The other $|F|-1$ rows would form a smaller family containing the empty row. They have nonempty union since a two-row family cannot fail. Any abundant occurring point there would become abundant after the top is restored. Thus the chosen point occurs at least twice. The positive fibre is smaller than half of $F$. Consequently both fibres have at most $|F|-2$ rows and adding the empty row to any nontrivial block after erasing constants still gives a smaller family. This proves the varying-bit assertion for every block we use.

**One law.** Maximize (1) over distributions of nonempty union-closed subfamilies of the two fibres whose average uniform row law is the original uniform law on $F$, with labels retained. The feasible set contains the initial split and is compact. Every further partition of a positive atom preserves feasibility in the derivative argument. Hence (2) holds for these partitions and (6) holds for every abundant varying point. All original frequencies are strictly below half so (4) holds as well. This gives (5) inside the given fibres. The distribution can be a fractional covering of the rows.

**Two partitions.** There are also two ordinary partitions $\mathcal P,\mathcal Q$ of $F$ into union-closed blocks refining the initial split, each with at least one nontrivial block. Use the sizes divided by $|F|$ as probabilities in each partition. For every block on either side (2) holds for all further partitions of that block against the law on the **opposite side**. Thus (6) holds in both directions.

To prove this, maximize $c(L_{\mathcal P}+L_{\mathcal Q})-2J(\mathcal P,\mathcal Q)$ over pairs of such partitions, initially permitting all singletons. The starting pair has positive value. If one side consists entirely of singletons, for a block $A$ on the other side and a uniform row $Y$ of $F$, $\ell(A\vee\{Y\})$ is the log size of the projection onto the complement of $Y$. This bounds the entropy of that projection of a uniform row of $A$. Read in a fixed order. Each retained coordinate contributes at least its conditional entropy given the entire previous prefix. Averaging retains each with probability greater than half, so the mean log product size is at least $\ell(A)/2$. This rules out a positive value when one side is all singletons. Splitting just one block of either maximizing partition now gives (2) by direct subtraction. The two partitions need not be identical.

## 4. An exclusion using the balance

Use bits in this section, scaling the logs, scores and entropies consistently. Suppose the whole ground consists of $s$ free points $S$ and one extra point $z$. Write $D=2^s$, $m=D+1$, $b=\log_2(m/D)$. Consider
$$
               A=2^S\cup\{S\cup\{z\}\}.
$$
For **every** union-closed partner $B$ on this ground,
$$
 D_z(A\mid B)\ \ge\ \frac1m\sum_{i\in S} q_i(B)+ b q_z(B).                       \tag{7}
$$

Indeed if the partner omits $z$ throughout, $A_0\vee B$ has size $u\le D$ and the positive section adds one. Thus $D_z=(\log_2 u)/m+\log_2(1+1/u)$. Here $\log_2 u\ge\sum_{i\in S}q_i(B)$ by choosing a row of $B$ with at least the mean number of omissions and freely filling them. If the partner has $z$ throughout, $D_z=\log_2|A\vee B|/m$ and the same filling argument works.

In the mixed case write $t=p_z(B)$, and $H_*$ for the conditional entropy of the row given the bit at $z$. The two separate upward closures in [Theorem 2](../optional/#4-one-extra-top-row-against-an-arbitrary-partner) give
$$
 \log_2 |A\vee B|\ge\sum_{i\in S} q_i(B)+h(t)+H_*/2
                 \ge\sum_{i\in S} q_i(B)+m b(1-t).
$$
The last step is the scalar inequality proved there. Again $D_z=\log_2|A\vee B|/m$ since the top row can already be reached from $A_0$.

Now $h(1/m)=s/m+b$. At the balanced maximum in Section 1 the right side of (7) averages to $h(1/m)/2$, contradicting (2). This removes such an atom with **no hypothesis on the other atoms**. More generally one can use a block $S\cup\{z\}$ if $A$ and every partner factor across that block and its complement, since exterior terms then cancel from $D_z$.

## 5. Where weaker tests fail

On $k$ ordinary points and one extra point $z$ put
$$
 T_k=\{A_1,\ldots,A_k\},\qquad
 A_i=\{X\subseteq[k]:i\in X\}\cup\{[k]\cup\{z\}\}.
$$
Every $A_i$ has $m=2^{k-1}+1$ rows. Its product with $A_j$ consists of the base rows containing both required points and the extra top row.

* At $k=3$, each $A_i$ can separately use the uniform law on the **other two** to make all its varying-bit averages strictly negative. The certificate in Section 6 rules out a common law on any nonempty subset.
* At $k=4$ the uniform law on **all four** works simultaneously in (5). This is a genuine limit of that necessary condition. In any Cartesian power use the same index in every block. Since log product sizes add, each split has unchanged score on its block, so there are examples in arbitrarily large dimensions.
* Nevertheless no balanced law supported on $T_4$ and arbitrary singleton families, using at least one member of $T_4$, can satisfy (2) with $c<1$.

For the last claim fix an active $A_i$. Use (7) with $S=[4]\setminus\{i\}$ and the extra forced point $i$ in $A_i$. For singleton partners the bound follows by filling all available free points exactly as above. For a partner $A_j$ we require just
$$
 \log_2 9\ge 4/3+8\log_2(9/8)\quad(i=j),\qquad
 \log_2 5\ge 8/9+8\log_2(9/8)\quad(i\ne j).
$$
Averaging (7) now gives the same contradiction. The additional forced point does matter against general partners. In row masks with the forced bit 1, free bits 2, 4, 8 and bit 16 for $z$, the partner $\{8,9,12,13,31\}$ violates this extension of (7).

The [example checker](examples.py) verifies all signs by integer powers. Arithmetic details for one varying ordinary bit of $A_i$ are as follows. Set $D=m-1$, $p=(D/2+1)/m$, $r=1-p$. Against itself the score is $p\ln(1/p)-rh(p)$. Against the family forcing the queried bit it is zero. Against each remaining family it is $p\ln((D/2+1)/(D/4+1))-rh(p)$. For the bit $z$ the score is $\ell(A_i\vee B)/m-(1-1/m)h(1/m)$ for every partner in $T_k$. These formulas use natural logs, as do the next section and the checker before exponentiation.

## 6. An exact certificate for the common law test

**Theorem.** No nonempty support on at most four points satisfies (5). This concerns the relaxed system of scores. The [earlier pair theorem](../README.md) already proves the averaged product bound through five points.

Enumerate all nontrivial families. Start with a complete undirected graph including loops. A potential support must be a clique containing all its loops. For a proposed pair $A,C$ of atoms, every possible partner must be in their current common neighborhood. Form a nonzero nonnegative linear combination of the score rows of these two atoms. If it is nonnegative on that entire neighborhood then (5) forbids the pair, since its mean would be strictly negative. Delete the edge. A loop deletion removes the vertex. The same inference holds for all simultaneous permutations of the points since the graph stays invariant. No symmetry of the unknown law is used.

The [certificate](cuts.txt) first uses single-vertex tests against all surviving families. After the line `pairs` it uses the graph rule. Each line gives masks $A,C$ followed by nonnegative integer coefficients for the varying bits of $A$ in increasing order and then of $C$ if distinct. Row $j$ is encoded by its binary point mask and has weight $2^j$ in the family mask. Coefficients multiply $|A|s_i(A,B)$ or $|C|s_i(C,B)$ respectively.

The [verifier](check.py) starts in dimension zero with the empty family and the family consisting of the empty row. It recursively combines any two union-closed sections if every cross union is in the one section, exactly the remaining requirement for closure. For each verification partner $B$ put $n=|B|$, $k=|B_0|$, $m=|A|$, $u=|A_0|$, $v=|A_1|$, $N=|A\vee B|$ and $N_j=|A_j\vee B|$. It computes
$$
 \exp(mn s_i(A,B))=
 \frac{N^{mn}(u^u v^v)^k}{(N_0^u N_1^v)^n m^{mk}} .
$$
The extra factor $n$ in the exponent is common to all rows in this comparison. Integer products decide the sign even in equality cases. The replay uses 333 individual cuts leaving 274 labelled candidates and 1,284 compatibility cuts leaving none, with 998,306 comparisons in total.

The same conclusion holds on any ground if there is a common partition into blocks of size at most four and every atom is a Cartesian product on it. Project to one block where some atom varies. Products factor and the exterior terms cancel. Group identical projected families, then drop singleton projections, preserving strict negativity at the remaining varying bits. This would give (5) on at most four points, padding by unused points as necessary.

## Replay

Run in this directory with Python 3.10 or later. Both checks use only the standard library.

~~~sh
python3 -IB check.py | diff -u checked.txt -
python3 -IB examples.py | diff -u examples.txt -
~~~

The [recorded replay](checked.txt) and [example output](examples.txt) are separate. The optional [search](discover.py) uses SciPy and HiGHS to propose cuts, with integer checks before acceptance of rounded multipliers. To run it use `OPENBLAS_NUM_THREADS=1 python3 -IB discover.py > trial.txt`. The proof does not depend on reproducing the solver's choices. These arguments and code were prepared with AI assistance for independent review. Neither the necessary split tests nor the examples decide Frankl's conjecture.
