# More than 6.09256 sets per distinct column at every size

[Deletion estimates](../) · [Earlier transfer](../../transfer/) · [Nonuniform comparison](../../../research/frequency/resampling/mixture/predictable/clipped/) · [Asymptotic tradeoff](../../../tensor/amplification/descent/weights/masks/consequences.md) · [Checker](check.py) · [Output](checked.txt)

**Computer-assisted research draft, 23 December 2026.** The argument and the earlier computer-assisted inputs below need independent review.

Let $F$ be a finite union-closed family of $m$ distinct finite sets with nonempty union. Let $n$ count distinct nonzero incidence columns. If every point occurs in strictly fewer than half the sets, then
$$
 \boxed{\qquad m>\frac{93466}{15341}n+1>6.0925624144n+1.\qquad}
$$
There is no size cutoff or minimality hypothesis. The new part is a test for large families which penalizes almost all the deleted rows while keeping a lower bound on the entropy cost for the two union experiments.

## 1. Reduction and finite ranges

Keep one representative per column. Delete the [usual rows](../../../sparse/Slim.md#removing-maximal-sets-avoiding-a-column), namely the top and the $n$ largest rows $M_i$ omitting the individual points. Write $U$ for uniform counting on $F$, $U_0$ for uniform counting on the $N=m-n-1$ remaining rows. Every maximal column occurs in exactly $n$ deleted rows and every other column is dominated by a maximal one. Thus $n\le(m-1)/2$. The [401-set result](../../../research/finite401/) gives $m\ge401$, so $N\ge(m-1)/2\ge200>e^5$.

Let $P_0$ be the maximum frequency under $U_0$. Suppose for contradiction that $m\le(1+1/(1-2a))n+1$ for $a=.40181760$. Then
$$
          P_0\le\frac12-\frac{n}{2N}\le a,\qquad
          m/N\le 2-2P_0+1/N .                                      \tag{1}
$$

* For $5\le\ln N\le9$ use [Appendix A](../frankl_general.md#appendix-a-a-shorter-range-for-the-residual-entropy-estimate) with $P=a$ throughout. Its slope assumption enters only through the initial cap on $P_0$. In particular the tilted maximum $p$ there is at most $P_0$, so the bound $1-2p+1/N$ for the removed mass divided by $N$ still holds. The [new run](check.py) changes the cap in the original interval verifier and tests both endpoints. The same monotonicity for $p\le.38196$ and log concavity of the ratio in (A.7) for larger $p$ cover the interval.
* For $9\le\ln N\le40$ the [weighted-pairs argument, §6](../../frankl_entropy.tex) gives $m\ge7n+2$, already a contradiction.

It remains to treat $\ln N\ge40$. Below we only need $L=\ln m\ge40$.

## 2. An exponential tilt on the remaining rows

Use the constants from the [nonuniform entropy comparison, §§1–3](../../../research/frequency/resampling/mixture/predictable/clipped/),
$$
 \alpha=.799,\quad A=1+\alpha,\quad C=.5+\alpha,\quad
 \epsilon=10^{-9},\quad b=aC/(C-\epsilon),\quad K=1.863602701.
$$
For a law on $F$ with maximum frequency $R$ its equation (2) gives
$$
 b-R+\frac{b\Psi}{CL}
 \le\frac{K D_{\rm KL}(\mu\Vert U)}L
 \begin{cases}
 (1-R)/C & R<a,\\
 R/(C-\epsilon)&R\ge a.
 \end{cases}                                                       \tag{2}
$$
Here $\Psi$ is $\alpha$ times the divergence from $U$ of the independent union $G$ plus the average divergence from $U$ of the posterior cross-union $V$, conditional on the real labels and arm choices as specified there. Both terms are nonnegative. The full family $F$ is the ambient union-closed family throughout. The input law may have zeros.

Put $\beta=.7$ and $\lambda=\beta L$. Over probability weights on the maximal columns minimize $\mathbb E_{U_0}e^{-\lambda S}$ with $S(X)=\sum_{i\in X}w_i$. Write the minimum as $e^{-\lambda B}$ and set $\mu/U_0=e^{-\lambda(S-B)}$. Differentiating toward each vertex shows that every maximal column has $\mu$-frequency at most $\mathbb E_\mu S$, with equality at positive weights. By domination this expectation is $R$. Put
$$
 x=a-B,\quad y=B-R,\quad d_0=\ln(m/N).
$$
Jensen gives $B\le\mathbb E_{U_0}S\le P_0\le a$. Also $\lambda y=D_{\rm KL}(\mu\Vert U_0)\ge0$ and $D_{\rm KL}(\mu\Vert U)=d_0+\lambda y$. Since $N\ge m/2-1$, (1) and $\ln(1+u)\le u$ give
$$
               d_0\le .694,\qquad d_0\le .183+2x .                 \tag{3}
$$
For the latter use $2-2P_0\le2-2a+2x$.

In fact $R>.35$. If $P_0\le.35$, apply (2) to $U_0$ and use $b-.35>K\cdot.694/(40C)$. Otherwise, if $R\le.35$, mix a proportion $\theta$ of $\mu$ into $U_0$ to reach maximum frequency exactly $.35$. By convexity $\theta(P_0-R)\le P_0-.35$, so the divergence from $U$ is at most $d_0+\lambda(a-.35)$. This contradicts
$$
 b-.35>\frac{.65 K}C\left(.694/40+\beta(a-.35)\right).
$$
Both branches of (2) now have multiplier at most $.65/C$. Use $b-R\ge x+y$ to obtain
$$
      \frac{CL}b x+\frac{(C-.65K\beta)L}b y+\Psi
                       \le \frac{.65K}b d_0 .                      \tag{4}
$$

## 3. Suppressing the contribution of deleted rows

Write $M=R(1-R)\ge.2275$. The [two-union calculation, §3](../../../research/frequency/resampling/mixture/predictable/clipped/#3-a-common-tail-estimate-from-the-intersection) gives
$$
 \mathbb E S(G)=R+M,\qquad \mathbb E S(V)\ge R+M/2,\qquad S(V)\le S(G).
$$
The last inequality holds on the joint record since the weighted points attain the maximum and so remain unmasked. For independent inputs $X,Y$ the change of measure is now with respect to $U_0$,
$$
 \mathbb E e^{\lambda(S(G)-2B)}
             =\mathbb E_{U_0\otimes U_0}e^{-\lambda S(X\cap Y)}\le1.
$$
Thus for either output $W$ we have $\mathbb E(S(W)-2B)_+\le1/(e\lambda)<.0132$ by $\lambda u_+\le e^{\lambda u-1}$.

Use a single test function
$$
                  f(S)=3(S-B)-10(S-2B)_+ .
$$
On the residual rows $f\le3\min(S-B,B)$. The [exponential remainder bound, §4](../../../research/frequency/resampling/mixture/predictable/clipped/#4-two-positive-tilts) and $\mathbb E_{U_0}e^{-\lambda(S-B)}=1$ give
$$
 \mathbb E_{U_0}e^f\le1+kx,\qquad
 k=3+\lambda\frac{e^{3B}-1-3B}{e^{-\lambda B}-1+\lambda B}<10.
$$
Indeed $.35<B\le a$, $e^{3a}<3.35$ and $\lambda\ge28$.

On $M_i$ the score is $1-w_i$ with zero weights on nonmaximal columns. The top has score one. Thus at most 100 deleted rows have $S<.99$. For the others $f=17B-7S\le17a-6.93<0$. The exceptions have $e^f<3.35$. Averaging over **all** rows gives
$$
                    \ln\mathbb E_U e^f\le10x+.001
$$
since $335/m<.001$. This decrease of the test above $2B$ avoids paying for the whole deleted fraction at the maximum of the test.

Apply $D_{\rm KL}(W\Vert U)\ge\mathbb E f(S(W))-\ln\mathbb E_U e^f$ separately to the independent output and each conditional posterior output, then average. We get
$$
                  \Psi\ge 3C\cdot.2275-A(3y+10\cdot.0132+10x+.001).
$$
Substitution into the left side of (4), minus its right side, using (3) and $L\ge40$, gives a lower bound greater than $.0956+105x+39y$. This is positive, a contradiction.

## 4. Verification

The [new script](check.py) uses the unchanged [short verifier](../short.py) with the new cap and rational arithmetic for the large-size estimates. Exponential bounds sum the series through degree 30 and use a geometric upper bound for the tail. From this directory run

~~~sh
python3 -IB check.py | diff -u checked.txt -
(cd ../.. && python3 -IB frequency/verify.py | diff -u frequency/verification.txt -)
~~~

The second command checks the inherited middle interval. Also see the [401-set replay](../../../research/finite401/), the [ordered certificate and its prerequisites](../../../research/frequency/resampling/mixture/predictable/ordered.md#3-from-conditional-scores-to-counts), and the nonuniform deduction of (2) linked above. The software checks numerical inequalities. It does not independently verify the entropy proofs.
