# Frequency above 0.42521 through 100 trillion members

[Improved finite bounds](soft.md) · [All larger sizes](large.md) · [Ordered comparison](../ordered.md) · [Earlier moment argument](../../../../../weighted-projections-20261213/) · [Rational checker](check.py) · [Output](checked.txt) · [Research log](../../../../../ongoing.md)

**Computer-assisted research draft for independent review, 13 December 2026.** Let $F$ be a finite union-closed family of $m$ distinct sets with nonempty union. Write $U$ for the uniform law, $p_i$ for its point frequencies and $p=\max_i p_i$. We obtain
$$
               \boxed{\quad m\le10^{14}\quad\Longrightarrow\quad
                         p>0.42521 .\quad}
$$
This reaches the 0.425 target over a finite range. It leaves the unrestricted target and Frankl's conjecture open. For comparison, the [earlier adjustable test](../../../../../weighted-projections-20261213/weighted-revised.txt) gave $p>0.42129665$ at $10^{12}$.

We strengthen the exponential moment argument of the earlier note, §§1–2. Both the independent union and all four posterior unions admit the same tail bound on the coordinates carrying the optimizing weights. A change of measure expresses that bound through the intersection of **uniform** rows. This allows separate caps for the two kinds of output. A convex interpolation of input laws also allows a stronger negative tilt.

## 1. The entropy comparison for a tilted law

Use natural logs. Put $L=\ln m$, $a=0.40181760$, $\epsilon=10^{-9}$ and
$$
 \begin{gathered}
 D=1.8636,\quad w=0.00000270,\quad K=D+\epsilon+w,\quad
 \alpha=0.799,\quad A=1+\alpha,\quad C=1/2+\alpha,\\
 b=aC/(C-\epsilon)=2609805312/6494999995,\quad v=1-b,\quad P=0.42521.
 \end{gathered}
$$
For an arbitrary law $\mu$ on $F$ write $d=D_{\rm KL}(\mu\Vert U)$ and $R=\max_i\mu\{i\in X\}$. In the [label construction](../labels.md#2-equalization-and-empty-labels), use a real row of law $\mu$ with probability $r=a/R$ if $R\ge a$, using the empty dummy otherwise on the remaining mass. For $R<a$ use $r=(1-a)/(1-R)$ and put the remaining mass on the top dummy. Equalize by the two-copy mask. With $h_r=2r-r^2$ in the empty case and $h_r=r^2$ in the top case, we have
$$
             (D+\epsilon)r L-Kr d+r^2\Psi
                        \le [(D-C)r+C h_r]L .                     \tag{1}
$$

Here $\Psi=\alpha D_0+E_0$. On two real labels $D_0$ is the divergence from $U$ of the **true** union of two iid $\mu$ rows. In the independent posterior experiment, given the record including both labels and the encoded union, take two independent samples of the pair. Choose one arm from each pair to form a true cross-union. $E_0$ is the average of its divergences from $U$ over the four choices and the two real labels, conditioning on the labels and choice in the divergence.

For detail on (1), the [ordered inequality](../ordered.md#1-one-order-across-all-labels) extends to this nonuniform input with an extra term $\rho r d$ on the right of its equation (1). Indeed use the entire encoded family as ambient support at a real label, even for a law with zeros. Its size is $m$ by injectivity. For each label, summing the completion counts over prefixes gives the ambient size. Cross entropy against the prefix probabilities proportional to these counts bounds the mean log completion count by the log ambient size minus prefix entropy. Thus the additional gap averaged over labels is at most $rd$. In the ordered proof $\sum_i B_i$ is now at least $-wrd$. The score therefore gives $(D+\epsilon)r(L-d)-wrd$ as a lower bound for the weighted sum of output entropies.

For the upper bound use the [conditional entropy accounting](../labels.md). Different slots of independent labels have cap $h_rL$, including two orientations of the cross-union. Equal slots have cap $rL$, including the other two orientations. The correlated experiment and fixed-parent resampled output have cap $rL$ as well. The independent first unions have total coefficient $0.764+0.035=\alpha$. On two real labels subtract the true divergences in $\Psi$, since the encoded union given the labels is a function of the true union. These facts give (1).

Rearranging,
$$
 b-R+\frac{b}{CL}\Psi
 \le \frac{K d}{L}
 \begin{cases}
     R/(C-\epsilon)&R\ge a,\\
     (1-R)/C&R<a .
 \end{cases}                                                       \tag{2}
$$
In the second case use $1-R>b$, $1-a>b$ and $b-a=b\epsilon/C$.

## 2. The optimizing row law and the lower cutoff

Assume $p\le P$ and $m\ge2$. Fix $\lambda=\beta L>0$. Minimize $\max_i\mu_i+D_{\rm KL}(\mu\Vert U)/\lambda$ over row laws, where $\mu_i$ is the point frequency. Writing the maximum as a maximum over probability weights $w_i$ on points, convex minimax gives a saddle point. With $S(X)=\sum_{i\in X}w_i$ and minimum $B$, the Gibbs formula gives
$$
   \mu(X)=U(X)e^{-\lambda(S(X)-B)},\qquad
   R=\mathbb E_\mu S,\qquad y=B-R=d/\lambda,\qquad B\le p .
$$
Indeed the minimizing law at fixed weights is the normalized exponential tilt, and at a saddle point the weights are supported on coordinates of frequency $R$ under $\mu$. Put $x=p-B\ge0$ and $z=K\beta/C$.

Choose $0<r_0<a$ such that
$$
 b-r_0>z(1-r_0)(P-r_0),\qquad C/[2(C-\epsilon)]\le1-r_0 .           \tag{3}
$$
Then $R>r_0$. Otherwise interpolate between $U$ and $\mu$ to a law $\mu'$ with largest frequency $r_0$, using proportion $\theta$ of $\mu$. This is possible by continuity since $p>b$ by the [ordered bound](../ordered.md). By convexity,
$$
 \theta(p-R)\le p-r_0,\qquad
 D_{\rm KL}(\mu'\Vert U)\le\theta d\le\lambda(p-r_0).
$$
Now (2) at $\mu'$ contradicts (3). This interpolation removes the need to test the old condition also at zero.

Applying (2) at the saddle point, using $R\le P<1/2$, gives
$$
 b-R+\frac b{CL}\Psi\le z(1-r_0)y.
$$
Write $Z=z(1-r_0)<1$, where strictness follows from (3). In particular $B\ge b$, $0\le x\le P-b$ and
$$
 \begin{aligned}
 p-b&\ge x+(1-Z)y+\frac b{CL}\Psi,\\
 R(1-R)&\ge bv-(v-r_0)Z y .
 \end{aligned}                                                      \tag{4}
$$
The second bound uses $(b-R)(v-R)=bv-R(1-R)$.

## 3. A common tail estimate from the intersection

Let $G$ be the true independent union in experiment 0 on two real labels. For the cross-unions $V$ average over both orientations independently and uniformly, and over the labels. Put $M=R(1-R)$. Then
$$
              \mathbb E S(G)=R+M,\qquad \mathbb E S(V)\ge R+M/2.    \tag{5}
$$
For the second estimate, given the posterior record, let $u$ be the probability of membership in a uniform arm at a fixed weighted point. The cross-union probability is $u+u(1-u)$. By concavity, $u(1-u)$ is at least one quarter of the conditional probability of disagreement inside the first pair, by considering the average of its two bits. The unconditional disagreement probability is $2M$.

**No weighted point is masked.** At such points the real frequency is $R$, so adding the dummy already gives membership $a$. Thus the common record fixes the true union at these points and $S(V)\le S(G)$ on every outcome. This is the only containment used here.

For independent $X,Y$ the Gibbs factors cancel in
$$
    \mathbb E_{\mu\otimes\mu}e^{\lambda(S(G)-2B)}
                    =\mathbb E_{U\otimes U}e^{-\lambda S(X\cap Y)}. \tag{6}
$$
To bound the right side put $f(u)=1-e^{-\lambda u}$ and $g(u)=f(u)/u$ with $g(0)=\lambda$. By concavity of $f$, conditional on a uniform $X$,
$$
 \mathbb E_Y f(S(X\cap Y))\ge g(S(X))\sum_{i\in X} w_i p_i
                      \ge P f(S(X))-(P-B)g(S(X)).
$$
Indeed $\sum_i w_i(P-p_i)=P-\mathbb E_U S\le P-B$ by Jensen and $\mathbb E_U e^{-\lambda S}=e^{-\lambda B}$. Also $\mathbb E_U g(S)\le g(B)$ by integrating $\mathbb E_U e^{-tS}\le e^{-tB}$ from zero to $\lambda$, a consequence of concavity of the power $t/\lambda$. Hence (6) is at most
$$
        1-(1-e^{-\lambda b})[P-(P-b)/b]\le 0.64                     \tag{7}
$$
for the parameters checked below. Here $B\ge b$ and the bracket is positive. Consequently for either output $W=G,V$ and any cap $d_*>0$,
$$
      \mathbb E(S(W)-B-d_*)_+
       \le T(d_*):=\frac{0.64}{\lambda}
                     \exp(\lambda(P-d_*)-1).                        \tag{8}
$$
Use $u_+\le e^{\lambda u-1}/\lambda$ and $B\le P$.

## 4. Two positive tilts

For $t,d_*>0$ set
$$
      k(t,d_*)=t+\lambda\frac{e^{t d_*}-1-t d_*}
                                      {e^{-\lambda d_*}-1+\lambda d_*}.
$$
For all real $u$,
$$
 e^{t\min(u,d_*)}\le1+t u+
          \frac{k(t,d_*)-t}{\lambda}(e^{-\lambda u}-1+\lambda u).
$$
Up to the cap, divide the two exponential remainders by $u^2$ and use the integral Taylor formula. The positive remainder ratio increases with $u$ and the negative one decreases. Beyond the cap the right side increases. The negative moment identity thus gives
$$
       \mathbb E_U e^{t\min(S-B,d_*)}\le 1+k(t,d_*)x .
$$
Use the variational lower bound for divergence with this capped test, applying (5) and (8). Index the two contributions by $j=1,2$, with $(a_j,h_j)=(\alpha,1),(1,1/2)$ respectively. Choose separate $t_j,d_j$ and put $k_j=k(t_j,d_j)$. Then
$$
 \Psi\ge \sum_j a_j\{t_j[h_j M-y-T(d_j)]-\ln(1+k_jx)\}.
$$
The variational inequality for the second term is averaged over labels and orientations. Only the expectations in that inequality need to be averaged.

Combining with (4), it suffices to check
$$
 \begin{aligned}
  (CL/b)(1-Z)&\ge \sum_j a_j t_j[1+h_j(v-r_0)Z],\\
  0&< (CL/b)(x+b-P)+
     \sum_j a_j\{t_j[h_j bv-T(d_j)]-\ln(1+k_jx)\}
               \quad(0\le x\le P-b).
 \end{aligned}                                                       \tag{9}
$$
Indeed these would imply $p>P$.

## 5. Interval verification and all smaller sizes

| Range of $L$ | $\beta$ | $r_0$ | $t_1$ | $d_1$ | $t_2$ | $d_2$ |
|---|---:|---:|---:|---:|---:|---:|
| 16 to 22 | .70 | .30 | 8 | .41 | 4.5 | .49 |
| 22 to 28 | .755 | .30 | 9.1 | .405 | 5.6 | .46 |
| 28 to 31.50 | .79 | .30 | 10 | .403 | 6.5 | .44 |
| 31.50 to 32.24 | .806 | .293 | 10.47 | .404 | 6.97 | .438 |

The [checker](check.py) covers these intervals in steps of $0.02$. Test (3), (7) and the first line of (9) at the adverse endpoints. In the second line take the largest $L$ in the linear term, since $x+b-P\le0$. Use the larger endpoint value of each log-convex $T(d_j)$. Bound $k_j$ above by dropping $e^{-\lambda d_j}$ in its denominator and using that $\lambda/(\lambda d_j-1)$ decreases when $\lambda d_j>1$. After these replacements the expression is convex in $x$. Its tangent at any test point suffices if positive at both endpoints. The code chooses the point by bisection, rounds log values upward, and uses the exact derivative for the rational values of the inflated $k_j$.

Exponentials at nonnegative arguments use 60 Taylor degrees and a geometric tail. For negative arguments use the reciprocal of the positive partial sum. Logarithms are reduced to $[1,2]$ and evaluated with the first 16 terms of the odd series for twice the inverse hyperbolic tangent and a geometric remainder. All further rounding in the comparison is upward at the stated upper bounds.

The checker also proves $14\ln10<32.24$. If $0<L<16$, take $\lceil16/L\rceil$ disjoint Cartesian copies of $F$. Their product is union-closed, has the same maximum frequency and has log size in $[16,32)$. The one-row case has $p=1$. This covers every size in the theorem.

First run the [ordered certificate and its prerequisites](../ordered.md#3-from-conditional-scores-to-counts). Then run `python3 -IB check.py` here and compare with [the output](checked.txt). This last computation verifies only the scalar comparisons of this note.
