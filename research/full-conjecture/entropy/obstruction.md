# How little a successful self-coupling can move

Let $X$ be uniform on a family of $m$ distinct subsets of an $n$-point set. Write $N=2^n$, $\bar p=\mathbb E|X|/n$, $Z=X\cup Y$ for a self-coupling, and $d=\mathbb E|X\triangle Y|$. The input supports in the first three results have every coordinate strictly below one half. They lack union closure. They test entropy-growth assertions for arbitrary uniform inputs, a route related to the unrestricted coupling reformulation of Frankl. [Peng, Theorem 9.1](https://hexagonmath.org/2612.00255v1)

## 1. An upper bound using only the input size and mean rank

For every coupling, binary subadditivity, concavity of $h$, and $\log 2-h(q)\ge2(q-1/2)^2$ give
$$
 H(Z)-H(X)\le\log(N/m)-\frac{[d-n(1-2\bar p)]^2}{2n}. \tag{1}
$$
Indeed the mean union rank is $n\bar p+d/2$. The binary inequality follows by differentiating twice since $1/[q(1-q)]\ge4$. In particular $d\le n(1-2\bar p)+\sqrt{2n\log(N/m)}$ is necessary for nonnegative entropy gain. There is no restriction on how the two full sets are coupled.

## 2. The Boolean cube with its top deleted

For $n\ge2$, remove just $[n]$. Then $m=N-1$ and $p_i=1/2-1/(2m)$ for every point. The maximum entropy gain is exactly $\log(N/m)$. Every nonnegative-gain coupling satisfies
$$
 d\le \frac{n}{m}+\sqrt{2n\log(N/m)} .
$$
In particular even $\Pr(X\ne Y)$ tends to zero for this single block. To realize the uniform output law on the full cube start on the diagonal. Write $\delta=1/(mN)$. For every nonempty proper $A$, make a symmetric exchange between $\varnothing,A$ of mass $\delta/(m-1)$. A symmetric exchange of mass $t$ between two distinct rows reduces both diagonal masses by $t$ and increases both ordered cross masses by $t$. Next exchange each unordered complementary pair of nonempty proper rows with mass $m\delta/(m-1)$. The resulting output mass at $\varnothing$ is $1/m-\delta=1/N$. Every other original atom also loses exactly $\delta$, with the top gaining $1/N$. The remaining diagonals at the nonempty atoms are $(m-2)/(m(m-1))>0$. Uniformity is therefore attainable and is entropy-maximizing. The identity for mean union rank gives $d_0=n/m$.

### The exact asymptotic optimum at prescribed movement

Let $G_n(d)$ be the maximum gain at prescribed $d$. For any fixed $x\ge0$,
$$
 \lim_{n\to\infty} N G_n\!\left(d_0+x\sqrt{2n/N}\right)=1-x^2 . \tag{2}
$$
In particular the largest movement of any nonnegative-gain coupling is $d_0+(1+o(1))\sqrt{2n/N}$. Thus the exponentially small movement scale forced by (1) is attainable with its leading constant.

The upper bound follows from (1) and $N\log(N/m)\to1$. For the lower bound, begin with the uniform-output coupling and add symmetric exchanges of equal mass $\eta$ on every one-point edge with both ends inside the support. There are $n(N-2)/2$ such edges. Their total addition to movement is $n(N-2)\eta$, so choose $\eta=x\sqrt{2n/N}/[n(N-2)]$. All diagonals stay positive for large $n$ since $nN\eta=o(1)$. At every proper vertex $A$ the output changes by $\eta s_A$, where
$$
 s_A=2|A|-n+\mathbf1_{\{|A|=n-1\}},\qquad s_{[n]}=0 .
$$
Each exchange sends one unit of output mass from the lower vertex to the upper. Thus $\sum s_A=0$, and $\sum s_A^2=nN+n^2-3n$ follows from the binomial second moment, deleting the old top score and adjusting the coatoms. Write $\alpha=N\eta$. The relative entropy to full-cube uniform is
$$
 \frac1N\sum_A [(1+\alpha s_A)\log(1+\alpha s_A)-\alpha s_A]
 =\frac{\alpha^2}{2N}\sum_A s_A^2\,(1+o(1))
 =\frac{x^2+o(1)}N .
$$
Uniformity of this expansion follows from $\max_A|\alpha s_A|=o(1)$. Subtract it from $\log(N/m)$ to obtain (2). The checker bounds the bracket above and below by $(\alpha s_A)^2/[2(1\mp n\alpha)]$ at finite sizes and verifies the couplings directly in dimensions two through nine.

## 3. Sparse, indecomposable examples with no small members

For any fixed integer $r\ge1$, take $n=3b$ with $b>2r+2$. The following separating support $\mathcal S$ retains the empty set, top and every coatom. Its least nonempty member has size greater than $r$, every column occurs in exactly $(m-1)/2$ rows, and it omits just $D=O_r(n^r)$ vertices of the cube, with $m=N-D$.

Label the points cyclically, starting at zero, and delete the following rows.

1. Delete all $n$ singletons and the complements of all $n$ cyclic intervals of length $r+1$.
2. For each starting offset $j=0,\ldots,2r$, partition the cycle into its three consecutive intervals of length $b$ starting at $j,j+b,j+2b$. Delete the three complements of these intervals.
3. Delete all $k$-sets and their complements for $2\le k\le r$.

All deletions are distinct by rank and, within step 2, by their distinct start positions. Their number is
$$
 D=2n+3(2r+1)+2\sum_{k=2}^r\binom nk .
$$
In the first step each column loses $1+n-r-1=n-r$ occurrences among $2n$ deletions. Each triple of deletions in step 2 removes two occurrences from each column. Each complementary pair in step 3 removes one. The number of deleted occurrences at every column exceeds $D/2$ by exactly $1/2$, as asserted. All coatoms remain, so the columns are distinct, incomparable and realized by their usual maximal omissions. The support is not union-closed: the two other disjoint $b$-intervals of any partition in step 2 survive and their union is one of the deleted members.

Now form $\mathcal S^t$ on $tn$ points, $t\ge2$. In each block take one row of size $b+2$; together these rows form $C$. Delete $C$ and its full complement. Both are present before deletion by their block ranks, and every one-bit neighbor of $C$ survives. The resulting support $\mathcal T$ is **indecomposable across every nontrivial partition of its coordinates**. For any such partition choose one coordinate on each side. The two rows formed by flipping these coordinates separately in $C$ survive. Recombining their unchanged projections across the partition gives the missing $C$, contradicting a Cartesian factorization. Its missing unions from step 2 remain witnessed within a single block with empty entries elsewhere.

The size of $\mathcal T$ is $M=m^t-2$. All coordinates have the common frequency $1/2-m^{t-1}/(2M)$. In particular the deficit stays strict after the two deletions. The top, empty set, all $tn$ coatoms and the minimum nonempty size restriction survive. The density $M/N^t$ tends to zero as $t\to\infty$ for each fixed $n$. By (1) in dimension $tn$, for every self-coupling with $H(Z)\ge H(X)$ the mean movement *per block* satisfies
$$
 \frac{d}{t}\le \frac{nm^{t-1}}{M}+
 \sqrt{2n\left[\log(N/m)+t^{-1}\log(m^t/M)\right]} .
$$
For fixed $r$, the right hand side is $O_r(n^{(r+1)/2}2^{-n/2})$ as $n\to\infty$, uniformly over $t\ge2$. Dividing again by $n$ bounds the mean fraction of disagreeing coordinates. The probability that the two sets differ *somewhere* in the sparse construction is not asserted to tend to zero when $t$ grows. These examples exclude an unrestricted, fixed-positive per-coordinate movement requirement even after imposing the structural conditions listed above. They do not exclude a proof using actual closure or arbitrarily small coupling moves.

## 4. Sharp minimum gain for any nonclosed uniform support

For comparison there is an exact dimension-independent lower bound for a family of $m$ uniform members missing a union. Write $\Gamma$ for its maximum entropy gain over all self-couplings. Then
$$
 \Gamma\ge \frac{2}{m}\log\frac32 .
$$
If $A,B$ witness a missing union, make a symmetric exchange of mass $1/(3m)$ between them in the diagonal coupling. Their two original output masses of $1/m$ become three masses of $2/(3m)$, giving the stated gain. This improves the earlier repository bound $(\log 2)/m$ for this uniform case. [Earlier note, §2](../../2026-10/frankl_coupling_research/research_note.md)

The constant is best possible for every $m\ge2$ over all nonclosed uniform families. Start with two disjoint singletons and adjoin a chain of $m-2$ distinct strict supersets of their union. Only the union of the singletons is missing. In any output law the total mass of the two minimal rows and their missing union is at most $2/m$: a parent in the chain already forces an output in the chain. If this mass is $u$, the entropy is at most $h(u)+u\log3+(1-u)\log(m-2)$ for $m>2$. It is maximized on $0\le u\le2/m$ at $u=2/m$, since the unconstrained maximum occurs at $3/(m+1)>2/m$. The three equal masses and unchanged chain masses from the exchange attain it. For $m=2$ the three-outcome upper bound suffices. This last extremal statement imposes no restriction on coordinate frequencies.

The [standard-library checker](check.py) verifies the finite coupling identities on the top-deleted cubes, the sharp uniform examples through $m=20$, three explicit hole constructions including $(n,r)=(60,3)$, and certified finite upper and lower bounds for (2). [Recorded output](expected.txt)
