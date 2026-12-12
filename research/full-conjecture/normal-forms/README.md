# Minimal relations among absence indicators

[Ongoing research](../../ongoing.md) · [Tensor methods](../../../tensor/frankl_tensor_methods.md) · [Replay](check.cpp) · [Results](checked.txt)

Research draft for independent review · 12 December 2026

**Result.** There is a test for an abundant point using just the sets of variables on the leading sides of minimal squarefree monomial relations. A second test uses one additional distinguished variable per relation. They work at arbitrary ground size. The second test succeeds on every reduced labelled example through five points. On six points it can be inconclusive for a given order.

The starting observation is that the [unmarked multiplication tensor](../../../tensor/frankl_tensor_methods.md#21-the-ordinary-union-tensor-forgets-the-frequency-problem) loses the point frequencies under a change of basis. We instead keep the absence indicators as named elements of an algebra. In the resulting monomial basis the trace of multiplication by an indicator counts its fixed basis vectors. The amount by which this trace exceeds half the dimension has a simple counting formula. No results on asymptotic tensor spectra are needed.

## 1. Canonical representatives

Let $F$ be a finite union-closed family with nonempty union, including the empty member. Label its points $1,\ldots,n$ in any order. On a row $A$ define
$$
 x_i(A)=\mathbf1_{i\notin A},\qquad x_S=\prod_{i\in S}x_i.
$$
Then $x_Sx_T=x_{S\cup T}$. The largest row $M(S)$ avoiding $S$ exists by union closure, and $x_S(A)=\mathbf1_{A\subseteq M(S)}$. Every row $D$ is attained by taking $S$ to be its complement. Thus the distinct monomials form a basis of the space of functions on $F$ over any field, by triangularity in inclusion order. We use characteristic zero for traces.

Order subsets by the integer $\sum_{i\in S}2^{i-1}$. The largest differing letter decides, and the set containing it is larger. Write $N(S)$ for the least subset with the same monomial. Let
$$
 K=\{S:N(S)=S\},\qquad m=|K|=|F| .
$$
The collection $K$ is downward closed. Indeed, replacing a noncanonical $E\subseteq S$ by $N(E)$ strictly decreases $S$ and preserves its monomial. Here the replacement is exactly $(S\setminus E)\cup N(E)$. Even if new letters already appear outside $E$, the largest differing letter is still lost.

Let $\mathcal E$ be the inclusion-minimal nonmembers of $K$. They determine $K$ completely. For each $E\in\mathcal E$ the relation $x_E=x_{N(E)}$ has a distinguished letter
$$
 h(E)=\max(E\mathbin{\triangle}N(E))\in E .
$$
We call it the head. Repeatedly applying any available relation terminates at the unique canonical representative. Every rewrite removes its head and preserves all larger letters. The rules on squarefree sets incorporate $x_i^2=x_i$ automatically.

We can require every singleton to be canonical. If $N(\{i\})\ne\{i\}$ then the $i$ column of membership is the OR of the columns indexed by $N(\{i\})$, all smaller. Deleting it preserves distinct rows, unions and every other point frequency. Repeat until all singletons are canonical, retaining at least one point. Call these families reduced for the chosen order. Sections 2 and 4 do not require this reduction.

## 2. The trace and the head test

For $i$ let $d_i$ count the rows containing $i$. Define
$$
 \begin{aligned}
 b_i&=|\{B\in K:i\in B\}|,\\
 D_i&=|\{B\in K:i\notin B,\ B+i\notin K\}|=m-2b_i,\\
 w_i&=|\{B\in K:i\notin B,\ N(B+i)=B\}|.
 \end{aligned}
$$
Here $B+i=B\cup\{i\}$. The formula for $D_i$ pairs each canonical set containing $i$ with the set obtained by deleting $i$. Multiplication by $x_i$ takes a basis vector to the one indexed by $N(B+i)$. Its trace is $b_i+w_i$. In the row basis the trace is $m-d_i$. Consequently
$$
 \boxed{2d_i-m=D_i-2w_i.} \tag{1}
$$

**Head test.** We have $w_i>0$ if and only if $i=h(E)$ for some $E\in\mathcal E$. In particular a letter missing from the list of heads occurs in at least half the rows. The inequality is strict if the letter belongs to any minimal nonmember.

To prove necessity, take a reduction from $B+i$ to $B$ counted by $w_i$. No step can change any letter larger than $i$. The first such change would decrease the integer restricted to those letters, and later steps cannot increase it. A step must remove $i$, so that step has head $i$. Conversely if $h(E)=i$ then $T=N(E)$ is canonical and lacks $i$. Since $x_Tx_i=x_Ex_i=x_E=x_T$, it contributes to $w_i$. For the strict claim use $E\setminus\{i\}$ in $D_i$ when $E$ contains $i$.

Thus in a strict counterexample one can assign to each letter a distinct minimal nonmember containing it. This is necessary for **every** order. In particular the number of minimal relations must be at least $n$.

## 3. A test using only the leading sets

For every $j$ form a graph on the sets $E\in\mathcal E$ with $\min E=j$. Join distinct $E,F'$ when
$$
                 (E\cup F')\setminus\{j\}\ \in K . \tag{2}
$$
An empty or singleton graph passes the connectivity test.

**Theorem.** If the family is reduced and all these graphs are connected when nonempty, some point occurs in at least half the rows.

**Proof.** Suppose every letter is a head. Some relation has $h(E)>\min E$, since the highest letter is a head and cannot be the minimum of a nonsingleton containing it. Let $j$ be the smallest minimum of such a relation. A set $P$ with $h(P)=j$ must have $\min P=j$, by the choice of $j$. So both types, $h=j$ and $h>j$, occur in this graph.

There is no edge between the types. Suppose (2) holds with $h(E)=j$ and $h(F')>j$, and put $X=(E\cup F')\setminus\{j\}$. Reduce $X+j$ by $E$ first. The result consists of $X$ and possibly letters below $j$. Every further applicable rule must have minimum below $j$ since $X$ is canonical. Its head equals its minimum by the choice of $j$. Hence no later step changes $X$ or adds $j$.

Instead reduce $X+j$ by $F'$ first. This strictly decreases the integer on the letters above $j$, and no later rule increases it. The two reductions cannot have the same endpoint, a contradiction. Thus the graph is disconnected. The head test proves the theorem. $\square$

In particular a reduced counterexample needs **three distinct minimal nonmembers** $E,F',G$ with $G\subseteq(E\cup F')\setminus\{j\}$ for $j=\min E=\min F'$. By incomparability, $G$ meets both $E\setminus F'$ and $F'\setminus E$. Together with $j$ these give three letters with the three different two-out-of-three membership patterns.

* If the incidence matrix of the minimal nonmembers has no three-by-three submatrix with exactly two ones in each row and column, the test succeeds.
* If any two minimal nonmembers meet in at most one letter and every minimal nonmember has at least three letters, the test also succeeds. Otherwise $G$ above could have size at most two.

The incidence conditions here concern the minimal relations among absence indicators. The conclusion need not be a singleton row. For example take the empty set, all pairs on three points, and the full set. Then $K$ consists of the empty set, the three singletons and $\{1,2\}$. The minimal nonmembers are $\{1,3\}$ and $\{2,3\}$. The graphs pass and each point has frequency $3/5$, with no singleton row.

## 4. A simultaneous count on the boundary of $K$

For each $i$ list the sets
$$
 \mathcal D_i=\{R\notin K:i\in R,\ R\setminus\{i\}\in K\}.
$$
These are the $D_i$ choices in (1). A set $R$ contributes a **win** at $i$ if $N(R)=R\setminus\{i\}$. It can win at most once, because the normal form is unique.

Keep $R\in\mathcal D_i$ in a shorter list $\mathcal P_i$ only when **both** tests hold.

1. Every $E\in\mathcal E$ contained in $R$ has $h(E)\le i$.
2. Some $E\in\mathcal E$ with $h(E)=i$ satisfies $E\cap\{i+1,\ldots,n\}\subseteq R$.

Every win survives. Indeed we can start with any applicable rewrite, proving the first test because the final answer must agree above $i$. At the step removing $i$, all the letters above $i$ still agree with the input. This proves the second test. It need not be the first step, so the second test does not require the smaller letters of $E$ to be present initially.

**Boundary test.** If for any nonempty set $I$ of letters
$$
 \left|\bigcup_{i\in I}\mathcal P_i\right|
 < \sum_{i\in I}\left(\left\lfloor D_i/2\right\rfloor+1\right), \tag{3}
$$
then some point in $I$ occurs in at least half the family. Otherwise (1) would require the indicated number of distinct wins. Using the longer lists $\mathcal D_i$ also suffices. These are the ordinary capacity conditions for a bipartite matching with the indicated demands. No sufficiency for realizing a family is claimed.

For instance the first test alone says that a set containing a relation with large head cannot be spent on a smaller letter, even if it has a canonical facet there. This restriction on assignments uses the order of the variables. The single fixed order used in the replay suffices for all its examples.

### Dependence on the order

For the **first letter**, $\mathcal P_1$ is exact. A set in that list contains a minimal nonmember and all such nonmembers in it have head 1. A rule with this head simply deletes 1. The resulting set is already canonical by the definition of $\mathcal D_1$. Thus (3) for the singleton $\{1\}$ succeeds exactly when the first point is abundant. Trying all orders would therefore amount to testing the original conclusion.

For other letters a possible win need not be a real one. We can use one further bit per minimal relation, recording whether $N(E)=E\setminus\{h(E)\}$. If this fails, $E$ cannot be a win anywhere. We can also propagate exclusions downwards in $\mathcal D_i$. Indeed if $R$ wins at $i$ then every superset $R'$ in $\mathcal D_i$ wins there, by multiplying $x_R=x_{R\setminus\{i\}}$ by $x_{R'\setminus R}$. The right-hand index $R'\setminus\{i\}$ is canonical.

Here are two limits of these criteria. Use digit strings for generators and include all distinct unions, including the empty union. A surviving order means that no nonempty subset of letters satisfies (3).

| Generators | Rows | Degrees in the given order | Surviving orders out of 720 | After both refinements |
| --- | ---: | --- | ---: | ---: |
| 256, 345, 456, 26, 125, 34, 156, 346 | 19 | 8, 10, 9, 13, 14, 14 | 12 | 0 |
| 15, 45, 256, 456, 156, 36, 2356, 26 | 21 | 10, 10, 9, 10, 17, 17 | 54 | 30 |

In the displayed label order both survive the original test and the second survives both refinements. Both have abundant points. The [order checker](orders.py) compares the monomial values on the actual rows for all permutations. [Output](orders.txt).

## 5. Canonical omissions on fifteen points

For each row $A$ there is exactly one $B\in K$ with $M(B)=A$, in the largest-avoiding-row notation of Section 1. This $B$ is an inclusion-minimal witness of the kind used in the [sign determinant argument](../../../tensor/marked-omissions/). The witnesses chosen here have the extra property of forming a downset. Consequently their total size admits an upper bound using directional information. The bound applies to each common choice of letter order. Choosing a largest minimal witness independently for each row is a different optimization.

Suppose we are in the normalized fifteen-point minimum considered in that note, with $m=245$. Each point $i$ has at least five complete edges by the [directional bound](../projection/five-edges.md#assumptions-and-notation). In a pair $A,A+i$ of rows, every omission witness for $A$ must contain $i$, since it must distinguish the two rows. Thus $b_i\ge5$. We obtain
$$
 \boxed{\quad \sum_{B\in K}|B|\le900,\qquad
 \sum_i w_i\ge 15\cdot123-900=945 .\quad} \tag{4}
$$
The last inequality follows by summing $m-d_i=b_i+w_i$. In particular the union of the lists $\mathcal P_i$ must contain at least 945 distinct sets. This does not eliminate size 245.

Here is the complete recurrence used for the first inequality. For an arbitrary nonempty downset of size $m$ bound the total size by $U(1)=0$ and
$$
 U(m)=\max_{1\le r\le m/2}\big[U(m-r)+U(r)+r\big]\quad(m>1).
$$
Split at any used letter with $r$ occurrences, deleting that letter in the upper section. Both sections are downsets. The upper section lies inside the lower, so $r\le m/2$.

Now for $n$ used letters with every letter occurring at least $d$ times, split at a **least frequent** letter with $r\ge d$ occurrences. The lower section uses all $n-1$ remaining letters and each occurs there at least $\lceil r/2\rceil$ times, since it occurs at least $r$ times across both sections. Hence the recursive upper bound $V(n,m,d)$ is the maximum over $\max(1,d)\le r\le m/2$ of
$$
 L+U(r)+r,\qquad L=V(n-1,m-r,\lceil r/2\rceil).
$$
Omit any impossible lower section and any candidate with $L+U(r)<(n-1)r$. The latter fails the total frequency requirement on the remaining letters. Require $n+1\le m\le 2^n$ and use value zero at $n=0,m=1$. An empty maximum signals impossibility. The [integer calculation](ranks.py) gives $U(245)=953$, $V(15,245,1)=922$, $V(15,245,5)=900$.

## 6. Replay

The [C++20 check](check.cpp) enumerates labelled union-closed families containing the empty and full sets in descending order of row masks. Including a row requires that its unions with all previously chosen rows be present. This decides closure because those unions have already been considered. It uses the fixed bit order on each labelled ground. It checks the normal form, head and boundary assertions and counts the following cases.

| $n$ | Reduced | Connected graphs | Missing head | All heads | Left after (3) with $\mathcal D_i$, among all-head cases | Left with $\mathcal P_i$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 34 | 26 | 34 | 0 | 0 | 0 |
| 4 | 1,977 | 806 | 1,974 | 3 | 0 | 0 |
| 5 | 1,339,662 | 161,180 | 1,336,879 | 2,783 | 282 | 0 |

The extra column labelled “split” in [the transcript](checked.txt) counts reduced cases in which the first minimum with a larger head also has a relation headed by that minimum. The two types have no edge between them. The computation tests the argument on small instances. Its scope is the performance of these criteria, not a new ground-size bound for Frankl.

Run from this directory with assertions enabled and Python 3.10 or later.

~~~sh
out=$(mktemp -d)
g++ -std=c++20 -O3 check.cpp -o "$out/check"
"$out/check" | diff -u checked.txt -
python3 -IB ranks.py | diff -u ranks.txt -
python3 -IB orders.py | diff -u orders.txt -
~~~
