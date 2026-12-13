# Every pivotal generator counts

Research draft for independent review · 11 December 2026 · [Marker bound](markers.md) · [Integer replay](pivotal_checks.txt)

**Update.** The [chain extension](chain.md) permits one extra factor of any number of nested choices, with a weighted charge for changes between successive levels.

The [monotone map theorem](monotone/) gives the exact interpolation between powers of two and a count on every downward restriction of the generator selections. It allows maps whose images fail union closure.

**Theorem.** Let $G_1,\ldots,G_n$ be any finite list of sets. Take a uniformly random subset $S$ of the indices and put $U(S)=\bigcup_{j\in S}G_j$. Call $i$ pivotal if toggling its bit changes $U(S)$. With $m$ the number of distinct unions including the empty union,
$$
 \boxed{\quad
 \sum_{i=1}^n \Pr\big(U(S)\ne U(S\mathbin{\triangle}\{i\})\big)
       \ \le\ \log_2 m .
 \quad} \tag{1}
$$
This counts pivots in either direction. The sets can overlap, repeat or be empty. The statement applies to the full union map, even when one has to use different points to witness a change on different inputs.

The right side counts the support, with no assumption that $U(S)$ is uniform on those $m$ outputs. For two copies of one nonempty set, the sum is one bit while the entropy of the union is $h(1/4)<1$. Thus replacing the right side by the output entropy would fail.

## 1. An equivalent count on a union-closed family

Let $F$ be union-closed on $[n]$ and contain the empty set. Write
$$
 M_F(Y)=\bigcup_{X\in F,\ X\subseteq Y} X .
$$
This largest contained member always exists. For a uniform subset $Y$ of $[n]$ we prove
$$
 \boxed{\qquad 2\mathbb E|M_F(Y)|\ \le\ \log_2|F| .\qquad} \tag{2}
$$
Equality holds precisely when the active points split into disjoint blocks of size one or two and $F$ consists of all their unions. Unused points are allowed.

To obtain (1), form one mask $D_v=\{j:v\in G_j\}$ per ground point and let $F$ consist of all unions of these masks. For $Y=[n]\setminus S$, the missing points of $U(S)$ are exactly those with $D_v\subseteq Y$. Their masks have union $M_F(Y)$, which in turn determines all the missing points since $D_v\subseteq Y$ if and only if $D_v\subseteq M_F(Y)$. Every member of $F$ occurs by taking itself as $Y$. Thus $|F|=m$.

The possible additions changing $U(S)$ are precisely the indices in $M_F(Y)$. The expected number of changing removals is the same by reversing cube edges. This proves (1) from (2). Conversely every $F$ here is obtained by taking its nonempty members as masks.

For a different reading of (2), a uniform subset of the cube requires on average at least $\frac12\log_2(2^n/|F|)$ deletions to reach a member of $F$ by deletions alone. The closest such member is $M_F(Y)$.

## 2. Comparing a uniform cube with a uniform family

Let $A$ be nonempty and union-closed on a finite ground $V$. Here the empty set is optional. For $X\in A$ put
$$
 \mathcal D_X=\{T\subseteq V\setminus X:M_A(X\cup T)=X\},
 \qquad d_X=|\mathcal D_X|.
$$
We use $M_A$ only where at least one member is contained. The family $\mathcal D_X$ is downward closed. Moreover
$$
 X\subseteq X',\quad X,X'\in A\quad\Longrightarrow\quad
 \mathcal D_{X'}\subseteq\mathcal D_X .
$$
Indeed if $T\in\mathcal D_{X'}$ and a member inside $X\cup T$ has a point outside $X$, that point belongs to $T$ and lies outside $X'$. This contradicts maximality at $X'\cup T$.

Choose $X$ uniformly from $A$, then $T$ uniformly from $\mathcal D_X$, and put $Z=X\cup T$. On subsets $Y$ of $V$ the mass function of $Z$ is zero when $Y$ contains no member, and otherwise equals
$$
 \frac1{|A|d_{M_A(Y)}}.
$$
This is an increasing function of $Y$ by the nesting just proved. Consequently for every upward closed event $\mathcal E$,
$$
 \Pr(Y\in\mathcal E)\le\Pr(Z\in\mathcal E)
 \quad\text{for uniform }Y\subseteq V. \tag{3}
$$
Indeed two increasing functions on a fair cube have nonnegative covariance. Condition on the last bit and induct, since their two conditional means are also increasing in that bit. Apply this to the event indicator and the mass function.

Now let $G$ be any family stable under $A$, meaning $g\cup X\in G$ whenever $g\in G$ and $X\in A$. Write $\uparrow G$ for the sets containing some member of $G$. We obtain
$$
 \boxed{\quad
 |A|\Pr(Y\in\uparrow G)
 \ \le\ |A\cap G|+\sum_{g\in G\setminus A,\ g\in\uparrow A}
                   2^{-|g\setminus M_A(g)|}
 \ \le\ \frac{|G|+|A\cap G|}{2}.
 \quad} \tag{4}
$$
If $Z$ contains any member of $G$, adjoining $X$ to that member gives $g\in G$ with $X\subseteq g\subseteq Z$. Necessarily $M_A(g)=X$. Conditional on $X$, the chance of containing such a given $g$ is at most $2^{-|g\setminus X|}$. Indeed in the downset $\mathcal D_X$, each trace containing $g\setminus X$ can have those bits erased in all possible ways, giving disjoint collections of traces for distinct starts. Use the union bound, average over $X$, and apply (3). Each $g$ belongs to at most one group and contributes at most $1/2$ unless $g=X$.

In particular every upward subset $G$ of the poset $A$ satisfies
$$
 \Pr(Y\in\uparrow G)\le |G|/|A|. \tag{5}
$$
This includes the case where $G$ is an upper layer in a projection of a union-closed family. We will need **both** (4) and (5).

## 3. One step of the induction

Take any coordinate $i$. Write $A$ for the rows omitting $i$ and $B$ for the rows containing it with $i$ erased. Both are on the other $n-1$ coordinates. Put $C=A\cup B$ and
$$
 a=|A|,\quad b=|B|,\quad e=|A\cap B|,\quad
 Q=\Pr(Y'\in\uparrow B),
$$
where $Y'$ is uniform on those other coordinates. We have $a\ge1$. The family $B$ is stable under $A$ and is an upward subset of $C$ since $B\vee C\subseteq B$. Applying (4) with $A$ and (5) with $C$ gives
$$
 2Q\le(b+e)/a,\qquad Q\le b/(a+b-e).
$$
We claim
$$
 2Q\le \log_2\frac{(a+b)^2}{a(a+b-e)} . \tag{6}
$$

* If $b+e\le a$, put $u=(b+e)/a$, $v=(b-e)/a$. Then $0\le v\le u\le1$. The ratio in (6) is $(1+(u+v)/2)^2/(1+v)\ge1+u$, by expanding the square. Hence its log is at least $u\ge2Q$.
* If $b+e\ge a$, put $p=b/(a+b-e)\in[1/2,1]$. The ratio is at least $4p$ by $(a+b)^2\ge4ab$. Concavity between $1/2$ and 1 gives $\log_2(4p)\ge2p\ge2Q$.

Write $L(F)=2\mathbb E|M_F(Y)|$. Conditional on $i$ absent the largest row is given by $A$. Conditional on $i$ present its projection is given by $C$, and $i$ occurs in that row with probability $Q$. Thus
$$
 L(F)=\tfrac12(L(A)+L(C))+Q
 \le \tfrac12\log_2(a(a+b-e))+Q
 \le\log_2(a+b).
$$
This proves (2) by induction from the empty ground.

## 4. Equality

If equality holds then (6) is tight at **every** coordinate, as are the two smaller inequalities used at that coordinate. In the first case tightness requires $v=u$ and $u=0$ or 1. In the second it requires $a=b$ and $p=1/2$ or 1. Thus each used coordinate has $b=a$, with either $e=a$ or $e=0$. In particular every used point has frequency exactly half.

In the case $e=a$ the two traces coincide, so this coordinate gives a singleton block and induction applies to $A$. If $e=0$, let $W$ be the union of $A$, a member of $A$. No row of $B$ is contained in $W$, since adjoining $W$ would put $W$ in $B$. Choose a used point $j$ outside $W$ other than $i$. It occurs only with $i$, hence on exactly the same rows by the half frequencies. The projection $C$ has equality by the induction step. By induction it consists of all unions of blocks of size one or two. The original family is recovered by duplicating $j$. If that expanded a two-point block to three, $Q$ at $i$ would be $1/4$, whereas equality in (6) requires $1/2$. Thus only a singleton was expanded. Unused points may be dropped without changing (2).

Conversely a block of size $d$ contributes $2d/2^d$ to the left of (2), equal to one for $d=1,2$. Add over the blocks. This proves the classification.

## 5. Scope

For a product of families generated freely with private points, this strengthens the [marker inequality](markers.md#2-products-of-families-with-private-points). For each generator, take **all** its private points within its own factor. Whenever the other factors together fail to cover these points, toggling that generator changes the output. The probability of this event can exceed the largest single-marker omission probability. For example take the one generator $\{1,2\}$ in one factor and the two singleton generators in another. The first bit has pivotal probability $3/4$ while either of its private markers survives with probability $1/2$. Fixed rows can be handled by deleting all points forced by any factor before applying (1).

For an arbitrary list, the uniform distribution on generator selections may differ substantially from the uniform distribution on distinct unions. For example two properly nested nonempty generators give the largest union with probability $1/2$ under selection and $1/3$ under uniform sampling of distinct unions. This distinction prevents a direct substitution in the [averaged formulation of Frankl](equivalence.md). Equation (2) concerns the largest row below a random subset and imposes no half-frequency conclusion on uniform rows.

The [checker](check_pivotal.py) tests the fibre comparison, both bounds at each split, the exact logarithmic inequality (6), (2) and its equality cases on small grounds. It also reconstructs generator lists from masks and compares their toggle counts. Run `python3 -IB check_pivotal.py | diff -u pivotal_checks.txt -` with Python 3.10 or later. The replay exhausts all 1,385,552 union-closed families containing the empty member on five labelled points and all 6,927,760 coordinate splits. It compares direct toggle counts through four points and for the tight five-point examples. The argument for all dimensions uses no enumeration. This proof and software were prepared with AI assistance and need independent review.
