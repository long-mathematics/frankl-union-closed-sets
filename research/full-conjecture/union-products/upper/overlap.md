# A sharper weighting from the overlaps of upper subfamilies

Research draft · 12 December 2026 · [Size criterion](README.md) · [Exact checks](overlap.txt)

Keep the definitions from the [size criterion](README.md). We can distinguish upper subfamilies of the same size and still use a convex quadratic problem. The new quadratic form is strictly positive definite. In particular, **at most one nontrivial upper subfamily can be tight at half** under the resulting common weighting, even among subfamilies of a single size.

## 1. A matrix between the intersection and the smaller size

For nonempty upper subfamilies $A,B$ of $F$, their product is exactly $A\cap B$. Inclusion in the intersection uses upperness, and every common row is its own union with itself. Set $a_A=\ln|A|$ and
$$
 K(A,B)=\ln\frac{|A||B|}{|A\cup B|}.
$$
Here $\cup$ is ordinary union of the two collections of rows. We have
$$
 \ln|A\vee B|\le K(A,B)\le\min(a_A,a_B).
$$
Indeed $|A||B|-|A\cap B||A\cup B|=|A\setminus B||B\setminus A|$. Both inequalities are strict when neither family contains the other.

**Gram representation.** Write $m=|F|$, let $V$ be the top row, and take a coordinate for each nonempty $T\subseteq F\setminus\{V\}$. With $k=|T|$, put
$$
 \lambda_T=\int_0^1\frac{(1-u)^k u^{m-1-k}}{-\ln u}\,du,\qquad
 e_A(T)=\sqrt{\lambda_T}\,{\bf1}_{T\cap A\ne\varnothing}.
$$
These weights are finite and positive. If each row other than the top enters a random set independently with probability $1-u$, the chance of hitting $A$ is $1-u^{|A|-1}$. Therefore
$$
 \|e_A\|^2=\int_0^1\frac{1-u^{|A|-1}}{-\ln u}\,du=\ln|A|.
$$
The last identity follows by integrating $u^t$ first in $t$ from zero to $|A|-1$, then in $u$. Inclusion-exclusion for the two hits gives $\langle e_A,e_B\rangle=K(A,B)$.

These vectors are linearly independent on all upper families with at least two rows. In a relation, the coordinate for the entire set of non-top rows makes the sum of the coefficients zero. Hence for each proper subset $D$ of the non-top rows, testing its complement gives zero sum over $A$ with $A\setminus\{V\}\subseteq D$. This holds for the full subset as well. Induction by size now gives every coefficient zero.

## 2. Equivalence and quantitative separation

**Theorem.** Frankl is equivalent to the existence, for every $F$ as above, of a probability vector $w$ on its points and a vector $h$ in the convex hull of the $e_A/a_A$ for nontrivial upper $A$, such that
$$
 \boxed{\quad \sum_i w_i p_i(A)\ge
          \tfrac12+\tfrac{a_A}2\|h-e_A/a_A\|^2
               \qquad(A\text{ upper},\ |A|\ge2).\quad}
$$
Under Frankl, for $y_A\ge0$ normalized by $\sum_A a_A y_A=1$, the [averaged product inequality](../equivalence.md) and Section 1 give
$$
              \tfrac12 y^\top K y\ge \min_i\sum_A y_A q_i(A).
$$
Minimize the difference. Strict convexity gives a unique minimizer. The [first-order argument](README.md#1-the-quadratic-problem) uses only the Gram entries and the identity $\|e_A\|^2=a_A$, so it gives the asserted $w$ and $h=\sum_A y_A e_A$ with these new vectors. Conversely take $A=F$. The quadratic inequality also implies the one based on sizes, since the masses are nonnegative.

For the **same** $w$ the weighted frequencies $p_w(A)$ obey
$$
 p_w(A)+p_w(B)\ge1+
 \frac{\ln(|A\cup B|/\sqrt{|A||B|})}{a_A+a_B}.
$$
To see this, minimize the sum of the two squared-distance terms over $h$, at $(e_A+e_B)/(a_A+a_B)$. The resulting extra term is $(a_A+a_B-2K(A,B))/(2(a_A+a_B))$. It is strictly positive whenever $A\ne B$. For instance the two upper subfamilies of size two in the square have $K=\ln(4/3)$ while the size-only entry is $\ln 2$.

The special choice $h=e_F/a_F$ still gives exactly the [constant profile](README.md#2-the-constant-profile-and-a-construction-rule), since $K(F,A)=a_A$. The sharper comparison concerns the other choices. It leaves the general conjecture open.

## Verification

Run `python3 -IB overlap.py | diff -u overlap.txt -` in this directory. The [checker](overlap.py) expands the binomial in the integral and checks positive weights and squared norms by integer powers through 16 rows. It tests the intersection identity and both comparisons on 1,141,712 unordered pairs with repetition in four-point families containing the empty row. It finds 449,599 incomparable pairs, of which 118,173 have equal size. [Replay](overlap.txt) The general proof and software were prepared with AI assistance for independent review.
