# Frequency above 0.42506 through a quadrillion members or on 60 points

Computer-assisted research draft · 14 December 2026 · [Capped estimates](README.md) · [Rational replay](soft.py) · [Output](soft.txt) · [Research log](../../../../../ongoing.md)

Let $p$ be the maximum point frequency in a finite union-closed family of $m$ distinct sets with nonempty union of size $n$. The proposed bounds are
$$
 \begin{aligned}
 m\le10^{14} &\quad\Longrightarrow\quad p>0.42613,\\
 m\le10^{15}\ \text{or}\ n\le60 &\quad\Longrightarrow\quad p>0.42506.
 \end{aligned}
$$
At $10^{14}$ this gains $0.00092$ over the [two capped estimates](README.md). We retain their ordered entropy certificate. We change the intersection estimate and let the exponential test keep growing past its cutoff. The ground-size result uses the [frequency correction to Reimer's bound](../../../../../../tensor/decision-trees/stability/). The proof needs independent review. These are finite bounds.

## 1. Conditioning on a weighted point

Use the notation and equations (1)–(6) of the [capped proof](README.md), changing its assumed cap $P$ to the value being tested. Logs are natural. In particular $L=\ln m$, $\lambda=\beta L$, $S$ is the weighted row size, $B$ the minimum at the saddle point and $b\le B\le p\le P$. We now use
$$
 x=P-B\in[0,P-b]
$$
throughout. The old $p-B$ in the positive moment bound is at most $x$, and the expression $x+b-P=b-B$ in the contradiction is unchanged.

Write $f(s)=1-e^{-\lambda s}$ and $g(s)=f(s)/s$ with $g(0)=\lambda$. For uniform $X$ and every point, Hölder gives, at $0<t<\lambda$,
$$
 \mathbb E_U {\bf1}_{i\in X} e^{-tS(X)}
 \le p_i^{1-t/\lambda}\left(e^{-\lambda B}\mu_i\right)^{t/\lambda}
 \le P e^{-tB}.
$$
Indeed $\mu$ is the negative exponential tilt, and its maximum frequency $R$ satisfies $R\le B$. Integrate to get $\mathbb E_U {\bf1}_{i\in X}g(S(X))\le P g(B)$. For independent uniform rows $X,Y$, concavity of $f$ as in the capped proof now gives
$$
 \begin{aligned}
 \mathbb E f(S(X\cap Y))
 &\ge P f(B)-\sum_i w_i(P-p_i)\mathbb E_U{\bf1}_{i\in X}g(S(X))\\
 &\ge P f(B)(1-x/B).
 \end{aligned}
$$
Here $\sum w_i(P-p_i)=P-\mathbb E_U S\le x$. Thus the exponential moment in (6) of the capped proof, for the true union $G$ of two independent tilted rows, satisfies
$$
 \mathbb E e^{\lambda(S(G)-2B)}
 \le F_\lambda+(P/b)x\le F_\lambda e^{2x},
 \qquad F_\lambda=1-P(1-e^{-\lambda b}).                         \tag{1}
$$
We used $P/b\le2(1-P)$. The same bound holds for each posterior cross-union $V$ after averaging the records as in that proof. Its weighted points are contained in the recorded union.

## 2. Continuing past the cutoff

For each test choose $t,d_*>0$ and any $k\ge k(t,d_*)$ from §4 of the capped proof. Define
$$
 Q(u)=1+tu+\frac{k-t}{\lambda}(e^{-\lambda u}-1+\lambda u).
$$
For $u\le d_*$ we have $Q(u)\ge e^{tu}$ by the exponential remainder comparison. For $u=d_*+z$, $z\ge0$, convexity gives
$$
 Q(u)\ge e^{td_*}(1+jz),\qquad
 0<j\le e^{-td_*}\big[k-(k-t)e^{-\lambda d_*}\big].
$$
Choose $j<t$. The old test was constant past $d_*$. Using $\ln Q$ instead, for $z=(u-d_*)_+$ we have
$$
 tu-\ln Q(u)\le(t-j)z+\tfrac12 j^2z^2 .
$$
This follows from $\ln(1+w)\ge w-w^2/2$ for $w\ge0$. For $u=S(W)-B$ with $W=G$ or $V$, apply (1) and the maxima of $z e^{-\lambda z}$ and $z^2e^{-\lambda z}$. The expected loss is at most
$$
 \left(t-j+\frac{2j^2}{e\lambda}\right)
 F_\lambda\frac{e^{\lambda(P-d_*)-1}}{\lambda}\,e^{-(\lambda-2)x}.
                                                                    \tag{2}
$$
Indeed the bound by these maxima times $e^{\lambda(u-d_*)}$ also holds where $z=0$. The factor involving $x$ uses $B=P-x$.

The uniform expectation of $Q(S-B)$ is at most $1+kx$ by the negative moment identity. Hence the divergence from uniform is at least $t\mathbb E_W(S-B)$ minus (2) and $\ln(1+kx)$ by the entropy variational inequality. For $V$ apply this before averaging over labels and orientations. Only the resulting means and losses need to be averaged.

## 3. The interval comparison

Use the earlier coefficients $(a_i,h_i)=(0.799,1),(1,1/2)$. For an interval $L\in[l,h]$ let $\ell=\beta l$ and $H=\beta h$. We check (3) and the first line of (9) of the [capped proof](README.md) using $l$ for the latter. Thus the coefficient of $y=B-R$ is nonnegative. Set $w=P-b$. For each test bound $k(t,d_*)$ above by replacing $\lambda/(e^{-\lambda d_*}-1+\lambda d_*)$ with $\ell/(\ell d_*-1)$, where $\ell d_*>1$. Use this rounded-up $k$ in $Q$ itself. Choose $j$ by rounding the allowed upper endpoint down at $\lambda=\ell$, where it is smallest.

For each test bound the coefficient of $e^{-(\lambda-2)x}$ in (2) above by using $\ell$ in the first factor and in $F_\lambda$, and the larger endpoint value of the log-convex factor $e^{\lambda(P-d_*)-1}/\lambda$. Let $N$ be the sum of these upper bounds weighted by $a_i$. Since $\ell>2$, convexity gives an upper bound $1-cx$ for the remaining exponential, with $c=(1-e^{-(\ell-2)w})/w$ rounded down.

Substituting in the second line of the earlier (9), it now suffices to prove on $[0,w]$
$$
 \frac{Ch}{b}(x-w)-N(1-cx)
       +\sum_i a_i[t_i h_i b(1-b)-\ln(1+k_i x)]>0.                    \tag{3}
$$
The checker uses a tangent of this convex function. It chooses a rational point by bisection, rounds the value down using upper bounds for the logs, and uses the exact derivative there. Positivity at the two endpoints of the tangent suffices.

## 4. Replay and ground size

Follow the [ordered replay](../ordered.md#3-from-conditional-scores-to-counts), then run the following here.

~~~sh
python3 -IB soft.py > replay.txt
diff -u soft.txt replay.txt
~~~

The [checker](soft.py) uses the rational exponential and logarithm enclosures from [check.py](check.py). Its parameter table covers $16\le L\le32.24$ with $P=0.42613$ and $32.24\le L\le34.54$ with $P=0.42506$, in steps of $0.02$. It checks $14\ln 10<32.24$ and $15\ln 10<34.54$. For $0<L<16$ take $\lceil16/L\rceil$ disjoint Cartesian copies, preserving $p$ and bringing $L$ into $[16,32)$. For one row $p=1$.

Finally, suppose $p\le0.42506$ and $n\le60$. Use [the stability estimate (8)](../../../../../../tensor/decision-trees/stability/#4-a-frequency-cap-and-an-exterior-trace) for a single uniform family with $U=\ln2$, converting bits to nats. The checker uses $1-h_2(3/4)<0.189$ from $3^{750}<2^{1189}$. It verifies
$$
 L\le60\cdot 2(0.42506)(1-\delta(0.42506,\ln2))\ln 2<34.54 ,
$$
contradicting the interval result. The calculations verify the scalar estimates. They do not certify the underlying entropy comparisons.
