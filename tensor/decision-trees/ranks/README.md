# Sharp counts of members of size at most a threshold

[Omission witnesses](../) · [Canonical representatives](../../../research/full-conjecture/normal-forms/) · [Integer replay](check.cpp) · [Output](checked.txt) · [Research log](../../../research/ongoing.md)

**Research draft for independent review, 13 December 2026.** Among union-closed families with a fixed number of members, one family maximizes the number of members of size at most $t$ **simultaneously for every $t$**. The same statement holds with prescribed size of the union, or with prescribed size of the union and distinct incidence columns. The three maximizing families are the extremizers of [Balla, Bollobás and Eccles, Theorems 3, 12 and 13](https://www.igorballa.com/nov-30-UC.pdf) for the minimum **total** size. Here we compare the sorted lists of sizes entry by entry.

For example, at $m=13$ the unrestricted extremizer has sizes

$$
 0,1,1,1,2,2,2,2,3,3,3,3,4.
$$

In every union-closed family with 13 members the ninth smallest member has size at least three. The proofs use the skew two families theorem, downsets of omission witnesses and the Kruskal–Katona theorem. There is no frequency assumption. The bounds apply in every occupied fibre after erasing its fixed coordinates.

## 1. Three sharp bounds

Let $F$ be union-closed, $m=|F|\ge1$, $n=|\bigcup F|$, and let $N_t(F)$ count the members of size at most $t$ for an integer $t\ge0$. Write $\nu(j)$ for the number of ones in the binary expansion of $j$. Put $k=k(m)=\lceil\log_2 m\rceil$ and

$$
 B_t(m)=\binom{k}{t}+\#\{0\le j<m:\nu(j)>k-t\},\qquad B_t(0)=0.
 \tag{1}
$$

We use zero for binomial coefficients outside their range.

* **Unrestricted.** $N_t(F)\le B_t(m)$.
* **Prescribed union size $n$.** For $m\le2^{n-1}$ and $t<n$ the bound improves to $N_t(F)\le B_t(m-1)$. Otherwise use the unrestricted bound.
* **Prescribed union size $n$ and separating.** Suppose $n\ge1$ and no two of the $n$ points belong to exactly the same members. Then $m\ge n$. If $m=n$, the bound is $\min(t,n)$. Otherwise take the largest $1\le L\le m$ with $L-k(L)=m-n$, and put $e=k(L)$. Then
$$
 N_t(F)\le B_t(L)+\max(0,\min(t,n)-e).
 \tag{2}
$$

These bounds are all attained at all thresholds at once. Thus they minimize the sum of any increasing function of the sizes, and maximize the sum of any decreasing function. The latter include $\sum_{A\in F}z^{|A|}$ for $0<z<1$. This conclusion follows by sorting the sizes, or by summation by parts.

### The examples

For $m=1$ take $E_1=\{\varnothing\}$, and use $E_0=\varnothing$ by convention. For $m\ge2$ put $\ell=m-2^{k-1}$. Identify a subset of $[s]$ with its binary integer, point $i$ having value $2^{i-1}$. Write $I(u)$ for the first $u$ subsets in integer order, starting at zero. This is colex order. Define

$$
 E_m=2^{[k-1]}\ \cup\
 \{[k]\setminus R:R\in I(\ell)\}.
$$

The second part consists of $\ell$ sets containing $k$ and is closed under taking supersets in $[k]$. Hence $E_m$ is union-closed. Its count is

$$
 \sum_{i=0}^t\binom{k-1}i+
    \#\{0\le j<\ell:\nu(j)\ge k-t\}
    =B_t(m).                                                    \tag{3}
$$

For the equality split (1) at $2^{k-1}$ and use binomial symmetry. The families are nested in $m$, and the member added at $m\ge2$ has size $1+\nu(2^k-m)$.

When $m\le2^{n-1}$, take $E_{m-1}$ and adjoin $[n]$. For (2), $L$ exists because $u-k(u)$ starts at one, has increments zero or one, and reaches at least $m-n$ by $u=m$. Take $E_L$ and the successive prefixes $[e+1],\ldots,[n]$. This separates points because $E_L$ contains all prefixes through $[e]$. For $m=n$ take just $[1],\ldots,[n]$.

## 2. A joint bound for rows and their omission witnesses

An omission witness $R_A$ for $A\in F$ is disjoint from $A$ and satisfies

$$
 B\in F,\quad B\cap R_A=\varnothing\quad\Longrightarrow\quad B\subseteq A .
$$

For **any** choices of witnesses and any integers $a,b\ge0$,

$$
 \boxed{\#\{A\in F: |A|\le a,\ |R_A|\le b\}\le\binom{a+b}a.}       \tag{4}
$$

In particular witnesses can be chosen shortest for each row separately.

Order the indicated pairs by decreasing row size, breaking ties arbitrarily. Every earlier row meets each later witness. This gives (4) by [Frankl's skew two families theorem](https://doi.org/10.1016/S0195-6698(82)80025-5). Here is the linear algebra argument. Pad each side to its size limit with private new points. Assign vectors on the moment curve $(1,x,\ldots,x^{a+b-1})$ in dimension $a+b$ to the points using distinct real parameters. Every $a+b$ distinct vectors are independent. The matrix of determinants of the $a$ vectors of row $i$ followed by the $b$ vectors of witness $j$ is triangular with nonzero diagonal. Expanding along the first $a$ columns expresses the matrix as a sum of $\binom{a+b}a$ matrices of rank at most one. This proves the bound, with a zero size limit immediate from the intersection condition.

For a useful simultaneous choice let $M(R)$ be the largest member avoiding $R$ whenever one exists. It is the union of all such members. Choose the least integer $R_A$ for which $M(R_A)=A$. The choice exists by using the complement of $A$. The collection $K=\{R_A:A\in F\}$ is a downset of size $m$. Indeed, if $S\subseteq R_A$ can be replaced by a smaller $S'$ with $M(S')=M(S)$, the sets of rows avoiding $S$ and $S'$ coincide. Replacing $S$ by $S'$ in $R_A$ would give a smaller witness of the same row. See the [canonical representatives](../../../research/full-conjecture/normal-forms/#1-canonical-representatives) for the algebraic interpretation.

## 3. A comparison for downsets

On an $n$-point ground take only the levels of sizes at least $h$. Let $D$ be downward closed within these levels. Among such families of a given size, the initial segment $I$ of colex **restricted to these levels** has at least as many sets of size greater than $b$ as $D$ does, for every $b$. We use $h=0$ and $h=2$.

It suffices to consider $h\le b<n$. We recall the two consequences of the [Kruskal–Katona theorem](https://kam.mff.cuni.cz/~tyomkyn/teaching/EC_2025/EC_Lecture3.pdf) that we need. At fixed count in level $b$, the initial segment in that level minimizes every lower shadow. It also maximizes, for each $j>b$, the number of $j$-sets having all their $b$-subsets in the level. Indeed the $b$-shadow of the same number of initial $j$-sets is no larger and is initial.

If $b=0$, two nonempty downsets each contain the empty set and the claim follows. Otherwise group the integers of size at least $b$ by their largest $b$ points. The block for a $b$-set $W$ runs consecutively from $W$ through the integer $W+2^{\min W-1}-1$. The blocks occur in the order of the $b$-sets. Between blocks there may be smaller sets. Every set of size less than $b$ preceding $W$ can be extended to a $b$-set no later than $W$ by adding the smallest missing points. Indeed compare at the highest differing bit. Fill below it if possible, and otherwise $W$ must use that bit and all bits below it.

Write $c$ for the number of $b$-sets of $I$. If $c=0$ there are no larger sets in $I$, and $D$ cannot contain any either. Indeed reaching the first $b$-set requires all its subsets of sizes at least $h$, exactly the smaller sets preceding it in the restricted order.

* If $D$ has fewer than $c$ sets of size $b$, its counts on larger levels are bounded by the complete blocks of the first $c-1$ sets, by the second consequence above. These blocks lie in $I$.
* If $D$ has more than $c$, its counts on levels $h$ through $b$ are at least those in the shadows of the first $c+1$ sets of size $b$, including the sets themselves. They cover every member of $I$ of size at most $b$ by the extension observation. Subtract from the total.
* For exactly $c$, if $I$ contains the whole $c$-th block, use the first argument with $c$ complete blocks. If it ends within that block, use the second argument with the shadows of the first $c$ sets. There are no intermediate smaller sets inside the block.

This proves the comparison. The empty segment is immediate.

## 4. The unrestricted bound and the equality condition we need

If $t<k$, apply (4) with $a=t$ and $b=k-t$. Count the remaining witnesses using §3 on $K$ with $h=0$. This gives

$$
 N_t(F)\le\binom{k}t+\#\{R\in K:|R|>k-t\}\le B_t(m).
$$

For $t\ge k$ the bound is simply $m$. This proves the first assertion.

Suppose now that the union has exactly $k$ points and equality holds at $t<k$. For every $t$-subset $Y$ there is a largest row $D(Y)$ contained in $Y$, and **all these rows are distinct**. In fact, the rows counted by (4) number exactly $\binom{k}t$. Each interval $[A,[k]\setminus R_A]$ of such a row contains at least one $t$-set. The intervals are disjoint since $A$ is the largest row contained in any set in its interval. They therefore cover the level, once per row.

## 5. The separating bound

Order points by nondecreasing frequency and let $A_i$ be the union of all rows missing point $i$, when such a row exists. Each later point occurs in $A_i$ by separation and the degree order. These rows are distinct, and the top is different from all of them. Only the last point could occur everywhere. Thus $m\ge n$. For $0\le t<n$ at least $n-t$ rows have size greater than $t$, using the top and $A_1,\ldots,A_{n-t-1}$. This gives the bound for $m=n$, and (2) for $t\ge e$.

Suppose first that the empty row is present. For choosing witnesses only, number the points in **nonincreasing** frequency order, so higher frequencies are assigned smaller binary place values. Every singleton is canonical. If it could be replaced by a smaller set of indices, its incidence column would be the Boolean OR of their columns. Each would have to be a subcolumn of at least the same frequency, contrary to separation. The empty replacement is excluded by occurrence.

The first two levels of $K$ now use $1+n$ slots. The remaining $m-n-1=L-e-1$ slots form a downset relative to levels of size at least two. The first that many sets in restricted colex are precisely the nonsingletons of $I(L)$, since $I(L)$ uses exactly $e$ singletons. Apply §3 with $h=2$. At $t<e$ we obtain

$$
 N_t(F)\le\binom{e}t+\#\{R\in K:|R|>e-t\}
       \le B_t(L).
$$

If the empty row is absent, adjoin it and use the resulting bound, then subtract one. The examples $E_L\cup\{[e+1],\ldots,[n]\}$ are nested as $m$ increases for fixed $n$. Indeed $L$ is nondecreasing, and each prefix displaced by an increase in $e$ belongs to the larger $E_L$. Thus the bound at any threshold increases by at most one, proving (2) in this case as well.

## 6. Prescribing the union size without separation

Only $m\le2^{n-1}$ and $t<n$ need consideration. The case $m=1$ is immediate. At $t\ge k$ the top row alone gives the required bound $m-1$. Assume $t<k$. Identify identical columns to obtain a separating family $G$ on $d$ points, where $d\ge k$. This operation preserves all rows distinctly and can only decrease sizes.

If $d>k$, use §5 on $G$. When $m=d$ the bound $t$ is at most $B_t(m-1)$ since $m-1\ge2^{k-1}$. Otherwise $L=m-d+e\le m-1$ for the parameters in (2) with $d$ in place of $n$, since $e\le k<d$. For $t<e$ this suffices. For $e\le t<k$ the bound is
$$
 m-d+t=L-e+t\le2^e-e+t\le2^t\le B_t(m-1).
$$
The last step uses $E_{m-1}\supseteq 2^{[k-1]}$.

The remaining case is $d=k$. Take a point $x$ of $G$ representing at least two equal columns of $F$, possible since $n>k$. If the claim failed, then
$$
 B_t(m-1)<N_t(F)\le N_t(G)\le B_t(m).
$$
The two outer integers differ by at most one, so $N_t(F)=N_t(G)=B_t(m)$. Some member of $G$ of size at most $t$ must contain $x$. Otherwise $N_t(G)\le\sum_{i\le t}\binom{k-1}i\le B_t(m-1)$. But no member of size **exactly** $t$ can contain $x$, since it would grow on lifting back to $F$.

Use the largest rows $D(Y)$ of §4. Among $t$-sets $Y$ with $x\in D(Y)$ choose one maximizing $|D(Y)|$, possible by extending the small member. There is $y\in Y\setminus D(Y)$ and there is $z\notin Y$. Then $Y'=(Y\setminus\{y\})\cup\{z\}$ contains $D(Y)$, so $D(Y')\supseteq D(Y)$. Distinctness makes this inclusion strict. This contradicts maximality, completing the proof.

## 7. Scope and verification

The count in (4) may also be applied with bounds on witnesses known from a candidate search. For example, a row with many distinct one-point extensions must mark all those points. On the other side, any explicit list of points certifying a row's maximality gives an upper bound on its shortest witness. Neither the rank bounds nor (4) alone establishes Frankl's conjecture.

A related question of [Hegarty](https://mathoverflow.net/questions/75585/kruskal-katona-type-question-for-union-closed-families-of-sets) prescribes a single level of generators and minimizes its union closure. [Left to Solve](https://lefttosolve.com/p/mo-75585) reports a Lean-accepted proof with statement review pending as of 13 December 2026. Its [proof file](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/mo-75585.lean) also uses witnesses and set pairs. Our theorem prescribes the total membership count and optimizes cumulative ranks. No priority claim is made.

Run the [checker](check.cpp) from this directory.

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra -pedantic check.cpp -o /tmp/uc-ranks
/tmp/uc-ranks | diff -u checked.txt -
~~~

It enumerates all 2,771,103 nonempty union-closed families on a labelled five-point ground and all 3,105,299 on six points with at most eight rows. The ground for each bound is the actual union. It checks (1) by two formulas, all three inequalities, and the step sizes of the separating profiles. On five points it additionally tests 99,489,383 instances of (4) using shortest witnesses. The general proofs are independent of the computation.
