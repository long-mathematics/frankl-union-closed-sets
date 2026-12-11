# Frequency cuts from counts of unions of marked members

Suppose several known members of a union-closed family $F$ contain a specified point $i$. Call them anchors. For a row $C$ write $d_C=|\{X\in F:C\subseteq X\}|$ and let $d_i$ count the rows through $i$. Choose any dictionary $L$ of distinct nonempty joins of the anchors. Here a nonempty join uses at least one anchor. For any rational coefficients $a_C$ the following inequality is **linear in the unknown counts**:
$$
 d_i\ \ge\ 2\sum_{C\in L}a_Cd_C-
        \sum_{C,D\in L}a_Ca_Dd_{C\cup D}. \tag{1}
$$
This gives a solver cut for a branch in which the anchors and their union pattern have been specified. If $L$ consists of joins of at most two anchors, its coefficients use counts for unions of at most four. Negative weights are allowed. This specializes the classical event-union projection bound of Gallot and Kounias to the containment events of a join family. [Yang, Alajaji and Takahara, survey](https://arxiv.org/abs/1710.07576)

For the proof, put $f(X)=\sum_C a_C1_{C\subseteq X}$. When $i\notin X$ one has $f(X)=0$. Otherwise $2f(X)-f(X)^2=1-(1-f(X))^2\le1$. Summing over the rows proves (1). When the counts are specified, write $b_C=d_C$ and $G_{CD}=d_{C\cup D}$. The best possible right hand side in (1) is $b^TG^{-1}b$, attained at $a=G^{-1}b$. The evaluation matrix on the rows $X\in L$ is unit triangular in an inclusion order, so its columns are independent and the full Gram matrix is positive definite. One can solve for coefficients on a proposed count vector and reuse the resulting fixed linear inequality for other vectors on the same branch.

## How many anchors must be joined for exactness?

Use all inclusion-minimal members containing $i$ as the anchors, assume $d_i>0$, and include their joins of orders up to $k$ in $L$. The bound recovers $d_i$ exactly once
$$
 k\ge \lfloor\log_2(d_i+1)\rfloor .
$$
Indeed any join with an inclusion-minimal representation by $\ell$ anchors has a private point for each anchor, unless it is a single anchor, which is nonempty anyway. All $2^\ell-1$ nonempty subjoins are then distinct rows containing $i$. Thus every join can be represented at or below the stated order. Inclusion–exclusion on the events that a row contains one of the minimal members expresses $1_{i\in X}$ as a linear combination of these join indicators. Substitution in (1) gives equality. For 151 rows in a putative counterexample, $d_i\le75$, so every such irredundant join uses at most six anchors. This is a bound on certificate order. Enumerating all choices of six anchors can still be costly.

## An exact obstruction at fixed order

Take $r\ge2$ old points and a flag $i$. The unflagged rows are the $r$-cube with just the singleton $\{1\}$ removed. The flagged rows consist of the flag together with each nonempty old subset. These rows form a separating union-closed family of size $2(2^r-1)$. The marked degree is exactly $2^r-1$, and the minimal anchors are $\{i,j\}$ for each old point $j$. If all joins of at most $k$ anchors are used, $1\le k\le r$, the exact gap is
$$
 d_i-b^TG^{-1}b=2^r\bigg/\sum_{j=0}^k\binom rj-1.
$$
On the flagged slice, $f$ runs over all multilinear polynomials of degree at most $k$ with $f(0)=0$. On the full cube, $P=1-f$ satisfies $P(0)=1$. The Walsh characters of degree at most $k$ are orthogonal with squared norm $2^r$, and all take value one at the origin. If their number is $D$, the least possible squared norm of $P$ is $2^r/D$ by Cauchy's inequality, attained when every coefficient is $1/D$. Subtracting the contribution at the excluded origin gives the displayed loss.

At $r=4$, the order-two energy gives $160/11$ and integrality raises it to 15, certifying half of all 30 rows. At $r=5$ it gives exactly 30 and the true degree is 31 in 62 rows. Even optimizing every coefficient in this four-anchor-count test then fails to certify the flag. The example only limits inequality (1) at this order.

[Exact checker](check.py) · [Recorded output](replay.txt). Run `python3 -IB check.py` here. The checker verifies the cutoff on all 324 active columns of the labelled three-point families, and the formula at every order for $2\le r\le5$.
