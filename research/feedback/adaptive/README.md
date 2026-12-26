# Allocations that depend on the source row

[Previous test](../links/) · [Linear systems](../../../generators/completeness/) · [Checker](check.py) · [Exact replay](checked.txt) · [Research log](../../ongoing.md)

**Research draft for independent review, 23 December 2026.** An omission of a point can use different prescribed sets depending on which of its neighbours are present. This gives a stronger sufficient criterion for Frankl-completeness (FC) and hence necessary conditions on any counterexample. It also gives the following exact result.

**Theorem.** Fix $k\ge2$. Take a finite nonempty system of $(k+1)$-point blocks, any two meeting in at most one point. Prescribe all $k$-subsets of each block. If every point is in exactly $d$ blocks, the prescribed sets are FC if and only if
$$
                 d\ge a_k:=\frac{2^k-k-1}{k(k-1)} .                 \tag{1}
$$
Sufficiency needs only minimum block degree at least $a_k$. The intersections among the prescribed sets themselves can have size $k-1$.

FC means that in **every** finite union-closed extension, including those with exterior points, a point of the prescribed support occurs in at least half the rows. The converse in (1) concerns only that support. Frankl's unrestricted conjecture remains open.

| Prescribed size $k$ | Exact minimum regular block degree | Necessary degree for the previous local test |
|---:|---:|---:|
| 4 | 1 | 2 |
| 5 | 2 | 3 |
| 6 | 2 | 4 |
| 8 | 5 | 11 |
| 10 | 12 | 32 |
| 12 | 31 | 101 |

## 1. A local linear program

Let $G$ be any finite nonempty collection of sets of size at least two, on its union $V$. Write $P_v=\{e\setminus\{v\}: v\in e\in G\}$ and $N_v=\bigcup P_v$. Choose weights $w_v\ge0$ with $\sum_v w_v=1$, or allow any common positive scaling. Write $w(S)=\sum_{v\in S}w_v$.

A source trace $X\subseteq N_v$ is eligible if it contains no $p\in P_v$. For every eligible $X$ choose nonnegative $a(v,X,p)$, $p\in P_v$, of sum $w_v$. Use zero for every entry at an ineligible trace. For a destination trace $T\subseteq N_v$ put
$$
 R_v(T)=T\cap\bigcap_{p\in P_v:\ p\subseteq T}p,\qquad
 c_T(D)=\sum_{p\in P_v:\ D\subseteq p}a(v,T\setminus D,p).
$$
Use $R_v(T)=T$ when the intersection has no index. The point $v$ in $c_T$ is implicit. Require for every $A\subseteq S\subseteq R_v(T)$, $S\ne\varnothing$,
$$
 \boxed{\quad
 \sum_{\varnothing\ne D\subseteq S:\ A\subseteq D}c_T(D)
 \ \le\ B_w(S,A):=
 \begin{cases}
 w(S)& A=\varnothing,\\
 w(A)/|A|+w(S\setminus A)/(|A|+1)& A\ne\varnothing .
 \end{cases}\quad}                                                   \tag{2}
$$

**Claim.** Feasibility implies that on any union-closed $B\subseteq 2^V$ stable under adjoining the sets of $G$, for any nonnegative masses $\mu$ increasing under inclusion,
$$
                  \sum_{Y\in B}\mu(Y)\big(2w(Y)-w(V)\big)\ge0.        \tag{3}
$$
Apply this to each trace outside $V$ in any extension. Positive total weight gives FC. All sums here are finite. The number of tests at $v$ depends only on $|N_v|$.

### Proof

Pair rows differing only at $v$. Each pair contributes a nonnegative amount for that point. A remaining omission at a row $Z$ has $Z\cup\{v\}\notin B$. Its trace $X=Z\cap N_v$ must be eligible, since adding a prescribed set with petal contained in $X$ would complete the pair. For each $p\in P_v$ send $\mu(Z)a(v,X,p)$ to one inclusion-minimal $Y\in B$ between $Z\cup\{v\}$ and $Z\cup\{v\}\cup p$, inclusive. Stability gives existence. Write $D=Y\setminus(Z\cup\{v\})$, a nonempty subset of $p$.

Use the [preorder argument](../links/#2-proof) at $Y$. On $Y$ let $i\preceq j$ mean that each member of $B\cup G$ inside $Y$ containing $i$ also contains $j$. The difference $\{v\}\cup D$ is downward closed since $Z\in B$. Its least class is the class $L$ of $v$. Indeed a witness against $v\preceq j$ for any missing $j$ could be adjoined to $Z$ to obtain a smaller destination. In particular $L$ is minimal in the whole preorder. Let $R$ consist of points with $L$ as their only minimal predecessor class. Then
$$
                        L\subseteq\{v\}\cup D\subseteq R .
$$
The $R$ for different such classes are disjoint. Every point of $R$ except possibly $v$ when $L=\{v\}$ is unpaired at $Y$, because its removal would leave a distinct point forcing it.

For each sending $v\in L$ use $T=Y\cap N_v$, $S=R\cap N_v$ and $A=L\setminus\{v\}$. Then $A\subseteq D\subseteq S$. Each petal inside $T$ makes a prescribed row through $v$ inside $Y$, so $S\subseteq R_v(T)$. For a given $D$ the whole source $Z$ is fixed, with trace $T\setminus D$. Its total contribution for $v$ is at most $\mu(Y)c_T(D)$. This explains why the source index in (2) changes within a single constraint.

If $L=\{v\}$, (2) costs at most $\mu(Y)w(R\setminus\{v\})$. Otherwise put $b=|L|$. For each $v\in L$ the cost in units of $\mu(Y)$ is bounded by
$$
              \frac{w(L\setminus\{v\})}{b-1}+\frac{w(R\setminus L)}b .
$$
This bound also holds for points sending nothing. Summing gives $w(R)$, exactly the available weight. This pays all unpaired omissions and proves (3). As before, if the empty trace is absent, all minimal rows retain their full positive contributions.

### A useful simplification

Suppose $c_T$ on the nonempty subsets of $R_v(T)$ has a nonnegative, inclusion-decreasing upper bound $f_T$. It suffices to check
$$
                 \sum_{\varnothing\ne D\subseteq S} f_T(D)\le w(S)  \tag{4}
$$
for every such $S$. Indeed for $a=|A|>0$ group the subsets of $S$ by their part outside $A$. Each nonempty outside part gives $2^a$ terms at least the term with all of $A$. The empty outside part gives $2^a-1$ such terms. Hence $2^a$ times the left side of (2) is at most $w(S)+f_T(A)$. Singleton tests give $f_T(A)\le w(A)/a$. Use $2^a\ge a+1$.

This includes the [previous criterion](../links/#1-the-test). Take the same masses at every eligible source and majorize $c_T(D)$ by the sum of masses on petals containing $D$. Then (4) is exactly the old subset inequality on $S$. Such $S$ is allowed there because any petal properly inside $S$ would already have to contain $S$.

## 2. A necessary alternative for a counterexample

For each tested quadruple $(v,T,S,A)$ put a nonnegative price $q_{vTSA}$. Let $b_j$ be the coefficient of $w_j$ in $\sum_{v,T,S,A}q_{vTSA}B_w(S,A)$. Let $d(v,X,p)$ be the coefficient of $a(v,X,p)$ in the same weighted sum of left sides. The system (2) with positive total weight is infeasible precisely when prices exist with
$$
               \sum_{X\text{ eligible at }v}\min_{p\in P_v}d(v,X,p)>b_v
                       \qquad(v\in V).                              \tag{5}
$$
Indeed the normalized choices before (2) form a compact convex polytope. If its vector of left sides minus right sides avoids the nonpositive orthant, strict separation gives nonnegative prices with strictly positive minimum. At each $v$ the cheapest choice can be made independently at every eligible $X$. Minimizing over the weight simplex then gives (5), and conversely.

In any strict counterexample this holds for the collection of **all** nonempty rows, and separately for any nonempty subcollection. Singletons and pairs already force abundance. The minimum in (5) is inside the sum, so an obstruction has to survive independent decisions at different source traces. The existence of prices for a configuration does not imply non-completeness.

## 3. Forcing all facets of a block

Fix a block $B$ of size $k+1$ through $v$, and put $U=B\setminus\{v\}$. The available petals from the block are $U\setminus\{j\}$ for $j\in U$. At an eligible source missing the set $M=U\setminus X$, choose the omitted $j$ uniformly from $M$. Eligibility gives $|M|\ge2$. We estimate the charge per unit of mass assigned to this block.

At a destination set $c=|U\setminus T|$. If $c=0$, every block petal is contained in $T$ and $R_v(T)\cap U=\varnothing$, so the block cannot contribute. Otherwise a contribution needs $\varnothing\ne D\subseteq U$. The missing set at the source is $(U\setminus T)\cup D$. The chosen $j$ must lie outside $D$ and hence in $U\setminus T$. Thus the cost is bounded by
$$
                        f_T(D)=\frac{c}{c+|D|}
                      \quad(\varnothing\ne D\subseteq U),           \tag{6}
$$
zero elsewhere. Ineligibility can only decrease it. This is an inclusion-decreasing bound. Put $s=|S\cap U|$, so $c\le k-s$. We claim
$$
 \sum_{d=1}^s\binom sd\frac{c}{c+d}\ \le\ s\,a_k .                    \tag{7}
$$

For $s>0$ first take $k=s+c$. For $c=1$ the sum is $(2^{s+1}-s-2)/(s+1)=s a_{s+1}$. For $c=2$ it is $s(2^{s+2}-s-3)/((s+1)(s+2))=s a_{s+2}$. To check these formulas integrate $ct^{c-1}((1+t)^s-1)$ from zero to one. For $c\ge2$, increasing $c$ by one multiplies each summand by
$$
 1+\frac{d}{c(c+1+d)}\le 1+\frac{s}{2(k+1)}\le\frac{3k}{2(k+1)} .
$$
But
$$
 \frac{a_{k+1}}{a_k}=
 \frac{k-1}{k+1}\frac{2^{k+1}-k-2}{2^k-k-1}
 >\frac{2(k-1)}{k+1}\ge\frac{3k}{2(k+1)}
$$
for $k\ge4$, and the required ratio at $k=3$ is $11/8>9/8$. This proves (7) by induction, and monotonicity in $c$ handles $c<k-s$. At $s=0$ the sum is zero.

**General packing rule.** Blocks can have different sizes and arbitrary intersections. For each $v\in B$ assign a nonnegative mass $\lambda_{vB}$ to its block, writing $w_v=\sum_{B\ni v}\lambda_{vB}$. Positive total weight and
$$
                \sum_{B\supseteq\{v,j\}}a_{|B|-1}\lambda_{vB}\le w_j
                              \qquad(v\ne j)                       \tag{8}
$$
suffice for FC. Indeed combine the choices, adding masses on coincident petals. Sum (7) with these multipliers and then sum (8) over $j\in S$ to obtain (4). In particular, for the blocks of (1) take $w_v=1$ and divide it equally among incident blocks. Each pair lies in at most one block, proving sufficiency.

More generally, at any $v$ this block can be used whenever all its facets **through $v$** are present. Other source-independent or adaptive choices can be added within the remaining budgets.

## 4. Sharpness and separation

**Non-completeness below (1).** Use the [deleted-cube tests and tagging argument for linear systems](../../../generators/completeness/linear-frankl-completeness.tex), grouping the overlapping facets at a point. For each centre $v$, keep all subsets of $V$ omitting $v$. Keep a subset containing $v$ exactly when it contains some prescribed set through $v$. This test is union-closed and contains the prescribed configuration.

The deleted rows contain $v$ and have at most $k-2$ points on each of the $d$ disjoint groups $B\setminus\{v\}$. The other coordinates are free. There are $b=2^k-k-1$ choices per group, so the number $D$ deleted is independent of $v$. In one group, omissions of each point exceed occurrences by $k-1$ over those $b$ choices. Indeed all $2^{k-1}$ omissions except the one with the other $k-1$ points present remain, and $k$ occurrences are discarded. Thus the test balance is $-D$ at $v$, $(k-1)D/b$ at each group point, and zero otherwise. Sum over the centres. Each point belongs to exactly $dk$ such groups, giving balance
$$
                         D(d/a_k-1)
$$
at every point. This is strictly negative below (1).

For completeness repeat this list enough times to retain negative balances after adding the union closure of $G$ with the empty set. Use at least two list entries. Give each entry its own new point. Keep the closure untagged, attach all new points except its own to each entry's rows and include the whole cube on $V$ tagged with all new points. The tests absorb unions with the closure. Different incomplete tags unite to the full tag, which adds zero balance. This is the required extension.

**Cost of the earlier test.** At $v$ and each incident block use its $k$ petals in turn as the tested set in [the old inequality](../links/#1-the-test). All are allowed by uniformity. For an assigned mass through this block, the sum of its coefficients over those tests is
$$
     (2^{k-1}-1)+(k-1)(2^{k-2}-1)=(k+1)2^{k-2}-k .
$$
The summed right side for that block is $(k-1)w(B\setminus\{v\})$. Sum over all $v,B$ and divide by the total point weight. The old criterion therefore requires
$$
                     d\ge\frac{(k+1)2^{k-2}-k}{k(k-1)} .
$$
The ratio to (1) grows as $k/4$. Regular examples exist at every positive integral degree. Take a prime $p>\max(k,d)$ and points $(x,y)$ with $x\in\{0,\ldots,k\}$ and $y$ in the field of order $p$. Use all graphs $y=ax+b$ on these columns for $d$ distinct slopes and every intercept. Different graphs agree in at most one column, and each point lies on one graph of each slope.

**A configuration outside the block construction.** Prescribe
$$
                   1356,\ 2346,\ 1234,\ 1245,\ 1235,\ 1236
$$
on six points. No five-point set carries all its four-subsets. The [certificate](six.json) proves (2) with weights $(76,76,76,60,60,60)$. Positive prices for the [earlier alternative](../links/#3-further-consequences) have minimum gap 96, ruling out every possible vector of old allocations. Thus the gain also occurs without a complete block.

## 5. Verification

Run with Python 3.10 or later, standard library and assertions enabled.

~~~sh
python3 -IB check.py | diff -u checked.txt -
python3 -IB direct.py | diff -u direct.txt -
~~~

The entries in [six.json](six.json) use digit strings for subsets. Each choice is a point, a source trace, a petal and a mass. Omitted choices have mass zero. Each price is a point, a subset and a multiplier. The assignments were found using SciPy and HiGHS, then scaled to integers and trimmed to the required source sums. The [checker](check.py) verifies the 135 sums, all 2,742 nonempty-set budget tests, and the old strict dual inequalities. It verifies the scalar estimate (7) with rational arithmetic through $k=80$ and counts the deleted patterns directly in four cases. These are checks of the formulas. The symbolic proof for arbitrary $k$ and the local criterion require independent review.

A [separate exhaustive check](direct.py) uses just the six prescribed rows and the six weights. Every nonempty stable test contains the top. Branch on the presence or absence of a row. At each inclusion close under unions and adjunction of prescribed sets, abandoning a branch that forces an excluded row. Stop when even including all remaining negative terms without any positive terms gives nonnegative balance. The [direct replay](direct.txt) proves the sign for this example independently of the allocation rule.
