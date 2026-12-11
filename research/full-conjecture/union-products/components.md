# A large subfamily supported on small components

Research draft for independent review · 11 December 2026 · [Companion union product argument](README.md) · [Integer checks](component_checks.txt)

**Update.** The [component comparison](transfer.md) also forces at least five generators and an absence of private points for some generator in the same component.

**Theorem.** Let $\mathcal F$ be a finite union-closed family with nonempty union. Include the empty member, adjoining it first if necessary. For any set of points $V$ put
$$
 \mathcal A=\{X\in\mathcal F:X\subseteq V\},\qquad
 \mathcal B=\mathcal F\setminus\mathcal A .
$$
Suppose $|\mathcal A|\ge|\mathcal B|$. If the union-irreducible nonempty members of $\mathcal A$ have connected components on at most **six points each**, then $\mathcal F$ has an abundant point. Connectivity means that intersecting members are in the same component, taking the transitive closure. We count the points in their union. There is **no condition** on the components or size of $\mathcal B$.

In particular, in any strict counterexample and for **every** point $i$, the generators missing $i$ must have a component spanning at least seven points. Indeed take $V$ to be the complement of $\{i\}$. Also any selection of points disjoint from at least half the members gives the same conclusion for the generators missing all selected points. The result applies without projection minimality or a height bound.

## 1. Forcing a point using one member

Suppose the theorem fails. Then no member has size one or two. For a singleton, adjoining it injects the members omitting its point into those containing it. For a pair, the same argument injects those missing both into those containing both, so the two degrees sum to at least the family size.

Both parts are union-closed and $\mathcal A\vee\mathcal B\subseteq\mathcal B$, where $\vee$ takes all pairwise unions. The generators of $\mathcal A$ are exactly the generators of $\mathcal F$ contained in $V$. This follows since every proper subset of any member of $\mathcal A$ that occurs in $\mathcal F$ also belongs to $\mathcal A$. All members are unions of generators by induction on size.

Consequently $\mathcal A$ is a Cartesian product on the disjoint component supports, with no restriction on which local choices appear together. For a component on $U$ write $\mathcal H$ for its family of unions, including the empty union. Thus $\varnothing,U\in\mathcal H$ and $\mathcal H\subseteq\mathcal A$. Under a uniform draw from $\mathcal A$ the trace on $U$ is uniform on $\mathcal H$.

Let $S\in\mathcal H$ have size $s\ge3$. For nonempty $\mathcal B$ the mean of $|Y\cap S|$ over $Y\in\mathcal B$ is at least $c_s$, with
$$
 c_3=4/3,\qquad c_4=8/5,\qquad c_5=9/5,\qquad c_s=2\quad(s\ge6).
$$
In fact, conditional on any fixed exterior $Y\setminus S$, the distinct traces on $S$ form a uniform union-closed family containing $S$, by stability under adjoining $S$. If $t$ singleton traces occur, all their nonempty unions occur. Include the empty trace for a lower bound on the mean. When $t=s$ the mean is $s/2$. Otherwise, relative to two per trace, the $2^t$ subsets contribute a total deficit $(2-t/2)2^t$, and the full trace contributes a surplus $s-2$. All other traces have size at least two. Hence the mean is at least
$$
 2-\frac{((2-t/2)2^t-(s-2))_+}{2^t+1}.
$$
Checking $t=0,1,2,3$ suffices since the deficit is nonpositive for $t\ge4$. This gives the displayed constants.

It follows that every such $S$ must satisfy
$$
 \boxed{\quad \sum_{X\in\mathcal H}|X\cap S| < (s-c_s)|\mathcal H|.\quad} \tag{1}
$$
Otherwise the mean on $\mathcal A$ is at least $s-c_s\ge s/2$, and $\mathcal A$ has at least half the mass, giving mean at least $s/2$ overall. This also handles empty $\mathcal B$. In particular (1) tests a single member in one component of any size. Equivalently one can test the mean on $\mathcal A$ directly, without any factorization.

## 2. The local calculation

Up to six points a family $\mathcal H$ with the required bottom, top and minimum nonempty size, satisfying (1), must have a point in all its nonempty members, with just one exception up to labels. The exception consists of the empty set, two disjoint triples and their union. It splits into two components itself.

Here is the complete enumeration. Classify by the common-point test first, then by failure of (1) for some member, then by the exceptional form.

| Points | Families | Common point | Fails (1) | Two triples | Other |
|---:|---:|---:|---:|---:|---:|
| 3 | 1 | 1 | 0 | 0 | 0 |
| 4 | 16 | 15 | 1 | 0 | 0 |
| 5 | 4,945 | 1,511 | 3,434 | 0 | 0 |
| 6 | 271,993,251 | 1,418,456 | 270,574,785 | 10 | 0 |

The [verifier](components.cpp) starts with the full mask, treating the empty mask as implicit. For every remaining mask of size at least three in decreasing numerical order it can skip the mask, or include it provided that each union with a previously selected mask is already present. Every such union is larger than the mask being decided, so this visits every possible system exactly once. It maintains the degrees by integer increments and compares (1) after multiplying by 15. The [output](component_checks.txt) is reproducible with the commands below.

## 3. Many common points in different components

Thus in each actual component $U_j$ we have a point $i_j$ common to its nonempty members. Write $a_j=|\mathcal H_j|\ge2$ and $a=|\mathcal A|=\prod_j a_j$. A case with no component has $a=1$ and at most two rows overall, so already has an abundant point. Also if $\mathcal B$ is empty then $i_j$ has frequency $1-1/a_j\ge1/2$. Take $\mathcal B$ nonempty.

For a uniform $Y$ in $\mathcal B$, strict failure implies
$$
 \Pr(i_j\in Y)<1/a_j .
$$
Indeed, weighting $1-1/a_j$ at least as heavily as $1/a_j$ gives a mean at least half. Let $W_j$ be the number of choices of trace on $U_j$ with the actual exterior held fixed. The trace $U_j$ is always available, by adjoining $U_j\in\mathcal A$. Therefore
$$
 \mathbb E[1/W_j]\le \Pr(i_j\in Y)<1/a_j,\qquad
 H(Y\cap U_j\mid Y\setminus U_j)=\mathbb E\ln W_j>\ln a_j .
$$
The last inequality uses Jensen on $-\ln$. The sum of these conditional entropies is at most $H(Y)$, by reading the disjoint blocks in order and conditioning on all other blocks instead of only those already read. Thus $\ln|\mathcal B|>\ln a$, a contradiction.

The proof gives a size-independent variant. For each component it is enough that either a common point exists or some member fails (1). No bound on the number of components is needed. In a strict counterexample some component must violate both alternatives.

## Reproduction

~~~sh
g++ -std=c++20 -O3 -march=native components.cpp -o /tmp/frankl-components
/tmp/frankl-components | diff -u component_checks.txt -
~~~

The only computer-assisted step is the six-point classification. The proof and program were prepared with AI assistance and require independent review.
