# A two-family formulation equivalent to Frankl's conjecture

Research draft for independent review · 11 December 2026 · [Earlier inequality through five points](README.md) · [Stable families](transfer.md) · [Exact checks](ensemble_checks.txt)

**Update.** The [rate formulation](rate-equivalence.md) replaces log cardinalities by optimized entropies and includes probability weights increasing under inclusion. It follows by applying these equivalences to [large products](product-rates.md).

**Theorem.** On a finite nonempty ground $U$, let $A,B$ be **independent draws from the same arbitrary law on nonempty union-closed families** of subsets of $U$. Write
$$
 p=\max_{i\in U}\mathbb E\frac{|\{X\in A:i\in X\}|}{|A|},
 \qquad L=\mathbb E\log|A|,\qquad
 J=\mathbb E\log|A\vee B|,
$$
where $A\vee B=\{X\cup Y:X\in A,\ Y\in B\}$ counts distinct outputs. Then Frankl's conjecture is equivalent to the following assertion over all finite grounds and laws.
$$
 \boxed{\qquad J\ \ge\ 2(1-p)L .\qquad} \tag{1}
$$

The maximum defining $p$ is taken **after** averaging. The rows within each family are uniform. The sampled families need not contain the empty set or use every point. The proof works in any fixed logarithm base greater than one. A second [equivalent formulation](#5-the-local-question-with-two-stable-families) only asks about families stable under a specified union-closed family.

The direction from (1) to Frankl is immediate. For a deterministic family of size greater than one, $A\vee A=A$ and $J=L>0$. A one-member family with nonempty union has an abundant point. The opposite direction requires turning a strict violation by a mixture into an ordinary counterexample. This is done below, without assuming any frequency bound on the individual families in the mixture.

For context, [Peng's coupling equivalence](https://hexagonmath.org/pdf/2612.00255v1) concerns choosing a coupling of two copies of a random set to increase entropy. Here the inputs are random **families**, independence is fixed, and the quantity compared is the log cardinality of the entire family of output unions. The proof below is self-contained.

## 1. Controlling higher products by pairs

For any $s\ge2$ nonempty families $A_1,\ldots,A_s$, even without closure,
$$
 \log\left|\bigvee_{i=1}^s A_i\right|
 \le\frac1{s-1}\sum_{i<j}\log|A_i\vee A_j| .
 \tag{2}
$$
Fix orders on the families and take the lexicographically first input tuple for each distinct union. For any selected pair of positions its subtuple must be the lexicographically first pair giving its own union. A smaller pair could be substituted in the original tuple without changing the full union. Thus the projection of the selected tuples to those two positions has at most $|A_i\vee A_j|$ possibilities. Now take a uniform selected tuple. The sum of the entropies of the pair projections is at least $s-1$ times the full entropy, by reading in order and conditioning each entry on at most its full past. This proves (2).

## 2. Preparing a finite list

Suppose (1) fails. We have $L>0$ and $p<1$. By continuity on a finite probability simplex a rational law still fails, and we use such a law. Put $q=1-p$.

First replace the random family by $\{\varnothing\}$ with probability $3/4$, keeping the original draw otherwise. Use primes for the resulting parameters. This family acts as the identity under $\vee$, so
$$
 L'=L/4,\qquad J'=J/16+3L/8,\qquad q'=1-p/4>3/4 .
$$
In particular $2q'L'-J'=(2qL-J)/16>0$. This step permits us to bound all the higher products using only (2).

Choose a rational $\lambda$ with
$$
 \frac1{2q'}<\lambda<\frac23,\qquad
 \lambda J'< L'.
 \tag{3}
$$
The open interval is nonempty by the strict inequalities above. Take integers $a,t$ with $\lambda=a/t$ such that a list of $a\ge2$ families realizes the primed law under uniform sampling. Append $t-a$ copies of the singleton family $\{U\}$ to obtain $A_1,\ldots,A_t$. The new copies absorb any union product that contains them. Every point has mean frequency at most
$$
 \rho=1-\lambda q'<1/2 .
 \tag{4}
$$
Both types of singleton families used in this construction are union-closed.

For $1\le s\le t$, write $b_s$ for the average log size of the union product over all $s$-subsets of list positions. Equal families at different positions are allowed. We claim
$$
 b_1>b_2,\qquad b_s\le b_2\quad(2\le s\le t).
 \tag{5}
$$
For the first inequality,
$$
 b_1=\frac at L',\qquad b_2=\frac{a^2 J'-aL'}{t(t-1)} .
$$
The diagonal terms removed from the ordered pairs contribute $aL'$ because each family is union-closed. Now use (3). For $s>a$ we have $b_s=0$. Otherwise, conditioned on selecting only original positions, (2) bounds the average log size by $s/2$ times the corresponding average for pairs. Accounting for the chance of avoiding all appended positions gives
$$
 b_s\le\frac{s}{2}\,\frac{(a-2)_{s-2}}{(t-2)_{s-2}}\,b_2
 \le\frac{s}{2}(2/3)^{s-2} b_2\le b_2 ,
$$
where $(x)_h=x(x-1)\cdots(x-h+1)$ and $(x)_0=1$. The final factor is one at $s=2,3$ and decreases thereafter.

## 3. From the list to one union-closed family

Use one disjoint copy of $U$ for each permutation $\pi$ of the $t$ list positions. For each $i$ take the Cartesian product
$$
 P_i=\prod_{\pi} A_{\pi(i)}.
$$
Thus all choices in the different blocks are independent when a uniform row of $P_i$ is drawn. Further take $m$ disjoint copies of the whole construction, using $P_i^{\times m}$ for position $i$. For a nonempty subset $S$ of positions define
$$
 R_S=\bigvee_{i\in S}P_i^{\times m},\qquad
 \mathcal F_m=\bigcup_{\varnothing\ne S\subseteq[t]} R_S .
$$
Each $P_i$ is union-closed. Hence $R_S\vee R_T=R_{S\cup T}$ even when the index sets overlap. In particular $\mathcal F_m$ is union-closed.

Taking all unions of Cartesian products gives the product of the corresponding union families, because the inputs in each block may be chosen separately. For $|S|=s$, as $\pi$ varies, $\pi(S)$ visits each $s$-subset equally often. Thus
$$
 \log |R_S|=m\,t!\,b_s.
$$
Let $D$ be the common size of the $P_i$ and $E$ the common size of $P_i\vee P_j$ for $i\ne j$. By (5), $D>E\ge1$. The single-position families each have size $D^m$ and every other $R_S$ has size at most $E^m$. Intersections of two different single-position families also have size at most $E^m$, since each common row equals its own union with itself.

Fix any point in any one of the blocks. Its frequencies over the single-position families average at most $\rho$ by (4), since the labels in that block form a permutation. Counting distinct rows using the first two inclusion-exclusion terms for the denominator gives
$$
 |\mathcal F_m|\ge tD^m-\binom t2 E^m,\qquad
 \deg_{\mathcal F_m}(i)\le \rho tD^m+2^t E^m
$$
for every ground point $i$. In particular choose any positive integer $m$ with
$$
 \left(2^{t+1}+\binom t2\right)(E/D)^m < (1-2\rho)t.
$$
All frequencies are then strictly below half. The union is nonempty since $D>1$. This gives a finite counterexample to Frankl and proves the equivalence.

The [four-position comparison](affine/README.md) gives an alternative to using all permutations. It needs only polynomially many blocks for a suitably prepared list and includes an explicit 5,760-block design for 16 positions with nine active entries. Importantly, (1) is proved equivalent to the **unrestricted** conjecture. A bound for deterministic families on a fixed ground does not automatically yield (1) on that same ground.

## 4. An equivalent condition on the projections of one family

Write $\pi_S A=\{X\cap S:X\in A\}$. Here is a deterministic reformulation of Frankl, on all families of size at least two.

**Projection condition.** For each nonempty union-closed family $A$ there are nonnegative weights $w_i$ such that
$$
 \boxed{
 \sum_i w_i=\log |A|,\qquad
 \sum_{i\in S}w_i\le\log|\pi_S A|\quad(S\subseteq U),\qquad
 \sum_i w_i p_i(A)\ge\tfrac12\log|A| .
 }
 \tag{6}
$$
Here $p_i(A)$ is the uniform frequency of $i$ in $A$. The weights need not be the conditional entropies of a coordinate order. Projection sizes can give more room than the entropies of nonuniform projections.

Clearly (6) implies Frankl. For the other direction we give the more general statement for a law on families. Put $p_i=\mathbb E p_i(A)$, $f(S)=\mathbb E\log|\pi_S A|$. Assuming (1) for all laws, one can choose $w_i\ge0$ with
$$
 w(U)=L,\qquad w(S)\le f(S),\qquad
 \sum_i w_i p_i\ge L-J/2 .
 \tag{7}
$$
As usual $w(S)=\sum_{i\in S}w_i$. Specializing to a single family gives (6).

To prove (7), write
$$
 C(A,B)=\log|A|+\log|B|-\log|A\vee B| .
$$
For arbitrary nonnegative masses $x_A$ on the families, (1) by normalization says
$$
 \sum_{A,B}x_Ax_B C(A,B)
 \le 2\left(\max_i\sum_A x_A p_i(A)\right)\sum_A x_A\log |A|.
 \tag{8}
$$
To the law of $A$ add mass $\theta_S\ge0$ at the singleton family $\{U\setminus S\}$ for each $S$. Its interaction $C$ with $A$ is exactly $\log|A|-\log|\pi_S A|$, and the interaction of two singletons is zero. Writing $c_i=\sum_{S\ni i}\theta_S$, (8) gives
$$
 L-J/2\le\sum_S\theta_S f(S)+L\max_i(p_i-c_i) .
 \tag{9}
$$
In detail, the maximum load on the right of (8) is $\sum_S\theta_S+\max_i(p_i-c_i)$, and the contribution $\sum_S\theta_S L$ cancels after dividing by two.

Maximize $\sum_i w_i p_i$ subject to the first two constraints of (7) and nonnegativity. This is feasible by taking the mean entropy contributions from any fixed coordinate order. Conditional entropy contributions on $S$ sum to at most the entropy of the projection there. The program is bounded by the fixed total weight. Its dual minimizes $\sum_S\theta_S f(S)+Lz$ over $\theta_S\ge0$ and free $z$ with $c_i+z\ge p_i$. Thus (9) and finite linear programming duality prove (7).

In particular, a strict failure of (6) would give an ordinary counterexample by the construction above, even if $A$ itself has an abundant point. This follows by using a strict dual violation in (9), approximating by rational masses if necessary.

## 5. The local question with two stable families

Let $H$ be union-closed, contain the empty set and have nonempty support $U$. Let $W$ be a random nonempty union-closed family on $U$ stable under adjoining any member of $H$, and $W'$ an independent copy. Then the following assertion for all $H,W$ is also **equivalent to Frankl**.
$$
 \boxed{\quad
 p_i(H)+\mathbb E p_i(W)<1\ \ (i\in U)
 \quad\Longrightarrow\quad
 \mathbb E\log|W\vee W'|>\log|H| .
 \quad} \tag{10}
$$
In fact put $a=\log|H|$, $b=\mathbb E\log|W|$, and $\eta=1-\max_i(p_i(H)+\mathbb E p_i(W))$. Under Frankl, (1) applied to the equal mixture of $H$ and the law of $W$ gives
$$
 \mathbb E\log|W\vee W'|\ \ge\ a+2\eta(a+b).
$$
Indeed $H\vee W=W$ by stability and the empty member, and the mixture has mean log size $(a+b)/2$ and expected log product size $(a+2b+\mathbb E\log|W\vee W'|)/4$. Conversely in a strict counterexample, first include the empty member and then set $W=H$ equal to the counterexample. Its pair product equals itself, contradicting (10).

The [earlier local condition](transfer.md#1-a-local-question-sufficient-for-frankl) asks for $b>a$. Condition (10) shows exactly where a proof using the interaction of different stable families could suffice for Frankl even if the earlier approach stalls. We have not shown that $b>a$ follows from Frankl. In particular, one cannot replace union closure by stability alone in that earlier condition, as the [layer example](shadows.md#5-why-union-closure-matters-beyond-the-threshold) shows.

## 6. Scope and replay

The [block rising argument](rising.md) proves the weighted pair inequality for any pair in which one family consists of all unions of disjoint blocks. Thus (1) holds for arbitrary laws supported on families of this type, even with different partitions.

The [marker argument](markers.md) proves (1) for all laws of families generated by freely chosen sets with a private point apiece. A fixed row is allowed in each factor. The [pivotal-generator estimate](pivotal.md) permits all private points of a generator to contribute to the event that changing its bit changes the union.

The [one-chain](chain.md) and [two-chain](two-chains.md) arguments allow arbitrary chains in the same law as the private-point families.

The [sunflower proof](sunflowers.md) also allows a common core and at least 16 petals, with fixed weights for both sides of [every sunflower pair](sunflower-pairs.md).

The [five-point pair theorem](README.md) implies (1) for arbitrary laws on up to five points. Average that theorem and use independence to get $J\ge 2\sum_i\mathbb E w_i(A)(1-p_i)\ge2(1-p)L$. This argument also works when every pair in the support satisfies that theorem's weighted inequality. Its ten-point example disproves a particular choice of weights for a pointwise inequality. It does not disprove (1).

The equivalences above use no enumeration. The [small replay](check_ensemble.py) checks the subtuple inequality, the permuted product construction on explicit lists, and the projection calculation on small examples. It uses integer arithmetic. These tests check the proof's ingredients on those examples. They do not establish the unrestricted inequalities.

Run `python3 -IB check_ensemble.py | diff -u ensemble_checks.txt -` with Python 3.10 or later. The draft and software were prepared with AI assistance for independent review. No general proof of (1), (6) or (10), and no verified counterexample, has been obtained.
