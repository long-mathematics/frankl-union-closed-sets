# Interpolating several ranks on one union table

[Entropy application and strict example](union.md) · [Rational checker](check.py) · [Output](checked.txt) · [Research log](../../research/ongoing.md)

**Research draft for independent review, 13 December 2026.** We apply [Vrana and Zuiddam, *The asymptotic spectrum of tensors is connected*, §2](https://arxiv.org/pdf/2611.34664#page=12) to finite tables equipped with several filtrations of functions. For these objects **every** finite collection of spectral points satisfies the cover condition, with constant one. The spectrum is contractible. We give an explicit joint interpolation of the graded rank polynomials. This extends the count and single-configuration calculation of [Long, preliminary note, §6](../../research/weighted-projections-20261213/labelled-preliminary.txt).

A union table can retain both inputs, the output, and incidence information about any of them on the same index set. [The application](union.md) bounds the entropy of the independent union more tightly on an example than any single two-level rank test of the stated form. It gives no new uniform frequency constant. We make no priority claim for the general construction.

## 1. Objects, order and decomposition

Fix a field and a finite list of channels. A table $X$ consists of a finite index set $E$ and, for each channel $j$, a filtration of subspaces of the functions on $E$,
$$
  V_{j,0}\subseteq V_{j,1}\subseteq\cdots\subseteq \mathbb K^E .
$$
Each starts with a space containing the constants and eventually equals $\mathbb K^E$. For instance a column of labels on the indices gives the space of functions of that label at level zero and all functions at level one. One can also record spaces of evaluations of polynomials of increasing degree. We identify objects up to a common relabelling of the indices.

* The sum is disjoint union of indices and direct sum at every level.
* The product has indices $E\times E'$ and spaces $\sum_{a+b\le d}V_{j,a}\otimes V'_{j,b}$ at level $d$.
* Write $X\preceq Y$ when one injection of the indices of $X$ into those of $Y$ pulls the spaces of $Y$ back to spaces **containing** the corresponding spaces of $X$, at every level of every channel.

Thus on a label channel the selected labels of $Y$ must determine the labels of $X$. For a union table, the same injection has to work for both arms and the union. Restriction $X|_S$ uses the images of the spaces on $S\subseteq E$. One has $X|_S\preceq X$. If subsets cover $E$, then $X$ lies below the sum of their restrictions. Assign each index to one covering piece. Any function of the original level restricts to the required level in every piece, including when pieces overlap.

These operations form a commutative semiring with the empty and singleton tables as zero and one. Associativity of the product follows by summing over degrees of all factors, distributivity by splitting the index set, and compatibility of the order by taking sums and products of injections. The integer $n$ has all functions available at level zero on $n$ indices. The induced order on integers is the usual one. For every nonempty $X$,
$$
                         1\preceq X\preceq |E|.
$$
This proves the Archimedean condition. We use the term *spectral point* for an order-preserving homomorphism to the nonnegative reals taking one to one.

Take $\mathcal A$ to consist of the nonempty tables with a transitive permutation group preserving all the spaces. It contains the positive integers and is closed under products. In $X^n$ each empirical type is transitive by permutations of the factors. The type restrictions cover the power and lie below it, and there are at most $(n+1)^{|E|}$ types. This gives $\mathcal A$-decomposability in [Definition 2.1](https://arxiv.org/pdf/2611.34664#page=13).

## 2. The cover condition for the full spectrum

For any spectral point $f$, transitive table $A$ on $E$, and subset $S\subseteq E$, we claim
$$
             f(A|_S)\ge\frac{|S|}{|E|} f(A).                       \tag{1}
$$
It suffices to take $S$ nonempty. Write $d=|S|/|E|$. In $A^k$ a uniformly random translate of $S^k$ under the product of the transitive groups covers each index with probability $d^k$. With $\lceil d^{-k}(1+k\ln|E|)\rceil$ independent translates, the expected number missed is below one, so a cover exists. Each restriction is isomorphic to $(A|_S)^k$. The covering inequality of §1 and multiplicativity give (1) upon taking $k$th roots and passing to the limit.

Now suppose $A^n\preceq Y_1+\cdots+Y_l$. The injection partitions the indices of $A^n$ into subsets $S_i$ with $(A^n)|_{S_i}\preceq Y_i$. Indeed each pulled-back function witnessing containment on the whole table restricts to a witness on the chosen piece. Apply (1) with possibly different spectral points $f_i$ to get
$$
                \sum_{i=1}^l\frac{f_i(Y_i)}{f_i(A)^n}
                 \ge\sum_i\frac{|S_i|}{|E|^n}=1 .                  \tag{2}
$$
This proves the [cover property of Definition 2.7](https://arxiv.org/pdf/2611.34664#page=17) without any asymptotic loss.

By [Theorem 2.10 and Corollaries 2.12–2.13](https://arxiv.org/pdf/2611.34664#page=18), the spectrum is contractible and restriction to $\mathcal A$ identifies it with a compact log-convex set. For a finite list $f_j$ and weights $\theta_j>0$ summing to one there is a unique spectral point taking the values $\prod_j f_j(A)^{\theta_j}$ on $\mathcal A$. One can apply two-point interpolation repeatedly. Uniqueness also follows by taking powers and bounding the value between the largest type value and the sum of all type values.

## 3. Graded ranks

On a channel suppress $j$ and put
$$
 r_d(S)=\dim(V_d|_S),\quad r_{-1}=0,\qquad
 R_z(S)=\sum_{d\ge0} z^d(r_d(S)-r_{d-1}(S)),\qquad 0\le z\le1 .
$$
Use $0^0=1$. Write $R_z(X)$ for $R_z(E)$. At zero this gives the initial rank, and at one the count. Each $R_z$ is a spectral point. For $z<1$ it is a positive average $(1-z)\sum_{d\ge0}z^d r_d$, giving monotonicity. Additivity follows level by level. Choosing a basis adapted to each filtration gives a product basis whose degrees add, proving multiplicativity. In particular
$$
 R_z^{X Y}(S\times T)=R_z^X(S)R_z^Y(T) .                             \tag{3}
$$

The function $R_z$ on subsets is nondecreasing and submodular by the rank average, with $R_z(\varnothing)=0$. Put
$$
 P_z=\{x\ge0:\ x(S)\le R_z(S)\ \text{for every }S\subseteq E\}.
$$
For an order of the indices, taking successive rank increments along the initial segments gives a feasible vector by diminishing returns. For $a\ge0$, ordering by decreasing $a$ attains the support function
$$
        h_z(a)=\max_{x\in P_z} a\cdot x
              =\int_0^\infty R_z(\{i:a_i\ge t\})\,dt .              \tag{4}
$$
Indeed every upper level set of positive weight is saturated. A greedy increment is $z^{g_i}$ where $g_i$ is the first level at which index $i$ is independent of its predecessors. Equivalently this is the first level with a function nonzero at $i$ and zero on those predecessors.

The full-mass face $x(E)=R_z(E)$ is the convex hull of the greedy vectors. For an arbitrary linear objective on this face add a common constant to its coefficients to use (4). Every feasible vector can be increased coordinatewise to this face. Otherwise a maximal vector below full mass would have every index in a tight set, whose union would be tight by submodularity.

For any two tables and the same channel and parameter, we have
$$
 x\otimes y\in P_z^{X Y}\quad(x\in P_z^X,\ y\in P_z^Y),\qquad
 h_z^{X Y}(a\otimes b)=h_z^X(a)h_z^Y(b)\quad(a,b\ge0).               \tag{5}
$$
For feasibility it suffices to use greedy vectors by the preceding paragraph. In lexicographic product order, the product of two witnessing functions vanishes on every preceding pair, so the pivot degree is at most the sum. Equality holds everywhere, since the sums of $z$ to these degrees agree by multiplicativity for any $0<z<1$. This gives feasibility also at the endpoints. For the support identity integrate the rectangle constraints (3) over both levels in (4) and use products of maximizers for equality.

## 4. Joint interpolation

Choose one parameter $z_j$ per channel. The spectral point interpolating the $R_{j,z_j}$ with weights $\theta_j$ is
$$
 \boxed{\displaystyle
   \Phi_\theta(X)=
      \max_{x_j\in P_{j,z_j}}\ \sum_{i\in E}\prod_j x_{j,i}^{\theta_j}.}       \tag{6}
$$
Monotonicity follows by extending vectors by zero through the injection. Additivity holds since each feasible set separates over a direct sum. Normalization is immediate.

For multiplicativity first take all $z_j>0$. Choose maximizing full-mass vectors, whose coordinates are positive by the greedy description. Each maximizes the linear functional given by its own partial gradient, by first-order optimality. For two tables, the candidate product vectors are feasible by (5). The partial gradient for channel $j$ at this candidate is $1/\theta_j$ times the tensor product of the individual gradients. By (5) each candidate therefore maximizes its partial linear functional. Concavity of the weighted geometric mean gives global optimality. The value is the product of the two individual values. The case of zero parameters follows by continuity, since the full-mass faces are convex hulls of fixed finite lists of continuously varying vectors.

On a transitive table average each greedy vector over the symmetry group. The resulting constant vectors attain the Hölder upper bound $\prod_j R_{j,z_j}(X)^{\theta_j}$. Thus (6) is the unique interpolation of §2. For arbitrary tables it can be strictly below that geometric mean.

Equivalently, for nonempty $X$ one can write
$$
 \ln\Phi_\theta(X)=
 \max_{\pi}\left[ H(\pi)+\sum_j\theta_j
                 \max_{x_j\in P_{j,z_j}}\sum_i \pi_i\ln x_{j,i}\right],       \tag{7}
$$
with a **common** law $\pi$ on the indices. This follows by the Gibbs variational formula and interchange of maxima, ignoring zero probabilities. Positive feasible vectors exist even at $z_j=0$ by averaging over all orders. In particular the rank constraints apply to the same law that appears in a union entropy estimate.
