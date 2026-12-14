# A dimension bound for avoidance moments and a proposed 433-set bound

[501-set proof and replay guide](../../README.md) · [Stage log](replay.txt)

Computer-assisted research draft for independent review, 13 December 2026

**Theorem.** If a finite union-closed family of distinct finite sets has nonempty union and every element occurs in strictly fewer than half its members, it has at least **433 members**. The empty set counts when present.

Assume a failure through size 432. Minimize its size, then the number of elements. Use the [425-set calculation](../425/README.md), including its prerequisites and its second verification tree. By deletion a minimum is odd, so its size lies in $[425,431]$. That second tree requires at most fifteen points up to size 429 and at most sixteen at 431. The fourteen-point theorem gives a lower bound of fifteen. Thus we may take fifteen witnesses and dimension bound $N=16$ throughout. Use the same normalization with the empty set as in the 425-set proof. We exploit this upper bound on the dimension to strengthen the entropy estimate.

This calculation covers the entire interval from 425 through 431 and widens the entropy range in which we can select two final bits.

## 1. The moment inequality

Let $X,Y$ be independent identically distributed random subsets of a ground of size at most $N$, where $N\ge2$. Assign nonnegative weights $w_i$ summing to one. Write $s(A)=\sum_{i\in A}w_i$, $u(A)=1-s(A)$ and $Z=X\cup Y$. For every integer $k\ge2$,
$$
 E u(Z)^k \ \ge\
 (E u(X)^k)^2+
 \frac{\binom{k}{2}}{N-1}\big(E s(X)u(X)^{k-1}\big)^2. \tag{1}
$$
This holds for any input law, even with zero weights or dependent coordinates.

**Proof.** Pad with zero weights to length $N$. Let $e=(\sqrt{w_i})_i$ and $v_A=(\sqrt{w_i}\,1_{i\notin A})_i$. Write $v_A=u(A)e+z_A$. Then $e$ is a unit vector, $z_A\perp e$, $\|z_A\|^2=s(A)u(A)$ and $\langle v_X,v_Y\rangle=u(Z)$. Expand the $k$th power of this inner product and take expectations. The term of order $j$ in $\langle z_X,z_Y\rangle$ is
$$
 \binom{k}{j}\left\|E\left[u(X)^{k-j}z_X^{\otimes j}\right]\right\|^2,
$$
by independence. In particular all terms are nonnegative. Order zero gives the first square. At order two the matrix $M=E[u(X)^{k-2}z_X z_X^T]$ vanishes on $e$ and has trace $E s(X)u(X)^{k-1}$. Cauchy–Schwarz on its remaining $N-1$ eigenvalues gives $\|M\|_F^2\ge(\operatorname{tr}M)^2/(N-1)$. This proves (1).

The first square alone follows by sampling $k$ random marks and applying Jensen to the conditional avoidance probability. The second measures a contribution that survives averaging the marks. The dimension in its denominator is why the earlier upper bound on columns can now improve the lower bound on sets.

## 2. Inserting the inequality in the price calculation

Use §§2–4 of the [corrected 401-set proof](https://github.com/long-mathematics/frankl-union-closed-sets/tree/0627682bf65b690c6fbf98aa0209867e76c157a8/research/finite401), followed by the two final coordinates from the 425-set proof. In this section the input law is the tilt of the uniform law $U$ by $F(s)=\exp(-1.45s-3.5s^2)$, with $h=E_U F(s)$. Take $N=16$. For parameters $a,c\ge0$ put
$$
 L_k=\binom{k}{2}/(N-1),\qquad T=L_k c.
$$
Apply the lower bound $x^2\ge2hax-h^2a^2$ to the first square of (1), and its counterpart with $c$ to the second. Since $su^{k-1}=u^{k-1}-u^k$, this gives
$$
 E u(Z)^k\ge
 2 E_U\!\left[F(s)((a-T)u^k+T u^{k-1})\right]
 -h^2(a^2+Tc). \tag{2}
$$

For each such test of weight $\beta\ge0$ add $\beta(1-s)^k$ to the output price $P(s)$. In the function $J$ of the 401-set proof, use this modified $P$ inside the exponential and subtract
$$
 F(s)\,2\beta((a-T)u^k+T u^{k-1}).
$$
In (4) of that proof add $-\beta h^2(a^2+Tc)$ on the left. This is exactly the substitution of (2) into the output entropy comparison. Recompute $c_0,c_2,J(0),J(1)$ with the modified $J$. The divergence, unused allowance and edge charges use the modified functions throughout. Their proofs use positivity of the reference masses and the two upper bounds on $J$, so no change to the selection lemmas is needed. A nonnegative multiple of $-h^2$ preserves the required concavity in $h$.

### Directed bounds

The original nineteen exponential tests keep their encoding. A negative first entry $-k$ in a new triple in check.py means a power test with $a,c$ encoded in thousandths. Missing trailing coefficients in a leaf vector are zero. All array weights use units of $10^{-8}$. The checker verifies $a\ge T$ and rounds the two nonnegative coefficients of the input powers down at scale $10^{16}$. The constant cost $\beta(a^2+Tc)$ rounds up. These choices weaken (2), so the rounded coefficients can be used in the definition and curvature estimates of $J$.

The added output powers are convex. Thus $P''\ge-2B$ remains valid. For $u^j$ the function and its first two derivatives are bounded in absolute value by $1,j,j(j-1)$ respectively. The bound $80+18j+j^2$ on the absolute second derivative of $F(s)u^j$ suffices for the grid error, exactly as for the exponential tests. Integer division evaluates the powers on the grid with directed rounding. In single.py and edge.py use the right endpoint for a lower bound on each decreasing power in $P$. The other calculations, including elimination of the size over an entire interval, are as in the prerequisite proofs.

## 3. Enlarging the range of the two final coordinates

Use the original selection lemma from §2 of the [425-set proof](../425/README.md) when $.370\le p\le.406$ and $H(X)\le5.878$. Outside this range the following extension is useful. It uses the same definitions of $b_i,d,D,L_{ij},f$ and the same two-bit and three-bit counting arguments as that proof. Its verification is in newforest.py.

**Selection lemma.** Suppose $.370\le p\le.410$ and $H(X)\le5.938$. For each first list $I$ of one to three active bits, either $G-G_I\ge.00561$ or two distinct remaining bits of weights at most $.285$ may be revealed last with $d_{\rm penultimate}\ge.440$ and $d_{\rm final}\ge.510$. The final bound improves to $.545$ at weight at most $.150$.

**Proof.** Assume $G-G_I<.00561$. Choose twelve points outside $I$. Use $Q=.590$ and call a point low when $b_i+2.7 w_i<.765$. If $k$ are low with total weight $U$, then
$$
 2.7U\le C_k=5.280+2.7-(12-k)\,.765
$$
by $H(X_I)\ge H_2(p)>.658$. As before, the left side may also include the joint entropy of any subset of the low bits conditional on all other bits. Each low point satisfies $w_i<.285$ and $b_i<.030$. Indeed, use $.381b(Q-b/f(w))$ as in §2 of the earlier proof, now testing the two endpoints of $[.030,\min(.678,.765-2.7w)]$ on each weight interval of width $.0001$. The two stated final bounds follow by bounding $Q-.030/f(w)$ from below.

For an upper weight bound $x$ in thousandths, let $B(x)$ be the first value in $.0250,.0251,\ldots,.0300$ that passes
$$
 .381 B(x)(Q-B(x)/f(x/1000))>.00561 .
$$
The code uses directed lower estimates for this comparison. Every low bit of weight at most $x/1000$ has $b_i<B(x)$. Indeed, concavity excludes $[B(x),.030]$ using the test at the lower endpoint and the preceding $.030$ test at the actual weight.

Assume no acceptable ordered pair of low bits exists. Apply (3)–(5) of the earlier proof with the following replacements.

* The cutoff for the sum of two upper weights is $.405$. In the search for $\epsilon$ the upper endpoint is $.150=Q-.440$. At $t=.405$ the checker verifies $.381(.440)(Q-.440) f(t)>.00561$. Hence the same concavity argument forces $D\ge Q-\epsilon$.
* In the two loss terms $.030/f(x/1000)$ and $.030/f(y/1000)$ use $B(x)$ and $B(y)$ respectively in the numerators. For upper weights summing to more than $.405$ use loss one.
* Iterate the upper bound on total low weight six times with the new $C_k$. The cases $k\le2$ are impossible. For $k=3,4,5$ this gives total weight bounds $.290,.627,.928$ respectively. Use one for $6\le k\le12$.

Order the low weights and fix the first two intervals $[a,a+1],[b,b+1]$ in thousandths. Test the lower bound from the intersection of two diagonal fibres on the first three bits against $B(z)$ for the upper bound $z$ on weight three. Also test the sum of the contributions $T$ to bit two from bits three through $k$ against $B(b+1)$. Use the upper bounds obtained by ordering and the total budget, as in §2.2 of the 425-set proof.

When needed, refine that sum by partitioning the remaining ordered weights. With $r$ weights still to assign, lower bound $l$ on each and total budget $M$ in thousandths, weight $j$ among them has upper bound
$$
 \min(285,\lceil(M-(j-1)l)/(r-j+1)\rceil).
$$
Use these bounds in the sum. If it is still too small and $r>1$, split the next weight into intervals $[v,v+1]$ for $l\le v\le\min(285,\lfloor M/r\rfloor)$. Add its contribution with upper argument $v+1$ to the recursive lower estimate using $r-1,l'=v,M'=M-v$. Take the minimum over the intervals. Every feasible ordered list lies in at least one branch. This test is used only with the charged bit fixed as the second, so its lower weight bound remains $b$ in the exponential factor. The upper bound tests in the recursion can stop as soon as the remaining sum alone exceeds $B(b+1)$.

For each box one test gives a lower bound strictly above the corresponding $B$. The log for the extended lemma gives the least successful excess plus $.030$ in units of $10^{-16}$. This contradiction proves the lemma.

For the penultimate and final positions keep the shares $.46,.54$ and the divergence split of §3 of the 425-set proof. Insert the appropriate constants from the selected lemma. The entropy cap is checked using $\log(mh)+1.45p+3.5W$ at the upper endpoints of the box. The single-coordinate correction still uses the original single-coordinate test.

## 4. Certificate and scope

One tree covers the entire real interval $[425,431]$. The checker partitions the ranges of $p,h,W$ as in the preceding proofs. At each of three nodes marked 'fine' it bisects all three coordinates, giving 24 boxes in half-thousandths. The continuous triangle parameters are interpolated at that finer precision. For the last-coordinate tests the boxes are enlarged back out to whole thousandths. All other nodes use the original units.

Of 1,276 accepted boxes, 93 use the direct or pair comparison without an edge correction, 398 use a triangle without an edge correction, 299 use one final bit and 486 use two. The new power terms occur in 342 boxes. Another 64 boxes violate $p^2\le W\le p$. This excludes the proposed minimum, proving the theorem. The trimming argument in §5 of the 425-set proof now gives third-largest degree at least **216** among distinct nonzero columns in any failure.

From this directory, run the following with Bash and Python 3.10 or later. Leave assertions enabled.

~~~sh
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py 8 | diff -u replay.txt -
~~~

The [reference log](replay.txt) includes supplementary tests of (1) against exact union counts and of the power evaluations. The replay checks three fixed input hashes from the corrected 401-set calculation. Replay the [425-set package](../425/README.md) and its prerequisites separately. Numerical linear programming was used to find coefficients. The extension verifier uses integer arithmetic and the Python standard library. The mathematical reductions, inherited results and translation to code remain subject to independent review.
