# Uniform union roots, atomistic ideals and frequency

Research draft for review · 10 December 2026

A uniform union root of order $k$ is a law on a finite union-closed family whose $k$ independent copies have a uniform union. The family is assumed to contain the empty set. The two main conclusions below concern different kinds of information furnished by such a root.

* **Positive result.** When $k\ge3$, every atomistic principal ideal is Boolean. Two incomparable atomistic principal ideals have combined cardinality at most the size of the family. This implies Frankl if two distinct coordinate columns have atomistic avoiding ideals. Sections 9–12 are self-contained given the elementary root criterion in Section 1.
* **Obstruction.** For any fixed order, a minimal nonempty member as a whole can be arbitrarily rare. Sections 1–8 give the construction. The argument uses several successive finite approximations and deserves separate checking. It is independent of the positive result and the density theorem.

An atom means a minimal nonempty member, an ideal here is a downward closed interval starting at the bottom when called principal, and a history is an ordered list of independent inputs.

## Part I. Fixed order does not force frequent atoms

### Statement

For every fixed integer $k\ge2$ and $\eta>0$ there is a finite union-closed family containing the empty set, with uniform law equal to the union of $k$ independent copies of a law on the same family, and a minimal nonempty member $R$ such that
```math
\frac{\#\{X:R\subseteq X\}}{\#\mathcal F}<\eta.
```
This concerns the frequency of an entire minimal member. Individual elements of $R$ may be frequent. The construction does not refute Frankl's conjecture.

The proof uses finite join lattices. Every such lattice $L$ with bottom embeds into subsets by $`x\mapsto\{z\in L:x\not\le z\}`$. This map preserves joins, has the empty set as its bottom and reflects order.

### 1. Two elementary operations

Give a finite join lattice positive weights $a_y$. Write $D(y)=\sum_{x\le y} a_x$. If
```math
D(y)^{1/k}=\sum_{x\le y}v_x,\qquad v_x\ge0,
```
then normalizing $v$ gives a union root of the law proportional to $a$. Indeed the join is at most $y$ exactly when all inputs are at most $y$.

Suppose also that all $a_y$ are rational and $a_x/a_y$ is an integer whenever $x\le y$. After a common scaling write the weights as integers $m_y$. Replace $y$ by the chain of pairs $(y,t)$, where $t=j/m_y$ for $1\le j\le m_y$. Order these pairs in both coordinates. A join takes the old join and rounds the maximum of the two grades up to its grid. This gives the least upper bound by the divisibility hypothesis. If $v$ is the normalized old root, give $(y,t)$ root mass
```math
v_y\big(t^{1/k}-(t-1/m_y)^{1/k}\big).
```
The new lower cumulative at $(y,t)$ is the old one times $t^{1/k}$, so the output is uniform. If $R$ is an atom of the old lattice with $m_R=m_0$, its first grade is an atom of the new lattice, and the frequency of its principal filter is the weighted old frequency.

### 2. The support lattice and the target parameters

Choose a positive integer $m$ and write
```math
\lambda=(1+1/m)^{1/k},\qquad
b_j=(2/\lambda^j)^{1/(k-j)}\quad (0\le j\le k-1),\qquad b=b_{k-1}.
```
The $b_j$ strictly increase since $\lambda^k<2$ when $m>1$. Take $m>1$ sufficiently large, then $C>0$ sufficiently large that
```math
1-\frac{(1+C)^k}{(b+\lambda C)^k}<\eta.
```
This is possible since the limit as $C\to\infty$ is $1/(m+1)$. The desired inequality will have slack throughout.

Set $q=k+1$. Use $B$ disjoint ordered blocks of $N$ labels apiece, where $B$ is a sufficiently large fixed integer specified in Section 5 and $N\to\infty$. Write $x=C/(BN)$, taking $C$ rational for convenience. A label state $S$ retains up to $q$ labels from each block. In each block the join takes the $q$ smallest labels of the union, or all labels if fewer. This is an associative idempotent operation since discarding large labels early cannot affect the final result. The size $j=|S|$ is nondecreasing in this order. States below size $q$ have ordinary subset ideals.

Over each $S$ with $j\le k$ put a lower state $P_S$ of weight $p_j(x)$, with $p_0=1$. Over every $S$ put one or more upper states. For $j<k$ their ordered marks form a nonempty finite list $K_j$ with
```math
K_0\supseteq K_1\supseteq\cdots\supseteq K_{k-1}=\{*\}.
```
All lists have the same maximum $`*`$. For $`j\ge k`$ the only mark is $`*`$. Use the product order on support and mark, treating the lower state as mark zero below all upper marks. This is a join lattice by the same upward-rounding argument as in Section 1. The atom of interest is the first upper mark over the empty support. Its principal filter consists of every upper state.

For $j<k$ the first upper mark has weight $p_j(x)$ and the subsequent marks have weight $p_j(x)/M_j$, for a fixed integer $M_j\ge1$. At $j=k$ the sole upper weight is $p_k(x)/m$. For $j>k$ there is one upper state with weight $a_j(x)$ and no lower state. Denote by $a_j(x)$ the total weight over one support also for $j\le k$.

We specify scaled weights $p_j(x)/x^j\to P_j$ and $a_j(x)/x^j\to A_j$. Their ideal limiting values, subject to arbitrarily small perturbations, are
```math
P_j^0=(k)_j,\qquad A_j^0=(k)_j b^{k-j}\lambda^j\quad(0\le j\le k),\qquad A_j^0=0\quad(j>k),
```
where $(k)_j=k!/(k-j)!$. If these values were exact, the total lower weight would tend to $(1+C)^k$ and the total weight to $(b+\lambda C)^k$. Indeed the total number of supports of size $j\le k$ is $\binom{BN}{j}$. For $j>k$ the support count is at most $\binom{BN}{j}$, and $j\le Bq$ is bounded. Thus sufficiently small coefficient perturbations preserve the required strict frequency inequality.

### 3. Ensuring positive root weights in the first $k$ ranks

Here and below, a scaled raw weight at rank $j$ means its unnormalized root mass divided by $x^j$. For $j\le k$, the limiting scaled raw mass summed over all marks at or below a fixed eligible mark $h$ on this particular support is
```math
U_j(h)=j![z^j]\left(\sum_{\ell=0}^j A_\ell(h) z^\ell/\ell!\right)^{1/k}.
```
Here $A_\ell(h)$ is the scaled output mass at one support of size $\ell$, summed over all marks at or below $h$. This formula follows by taking the $`j`$ th ordinary finite difference at zero of
```math
\left(\sum_{\ell=0}^j \binom{s}{\ell} x^\ell (A_\ell(h)+o(1))\right)^{1/k}
```
as a function of $s$. Terms of degree below $j$ vanish, and the leading coefficient of $\binom{s}{\ell}$ is $1/\ell!$. Equivalently one can Taylor expand with the bounded, $x$-dependent coefficients held fixed. The nesting of the mark lists makes this inclusion inversion valid at that mark. The lower-state raw limit $G_j$ is the same formula using the $P_\ell$.

We now give continuous target marks before choosing finite lists. Choose a small $\delta>0$. Prescribe $G_0=G_1=1$ and $G_j=\delta^2$ for $2\le j\le k$, setting
```math
P_j=j![z^j]\left(1+z+\delta^2\sum_{\ell=2}^k z^\ell/\ell!\right)^k .
```
Use a continuous mark parameter $s$ with $U_0(s)=s$ and $A_0(s)=s^k$, starting at $s=b_0$. Define
```math
\beta_1=(2/(\lambda-\delta))^{1/(k-1)},\quad
U_1(s)=\lambda-\delta+\delta^2(s-\beta_1),\quad
A_1(s)=k s^{k-1}U_1(s).
```
Then $A_1(\beta_1)=2P_1$, and $U_1(\beta_1)>G_1$ for small $\delta$.

Successively for $2\le j\le k-1$, set
```math
U_j(s)=2\delta^2+\delta^2(s-\beta_j),\qquad
A_j(s)=j![z^j]\left(\sum_{\ell=0}^j U_\ell(s)z^\ell/\ell!\right)^k.
```
Choose $`\beta_j`$ near $`b_j`$ so that $A_j(\beta_j)=2P_j$. Such choices exist by continuity and the positive derivative of $`(k)_j s^{k-j}\lambda^j`$ at $`b_j`$ when $`\delta=0`$. In this equation $`U_j(\beta_j)`$ is simply $`2\delta^2`$. All starting points strictly increase, and each $`A_j`$ has positive derivative from $`\beta_j`$ through the common endpoint $`s_*=\beta_{k-1}`$, even on a slightly extended interval. At the starting point $U_j(\beta_j)>G_j$. Thereafter each $U_j$ is strictly increasing. For rank zero use $\beta_0=b_0$.

At rank $k$ we have to take $A_k=(1+1/m)P_k$. At the endpoint $s_*$ the value of the coefficient predicted by using $G_k$ itself in place of $U_k$ would be
```math
k!(\lambda-\delta)^k+O(\delta^2),
```
whereas the assigned value is $k!\lambda^k+O(\delta^2)$. The coefficient is strictly increasing in $U_k$, so $U_k>G_k$.

To discretize, start with the singleton mark list at rank $k-1$. Work downwards in $`j`$. Put rank-$`j`$ marks at the parameter values where $A_j(s)=2P_j+u P_j/M_j$ for successive integers $u\ge0$. Choose $M_j$ sufficiently large to match the already selected higher marks to strictly increasing nearest points of this mesh. Stop at the image of their last point, and identify each old mark with its chosen image, keeping the old higher-rank masses unchanged. At each of these finitely many old marks, the new cumulative coefficient differs arbitrarily little from its target. At rank $`j`$ itself the strict inequalities at the first mark and between successive raw cumulative values hold by the continuous construction, using the as-yet continuous lower-rank coefficients. At each later refinement the previously imposed finite strict inequalities persist by continuity. For $j=0$ the same construction uses $A_0(s)=s^k$ and $P_0=1$. This produces the required nested lists and coefficients arbitrarily close to their targets at all common endpoints. In particular all scaled raw masses through rank $k$ are strictly positive.

### 4. Inclusion inversion on capped blocks

Consider just the total masses over supports. For one block, a state with fewer than $q$ labels has the ordinary subset ideal. For a saturated state $S$ of size $q$, write $t=q+N-\max S$. Its lower ideal consists of all subsets of size at most $q$ of the $t$-point set formed from $S$ and the labels larger than $\max S$. In the nonsaturated case write $t=|S|$.

Consequently the unnormalized input cumulative, after forgetting marks, is
```math
H_x(t_1,\ldots,t_B)
=\left(\sum_{0\le\alpha_i\le q} a_{|\alpha|}(x)
             \prod_{i=1}^B\binom{t_i}{\alpha_i}\right)^{1/k}.
```
For a support of block sizes $\gamma_i=\min(q,t_i)$ its exact raw mass is
```math
\left(\prod_i \nabla_i^{\gamma_i}\right)H_x(t_1,\ldots,t_B),
\qquad \nabla f(t)=f(t)-f(t-1).
```
Indeed, in one block the lower ideal of effective size $t\ge q$ contains $\binom{t}{j}$ unsaturated states of size $j<q$ and $\binom{t-s+q-1}{q-1}$ saturated states of effective size $s$ for each $q\le s\le t$. The latter kernel is inverted by the $`q`$ th backward difference. Before saturation this is ordinary binomial inversion. The multivariate formula follows by taking products of the one-block inversions.

Set $D=Bq$. For $|\gamma|>k$ there is only one state over each support. Its raw mass divided by $x^{|\gamma|}$ converges uniformly, in the sense of an error tending uniformly to zero, to
```math
\partial^\gamma H(z),\qquad
H(z)=\left(\sum_{0\le\alpha_i\le q} A_{|\alpha|}\frac{z^\alpha}{\alpha!}\right)^{1/k},
```
evaluated at $z_i=x t_i$ if $\gamma_i=q$ and $z_i=0$ otherwise. For this assertion replace $t_i$ by $z_i/x$ and observe
```math
x^{\alpha_i}\binom{z_i/x}{\alpha_i}
=\frac{1}{\alpha_i!}\prod_{u=0}^{\alpha_i-1}(z_i-u x).
```
Thus the polynomials under the fractional powers converge with all needed derivatives on the compact box $[0,C/B]^B$. The limit is bounded away from zero by its constant term. The fundamental theorem of calculus applied to each finite difference gives the claimed uniform convergence, since $x t_i\le qx$ for unsaturated blocks. We need only show strict positivity of the finitely many indicated derivatives on the corresponding compact boxes.

### 5. Positive tails

First keep the *ideal* coefficients for $j\le k$. Their polynomial is exactly
```math
(b+\lambda\sum_i z_i)^k,
```
as $q>k$. For $k< j\le D$ put $A_j=\epsilon^{D+1-j}$, with $\epsilon>0$ small. Fix a required derivative $\gamma$ with $d=|\gamma|>k$. On its specified box, any term involving a monomial $z^\alpha$ with some $\alpha_i>\gamma_i$ has no effect on this derivative. Indeed such an $i$ is unsaturated and $z_i=0$ there. This also holds inside the fractional power, by the product rule or Taylor expansion in the unsaturated variables. Thus only tail perturbations with rank at most $d$ matter, and at rank $d$ just the monomial $z^\gamma/\gamma!$ matters.

The unperturbed derivative vanishes. Uniformly on the box the perturbed derivative is
```math
\frac{\epsilon^{D+1-d}}{k}\,
\partial^\gamma\left[
\frac{z^\gamma}{\gamma!}(b+\lambda\sum_i z_i)^{1-k}
\right]+o(\epsilon^{D+1-d}).
```
The error follows by ordinary Taylor expansion of the remaining fractional power, with derivatives on a compact box away from zero.

To see the sign of the leading term, use the Laplace integral for the negative integer power. Put
```math
L_q(u)=\sum_{a=0}^q \binom qa \frac{(-u)^a}{a!}.
```
The displayed mixed derivative equals
```math
\frac1{(k-2)!}\int_0^\infty
 s^{k-2} e^{-bs}
 \prod_{i:\gamma_i=q} e^{-\lambda s z_i} L_q(\lambda s z_i)\,ds .
```
This uses the product rule for the derivative of $z_i^q e^{-\lambda s z_i}/q!$. In unsaturated variables evaluation at zero gives one. Differentiating under the integral is valid by exponential decay.

For $u\ge0$ one has $|e^{-u}L_q(u)|\le1$. For completeness the identity
```math
e^{-u}L_q(u)=\frac1{\pi q!}\int_{\mathbb C}
 e^{-|w|^2}|w|^{2q}\exp(2i\sqrt u\,\Re w)\,dA(w)
```
follows by multiplying by $t^q$, summing for $|t|<1$ and evaluating the two Gaussian integrals. Both generating functions equal $(1-t)^{-1}\exp(-u/(1-t))$. The bound follows at once.

There are constants $c>0$ and $u_0>0$ depending only on $q$ with $e^{-u}L_q(u)\ge e^{-cu}$ for $0\le u\le u_0$, by continuity of its logarithmic derivative near zero. Through $s=B u_0/(\lambda C)$ all factors are positive and the product is at least $e^{-c\lambda Cs}$. Choose $B$ sufficiently large that this range includes $[0,1]$ and
```math
\int_{B u_0/(\lambda C)}^\infty s^{k-2}e^{-bs}\,ds
<
\int_0^1 s^{k-2} e^{-(b+c\lambda C)s}\,ds .
```
The leading derivative is then uniformly positive on every required box. This choice of $B$ precedes the choice of $\epsilon$. There are now finitely many $\gamma$, so take $\epsilon$ small enough for all tail derivatives to be positive and their contribution to total mass to be sufficiently small. The strict inequalities persist under sufficiently small perturbations of the ideal coefficients in ranks $0$ through $k$. Choose $\delta$ and the meshes of Section 3 after this step.

### 6. Exact rational weights and conclusion

All the strict limits above can be realized by rational weights satisfying the required integer ratios. Start with $p_0=1$. For $1\le j\le k$, choose $p_j(x)$ to be $p_{j-1}(x)/M_{j-1}$ divided by a positive integer nearest to
```math
\frac{p_{j-1}(x)/M_{j-1}}{P_j x^j}.
```
Here $M_{k-1}=1$ for the singleton mark list. After the last such rank, start with $p_k(x)/m$ and continue the same procedure successively with targets $A_j x^j$ for $k<j\le D$, each time dividing the last chosen weight by a nearest positive integer. Each divisor tends to infinity, so the required scaled limits hold. All individual weights are rational, with later weights dividing earlier weights in the ordered ranks and marks. In particular the divisibility hypothesis of Section 1 holds, since a strict comparison of different supports either raises size or preserves it, in which case the two states use the same lists and the upper mark cannot decrease.

For sufficiently large finite $N$, every raw weight is positive by Sections 3–5. The weighted frequency of the upper filter is below $\eta$ by the strict mass comparison of Section 2. The first upper state over the empty support has weight one and covers only the bottom. The exact chain lift of Section 1 therefore finishes the proof.

### What the construction does and does not show

For each fixed $`k`$ the frequency of the *entire* minimal member can be arbitrarily close to zero, despite the existence of a uniform $`k`$ th union root. The dimensions in this limiting construction are large. No claim of small examples is intended. An element of the minimal member may appear on many sets that contain only part of that member, so the theorem gives no counterexample to Frankl's element-frequency assertion.

### 7. Coordinates and a square-root variant

In the construction just proved, every incidence coordinate of the rare atom is itself frequent if $C$ is large. In fact such a coordinate corresponds to a lower state over a support of size at most $k$ and a grade in its lifted chain. The principal ideal corresponding to this coordinate has unscaled mass at most $\sum_{j=0}^k\binom kj p_j(x)=1+o(1)$. The total unscaled mass can be made arbitrarily large by increasing $C$. Thus we can have every coordinate of $R$ occur in more than $1-\eta$ of the sets while the entire atom occurs in less than $\eta$ of them.

There is a stronger, distinct example for $k=2$. Here we can make **one** incidence coordinate of $R$ occur in less than $\eta$ of the sets, simultaneously with the rare whole atom. Add lower states at every support of size $j>2$, each of mass $p_j(x)$, and give its unique upper partner the same mass. Thus $a_j(x)=2p_j(x)$ in this range. Use the coefficient targets $p_j(x)/x^j\to\epsilon^{D+1-j}$ in the tail and run the same rational divisor rounding on these lower masses starting from $p_2(x)/m$. All earlier levels and the mark order stay unchanged.

We justify positivity in the tail. Write $Z=\sum_i z_i$, with all unsaturated variables set to zero, and let $I(c,h)$ denote the leading derivative integral from Section 5 for $k=2$, replacing $b,\lambda$ by $c,h$. Uniformly over all the multi-indices and their boxes,
```math
I(c,h)=\frac1{c+h(q+1)Z}+o(1)\qquad(B\to\infty)
```
for fixed positive $c,h$. In fact, for $s$ in any bounded interval, the product in that integral equals $\exp(-(q+1)hs Z+O(\sum_i z_i^2))$, by Taylor expansion of $\log(e^{-u}L_q(u))$ near zero. The implicit constant may depend on the bounded interval, and $\sum_i z_i^2\le C^2/B$. The uniform integral estimate follows by the absolute bound on every factor and the exponential tail.

The leading lower-state derivative is proportional to $I(1,1)$ and the leading upper-state derivative, after subtracting the lower part, to $2I(b,\lambda)-I(1,1)$. The latter has a strictly positive uniform limit margin, since
```math
\frac2{b+\lambda(q+1)Z}-\frac1{1+(q+1)Z}
=\frac{(2-b)+(2-\lambda)(q+1)Z}
{(b+\lambda(q+1)Z)(1+(q+1)Z)}>0
```
on $0\le Z\le C$, where $1<\lambda<2$ and $b=2/\lambda<2$. Choose $B$ large enough for these margins and then choose the other parameters as before. The mark-zero states now form a whole principal ideal, with greatest lifted element $z=(P_{S_{\max}},1)$. The coordinate indexed by $z$ occurs precisely on the upper filter of $R$, proving the assertion.

The lattice criterion also clarifies why neither construction threatens Frankl's conjecture. In any nontrivial lift of Section 1 choose a maximal base state $y$ with $m_y\ge2$. The lifted point $(y,1/m_y)$ has the unique cover $(y,2/m_y)$, since all strictly larger base states have only grade one. Its principal ideal has size at most the total size divided by $m_y$. In any union representation take an element of the unique cover outside the original point. The greatest member omitting that element must equal the original point, since any strictly larger member contains the cover. This gives an abundant element even after redundant incidence coordinates are removed.

### 8. A cube-root variant

For $k=3$, an individual coordinate of the minimal member can have frequency arbitrarily close to $1/9$ from above. More precisely, the construction below gives frequency less than $1/9+\eta$ for each $\eta>0$. It suffices to modify the limiting constants and two of the weight ratios in the preceding square-root variant.

Set $\lambda=(9/8)^{1/3}$, $b=(8/3)^{1/3}$. At ranks one, two, and three respectively, the first upper weight is $p_1,p_2/2,p_3/8$. As before the last upper mark is the only upper mark at rank two and beyond. At all ranks greater than three set the lower and upper weights equal. Use $p_2/2$ as the divisor base at the transition to rank three, and $p_3/8$ as the divisor base at the transition to rank four. These changes preserve the rational divisibility construction. The ideal cumulative values $A_j^0=(3)_j b^{3-j}\lambda^j$ have ratios to the ideal lower values equal to $8/3,2,3/2,9/8$ at ranks $0,1,2,3$ respectively.

For a small positive $\delta$ keep $G_0=G_1=1$ and $G_2=G_3=\delta^2$. The same rank-one formula works, with $\beta_1=(2/(\lambda-\delta))^{1/2}$ and $U_1(s)=\lambda-\delta+\delta^2(s-\beta_1)$. Take $U_2(\beta_2)=2\delta^2$ and solve $A_2(\beta_2)=(3/2)P_2$. The equation is
```math
6\beta_2 U_1(\beta_2)^2+6\beta_2^2\delta^2=(3/2)P_2.
```
The solution near $b$ satisfies
```math
\beta_2=\frac{3}{2(\lambda-\delta)^2}+O(\delta^2)
=b\left(1+2\delta/\lambda\right)+O(\delta^2)
>
b\left(1+\delta/(2\lambda)\right)+O(\delta^2)=\beta_1.
```
Hence the marks are strictly ordered once $\delta$ is fixed, even though their ideal starting values coincide. The check at rank three is the same as in Section 3 with $1+1/m=9/8$. Use the same discretization after choosing $\delta$.

For the tails, the product integral in Section 5 for fixed $k$ tends uniformly to $[c+h(q+1)Z]^{1-k}$ when replacing the two parameters there by $c,h$ and letting $B$ grow. This follows by exactly the Taylor estimate of Section 7, now retaining $s^{k-2}/(k-2)!$ in the integral. For $k=3$ the required upper-only margin is therefore
```math
\frac{2}{[b+\lambda(q+1)Z]^2}-\frac{1}{[1+(q+1)Z]^2}>0.
```
Indeed $\lambda<b<\sqrt 2$. All finite difference and discretization checks now apply. Since $1-(1+C)^3/(b+\lambda C)^3$ tends to $1/9$, choosing the constants in the same order and using the same greatest lower state as coordinate finishes the claim.

## Part II. Rigidity and bounds on principal ideals

### 9. Boolean rigidity for atomistic families

There is a positive result in the other direction. Call a finite join lattice with bottom **atomistic** if every element is a join of atoms, with the bottom the empty join. For a union-closed family with the empty set this means that the minimal nonempty members generate the family.

**Theorem.** If an atomistic finite lattice admits a uniform $`k`$ th union root for some integer $k\ge3$, it is Boolean. In particular an atomistic union-closed family with this property satisfies Frankl's conjecture whenever its union is nonempty.

**Proof.** Use the root weights $v$ scaled to have cumulative $d(X)^{1/k}$ at each $X$, with $d(X)=|\downarrow X|$. For every $X$ the total product weight of all ordered $k$-tuples joining to $X$ is one. This follows by taking lower cumulatives and inverting. Every principal ideal inherits these identities, because a tuple whose join lies in an ideal has every entry in that ideal.

Suppose $Y$ is minimal with $\downarrow Y$ non-Boolean. All its proper principal ideals are Boolean. Let $V$ be the atoms below $Y$ and put
```math
\Delta=\{S\subseteq V:\bigvee S\lt Y\}.
```
This is a downset. The join of each $S\in\Delta$ has precisely $S$ as its atoms, by applying the Boolean property to its principal ideal. By atomisticity every point strictly below $Y$ is represented this way, uniquely. Its scaled root weight is $c^{|S|}$, with $c=2^{1/k}-1$, because summing these weights for all subsets of $S$ gives $(1+c)^{|S|}=(2^{|S|})^{1/k}$.

Let $S$ be any minimal nonface of $\Delta$, so $s=|S|\ge2$. First consider formal ordered tuples of arbitrary subsets of $S$ whose union is $S$, with product weights $c^{\sum_j|S_j|}$. Their total weight is
```math
((1+c)^k-1)^s=1.
```
Under this probability law, distinct atoms choose their nonempty sets of slots independently. A specified atom occurs in a given slot with probability
```math
p=c(1+c)^{k-1}=2(1-2^{-1/k}).
```
The total weight lost by disallowing any slot equal to $S$ is at most $k p^s$. For $k\ge4$, using $1-e^{-u}<u$ and $\ln 2<7/10$, this is bounded by
```math
k p^2 < 4(\ln 2)^2/k \le (\ln 2)^2<1/2.
```
For $k=3$ and $s\ge3$ it is at most $3(2\ln 2/3)^3<1/2$. For $k=3$ and $s=2$, the retained weight is exactly
```math
(1+2c)^3-2(1+c)^3+1=(2\sqrt[3]{2}-1)^3-3>1/2.
```
For instance $(12595/10000)^3<2$ and $(1519/1000)^3>7/2$.

Every retained tuple uses only proper subsets of $S$, hence actual states below $Y$, and joins to $Y$. Different minimal nonfaces give disjoint tuples because the union of their uniquely determined atom labels recovers $S$. The available product weight at $Y$ is just one, so there is exactly one minimal nonface $S$. If $V\setminus S$ is nonempty, append arbitrary subsets of $V\setminus S$ to the retained slots. Every enlarged slot still avoids containing $S$ and therefore still belongs to $\Delta$. These tuples join to $Y$ and have total weight multiplied by $(1+c)^{k|V\setminus S|}=2^{|V\setminus S|}$. This exceeds the available weight, a contradiction.

Thus $S=V$, so $\Delta$ consists of all proper subsets of $V$. Adjoining $Y$ now gives the Boolean lattice on $V$, contradicting its choice. This proves the theorem. Each atom of a nontrivial Boolean lattice is contained in exactly half the elements, so each point of the corresponding minimal member is abundant.

**Sharpness of the order.** At $k=2$ take the lattice of subsets of $`\{1,2,3\}`$ with $`\{1,2\}`$ removed, ordered by inclusion with joins rounded to the least allowed superset. This is atomistic, non-Boolean and is representable as a union-closed family by the incidence embedding above. For the bottom, three atoms and two proper pairs the scaled square-root weights are respectively $1,c,c^2$, with $c=\sqrt2-1$. The top weight is $\sqrt7-4+\sqrt2>0$. Thus the square root exists, even though Boolean rigidity fails.


### 10. The two-ideal bound

Let $\mathcal F$ be a finite union-closed family containing the empty set, and assume its uniform law is a union of $k$ independent copies of a common input law for some integer $k\ge3$. Write $N=|\mathcal F|$. A principal ideal is *atomistic* if each of its members is a union of minimal nonempty members.

**Theorem.** For any two incomparable atomistic principal ideals $I,J$,
```math
|I|+|J|\le N.
```
Consequently at most one atomistic principal ideal can have cardinality strictly greater than $N/2$.

**Proof.** The scaled root weights on each principal ideal still have lower cumulative $d(X)^{1/k}$, where $d(X)=|\downarrow X|$. By the Boolean rigidity result, $I$ and $J$ are Boolean. Choose an atom $u$ of $I$ outside $J$ and an atom $v$ of $J$ outside $I$. They exist by incomparability and atomisticity. Write $K$ for the set of common atoms. Then $|I\cap J|=2^{|K|}$.

For each $T\subseteq K$, take all ordered $k$-tuples of subset labels of $`\{u,v\}\cup T`$ which together cover that set, with no label containing both $u$ and $v$. These are genuine histories because every label is a subset of the atoms of $I$ or of $J$. A label $S$ has scaled root weight $c^{|S|}$, where $c=2^{1/k}-1$. Each atom of $T$ contributes a factor $(1+c)^k-1=1$ to the total weight, while the pair $u,v$ contributes
```math
(1+2c)^k-2(1+c)^k+1=(1+2c)^k-3>1/2,
```
as proved in the two-atom case of the Boolean rigidity theorem.

All these histories end at the join of $`\{u,v\}\cup T`$, outside both ideals. Distinct $T$ give disjoint histories by uniqueness of atom labels in the two Boolean ideals. Thus distinct $T$ must give distinct outputs, since one output receives total scaled weight exactly one. We have found at least $2^{|K|}=|I\cap J|$ outputs outside $I\cup J$. This proves the inequality. If two distinct atomistic ideals are comparable, the smaller has at most half the size of the larger since their cardinalities are powers of two.

**Consequence for Frankl's conjecture.** For any two elements with distinct membership columns and atomistic avoiding ideals, at least one occurs in half the family or more. Indeed each avoiding family is the principal ideal of the union of its members. Distinct columns give distinct ideals. In the incomparable case the sum of the two element frequencies is at least one.

In particular, suppose some minimal nonempty member $R$ is contained in every non-atom join-irreducible. Then some element of $R$ is abundant. Every member missing an element of $R$ is a join of atoms, by decomposing it into join-irreducibles. Thus each avoiding ideal for an element of $R$ is atomistic. If two such columns are distinct the preceding result applies. Otherwise union with $R$ injects the members avoiding it into those containing it. This covers, for instance, any family with just one non-atom join-irreducible, by taking an atom below that generator.


### 11. A version with arbitrary common ideal

Let $I,J$ be incomparable principal ideals and $K=I\cap J$. Keep the uniform $`k`$ th union root with $k\ge3$, but allow $K$ to be non-Boolean. Suppose there is $u\in I\setminus J$ such that
```math
(X,0)\longmapsto X,\qquad (X,1)\longmapsto X\vee u
```
identifies $`K\times\{0<1\}`$ with a principal ideal of $I$. Suppose the same holds for some $v\in J\setminus I$. Then $|I|+|J|\le N$.

Indeed, in the product ideal the scaled raw weights factor because their lower cumulatives factor. Thus the weight at $X\vee u$ is $c$ times the weight at $X$, with $c=2^{1/k}-1$, and similarly for $v$. For each $T\in K$ start with all histories in $K$ joining to $T$, which have total scaled weight one. Mark disjoint slots with $u$ or $v$, using each of these marks at least once, and join each marked entry with its mark. The unmarked entries are in $K$, the two marked types are in $I\setminus J$ and $J\setminus I$, and the product isomorphisms recover their originals. Hence the marked histories have total scaled weight $(1+2c)^k-3>1/2$. They all end at $T\vee u\vee v$. As before, different $T$ give distinct outputs outside $I\cup J$, which proves the bound.

The same proof needs only the two injections into $I\setminus J$ and $J\setminus I$ and the two lower bounds on the scaled weight ratios, each at least $c$. In particular the conclusion applies whenever the product hypotheses hold on any smaller principal ideal $K'$ inside $K$, with the adjusted bound $N\ge|I\cup J|+|K'|$.


### 12. A quantitative bound without product hypotheses

Let $I,J$ be incomparable principal ideals of a lattice with a uniform $`k`$ th union root, $k\ge3$. Write $K=I\cap J$ and $M=|K|^{1/k}$. Take arbitrary $u\in I\setminus J$ and $v\in J\setminus I$. Let $w_X$ denote the scaled input masses giving total product mass one at each output. Set $c=2^{1/k}-1$ and $a=(1+2c)^k-3>1/2$. Define
```math
G_h=\sum_Y\min\left(\frac{w_Y}c,\sum_{X\in K:X\vee h=Y}w_X\right)
\quad (h=u,v)
```
and
```math
B=(M+cG_u+cG_v)^k-(M+cG_u)^k-(M+cG_v)^k+M^k .
```
Then
```math
|I|+|J|-N\le \frac{a|K|-B}{2a-1}.
```

To see this, choose masses $0\le g_h(X)\le w_X$ on each fiber $X\vee h=Y$ with sum equal to the corresponding minimum in $G_h$. Independently in every slot take $X\in K$ and either leave it unchanged with mass $w_X$, or replace it by $X\vee h$ with mass $c g_h(X)$ for $h=u,v$. The three kinds of resulting entries are in the disjoint regions $K,I\setminus J,J\setminus I$. Even if the replacements are many-to-one, each transformed entry receives total mass at most its scaled input mass. Thus after multiplying across slots each output receives total mass at most one.

Retain only histories using both marks. Inclusion-exclusion gives their total mass $B$. For each original join $T\in K$, histories with that join contribute at most $a$, since replacing each $g_h$ by $w$ gives exactly $a$ times the unit mass at $T$. Their transformed join is always $T\vee u\vee v$, outside both ideals. Each fiber of $T\mapsto T\vee u\vee v$ of size $p\ge2$ therefore loses at least
```math
pa-1\ge (p-1)(2a-1)
```
from its potential total $pa$. Singleton fibers have nonnegative loss. Summing shows that the number of distinct transformed joins is at least $|K|-(a|K|-B)/(2a-1)$. Adding the members of $I\cup J$ proves the bound.

If $G_u=G_v=M$ then $B=a|K|$, so $|I|+|J|\le N$ with no requirement that either replacement be injective.
