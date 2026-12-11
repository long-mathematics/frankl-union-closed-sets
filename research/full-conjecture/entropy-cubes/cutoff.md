# There are only finitely many possible counterexamples at each height, up to equal columns

Research draft for independent review · 11 December 2026 · [Ongoing research](../../ongoing.md) · [Checks](cutoff_checks.txt)

**Update.** The [follow-up proof](adaptive.md) lowers the exponent at height seven from 3164 to 360. It also strengthens the estimate for mean chain length below.

A family of bounded height and sufficiently many distinct members has a point in **strictly more than half** its members. There is an explicit positive gap above half in the limit. We also give a bound using the **mean** length of a chain above a random member. The proof is elementary and uses no finite Frankl exclusions. It leaves a large finite problem even at height seven.

Let $\mathcal F$ be a finite union-closed family with nonempty union, $m$ distinct members and $L=\ln m$. Its height $h$ counts nonempty members of a longest chain. For $A\in\mathcal F$ write $r(A)$ for the maximum number of strict steps up from $A$. Use natural logarithms throughout. Let $X$ have any law on $\mathcal F$, with entropy $H=L-\Delta$, largest point marginal $p$ and $\bar r=\mathbb E r(X)$. Put
$$
a=\ln(1/(1-t)),\qquad B=1+a\bar r,\qquad
\lambda=(2t-1)\exp(-B),\qquad 1/2<t<1.
$$

**Theorem 1.** We have
$$
\boxed{\quad 2(1-p)(H-B)\le(1-\lambda)L .\quad} \tag{1}
$$
If $r(X)\le b$ almost surely, one may instead take
$$
\rho=(1-t)^b,\qquad B=1+ab,\qquad
\lambda=(2t-1)\frac{\rho}{2-\rho}. \tag{2}
$$
In particular, using the trivial case $H\le B$ separately, $p\le1/2$ implies $\lambda L\le B+\Delta$. For a uniform law with bounded $\bar r$, (1) gives a limiting lower bound strictly above half, using any fixed upper bound on $\bar r$ in $B$ and $\lambda$.

**Consequences.** For the ordinary conjecture, remove the empty set first, if present. A strict failure would have maximum frequency at most half on the nonempty members, by integrality. On those members take $b=h-1$ in (2). The resulting upper bound on the number of members makes the search finite at each height after identifying equal columns. Indeed on $m$ members there are at most $2^m-1$ distinct nonzero columns. [Theorem 2 below](#a-smaller-cutoff-at-height-seven) gives **fewer than $2^{3164}$ nonempty members at height seven**.

For a uniform law with $p\le1/2$, set $t=(1+1/(2+\bar r))/2$. Then
$$
 B\le 2+\bar r\ln2,\qquad
 L\le (2+\bar r\ln2)(2+\bar r)\exp(2)\,2^{\bar r}.
$$
This follows from $\ln(1+1/(1+\bar r))\le 1/(1+\bar r)$. Thus as $m$ grows, even the mean number of steps available must satisfy
$$
\bar r\ \ge\ \log_2\ln m-2\log_2\log_2\ln m-O(1).
$$
To see this, one need only consider $\bar r\le\log_2\ln m$ before taking logarithms. These conclusions strengthen the [earlier asymptotic restriction](asymptotic.md) for bounded height. They do not bound height in a smallest counterexample.

## 1. Charging undecided absences to a chain

Fix any order of the points. Partition the support of $X$ into classes, with class label $C$, probabilities $w_c$, and label entropy $K$. Given $C$ and the previously read bits of $X$, let $Q_i$ be the conditional probability that point $i$ is absent. With $f$ the binary entropy in nats, put
$$
z_i=\mathbb E Q_i,\quad e_i=\mathbb E f(Q_i),\quad
u_i=\mathbb E[Q_i\,{\bf1}_{Q_i<1}].
$$
Then $z_i\ge 1-p$, $u_i\le z_i$ and $\sum_i e_i=H-K$. The sum $R=\sum_i u_i$ counts in expectation the times an absent bit is read when presence was still possible.

Follow one actual input. At each prefix take the union of all still possible members of its class. These unions belong to $\mathcal F$, decrease by inclusion and end at the input. Each undecided absence forces a strict decrease. If the class was itself obtained by $d_c$ successive strict decreases of such unions starting from any subcollection of the support, append the prefix chain to those decreases. Hence
$$
R+\mathbb E d_C\le\bar r. \tag{3}
$$
Here $d_c=0$ is always an option. Only the unions of the subcollections need belong to $\mathcal F$.

## 2. Two independent inputs

Take independent copies of the input and label, using the same point order. Denote the second set of conditional absences by $Q'_i$. For
$$
G=\sum_i\mathbb E f(Q_iQ'_i)
$$
we claim
$$
2(1-p)(H-K-R/2)\le G\le L . \tag{4}
$$
The upper bound holds even conditional on each ordered pair of labels. Indeed the entropy of the union is at most $L$ under those labels. In the chain rule, conditioning each bit of the union on both input histories can only lower its entropy, since these histories determine its union history. The inputs are conditionally independent given their separate histories and labels.

For the lower bound, consider $D(q,v)=v f(q)+q f(v)-f(qv)$. It vanishes when either argument is zero or one. On the open square,
$$
D(q,v)\le qv,\qquad D(q,v)\le q f(v).
$$
For the first inequality write $f(q)/q=-\ln q+g(q)$, with
$g(q)=-(1-q)\ln(1-q)/q$. This function decreases from one to zero, by $g'(q)=(q+\ln(1-q))/q^2$. Thus $D/(qv)=g(q)+g(v)-g(qv)\le1$. For the second inequality use concavity, $f(qv)\ge v f(q)$.

Independence and the vanishing at deterministic bits give $\mathbb E D(Q_i,Q'_i)\le\min(u_i^2,u_i e_i)$. Consequently
$$
\mathbb E f(Q_iQ'_i)
\ge z_i(2e_i-\min(u_i,e_i))
\ge (1-p)(2e_i-u_i).
$$
The middle parenthesis is nonnegative. Summing proves (4). In particular the single-class choice gives $2(1-p)(H-\bar r/2)\le L$ without any partition.

## 3. Saving capacity when the labels agree

Construct the partition one class at a time. Start with all remaining rows of positive probability. While there is a point present in a positive fraction at most $t$ of the current mass, restrict to the rows omitting it. Each restriction retains at least $1-t$ of the current mass and strictly lowers the union. On termination output these rows as a class. Remove just this class from the remaining rows and start again. The procedure ends since the support is finite.

If $v_c$ is the remaining mass just before constructing class $c$, then $w_c\ge v_c(1-t)^{d_c}$ where $d_c$ counts its restrictions. From (3),
$$
K\le a\mathbb E d_C+\sum_c w_c\ln(1/v_c)
\le a\mathbb E d_C+1,\qquad
K+R/2\le1+a\bar r=B. \tag{5}
$$
The sum is bounded above by the integral of $\ln(1/v)$ on $(0,1)$, using intervals $[v_c-w_c,v_c]$. We used $a>\ln2>1/2$ in the last inequality.

Write $G_{cd}$ for the sum defining $G$ conditional on the two labels $c,d$. For equal labels, use $f(qv)\le vf(q)+qf(v)$. This follows from $D\ge0$ by the series
$$
g(q)=1-\sum_{k\ge1}\frac{q^k}{k(k+1)},\qquad
D(q,v)=qv\sum_{k\ge1}\frac{(1-q^k)(1-v^k)}{k(k+1)}.
$$
Alternatively the series follows by expanding the logarithm as in the [earlier entropy calculation](../../../entropy/deletion/frankl_general.md). Within class $c$ each point is either absent identically, contributing zero entropy, or absent with probability below $1-t$. Therefore
$$
G_{cc}\le 2(1-t) H(X\mid C=c)\le 2(1-t)L.
$$
For different labels use $G_{cd}\le L$ from (4). Averaging,
$$
G\le\big(1-(2t-1)\sum_c w_c^2\big)L. \tag{6}
$$
Jensen gives $\sum_c w_c^2\ge\exp(-K)\ge\exp(-B)$. Equations (4)–(6) prove (1).

When $r(X)\le b$, we have $d_c\le b$, so $w_c\ge\rho v_c$. Then
$$
1=\sum_c\big(v_c^2-(v_c-w_c)^2\big)
\le (2/\rho-1)\sum_c w_c^2.
$$
This proves (2) using (5) with $\bar r\le b$.

## A smaller cutoff at height seven

**Theorem 2.** Let $\mathcal F$ consist of nonempty sets, have height at most $h\ge3$ and have maximum uniform frequency at most half. Set
$$
b=h-3,\qquad \rho=(2/5)^b,\qquad
\lambda=\frac{\rho}{5(2-\rho)} .
$$
Then
$$
\boxed{\quad \log_2 m\le 12+\frac{2+b\ln(5/2)}{\lambda\ln2} .\quad} \tag{7}
$$
At height seven $\lambda=8/3085$ and the right side is strictly between 3163 and 3164. If the original family included the empty set, add one to the bound on the number of nonempty members.

**Proof.** Use $t=3/5$ with the uniform law. Stop the construction of each class after at most $b$ restrictions, even if there are still points present with frequency at most $3/5$. Thus $w_c\ge\rho v_c$ and $\sum w_c^2\ge\rho/(2-\rho)$ as before. Since each input has $r(X)\le h-1=b+2$, (3) gives
$$
K+R/2\le 1+a\mathbb E d_C+(b+2-\mathbb E d_C)/2\le2+ab.
$$

Consider a class $c$ stopped by the limit, of size $N$ and union $U$. At most three members of a strict chain in $\mathcal F$ can lie at or below $U$, since the $b$ preceding strict decreases already supply $b$ members above $U$. For each point occurring in a positive fraction at most $3/5$ of the class, let $M_i$ be the union of the rows of the class missing that point. This is a member strictly below $U$. Its subrows in the class are exactly the rows missing $i$, so distinct omission patterns give distinct $M_i$.

Two distinct patterns can share at most one row. Otherwise let $P,Q$ be two distinct common rows. Their union $V$ has a strictly smaller row among $P,Q$ and lies below or equal to both $M_i,M_j$. At least one of these is strictly larger than $V$. Appending $U$ gives four members, a contradiction. If $N\ge16$, three such patterns would cover at least $3(2N/5)-3>N$ rows. Thus at most two distinct low-frequency columns occur. Repetitions of a column cost no additional entropy, since the later occurrence is determined by its earlier copy.

For $N\ge16$, use $G_{cc}\le 2\sum_i z_{i,c}e_{i,c}$ with the means and conditional entropies taken in this class. The low-frequency columns contribute at most $2\ln2$ to the sum of the $e_{i,c}$. All other nondeterministic bits have $z_{i,c}<2/5$. Hence
$$
G_{cc}\le (4/5)L+(12/5)\ln2 .
$$
For earlier stops the diagonal estimate used in (6) already suffices. For $N\le15$ use $G_{cc}\le2\ln15$, which is at most $(4/5)L$ if $m\ge 2^{12}$. Smaller $m$ already satisfy (7).

By (4) and $p\le1/2$, $G\ge L-K-R/2$ (use $G\ge0$ if that right side is negative). Averaging the conditional upper bounds now gives
$$
L-2-ab\le G\le L-\lambda(L-12\ln2).
$$
This proves (7).

## How sharp is this method?

For laws with $\Delta=O((\ln\ln m)^2)$, the necessary order $\log\log m$ of height cannot be improved. The [tournament construction](tournaments.md) proves this and bounds how large a frequency gap the bounded-deficit theorem could give at fixed height. The examples have an abundant point under the uniform law.

## Checks and scope

Run `python3 -IB check_cutoff.py` here. The [checker](check_cutoff.py) verifies the numerical cutoff with rational arithmetic, tests the class and chain construction on small families, and checks the conditional entropy comparisons on those instances. The finite tests are diagnostics. The general argument relies on the inequalities above.

The theorem leaves an unbounded-height problem and a large gap between its upper bound and the [finite lower bound](../../finite161/README.md). A useful next step is to exploit losses also for **different** classes in (6). The proof uses the whole capacity $L$ for every such pair, even when the possible unions occupy only a small part of the family.

This mathematical draft and the accompanying software were prepared with AI assistance. No independent verification or claim of priority is implied.
