# A smaller cutoff at height seven and a sharper bound at growing height

Research draft for review · 11 December 2026 · [Previous cutoff](cutoff.md) · [Exact checks](adaptive_checks.txt)

**Update.** The [collision and rank argument](collision.md) reduces the exponent at height seven to 80 and improves the coefficient for growing height.

Let $\mathcal F$ be union-closed with $m$ **nonempty** members and nonempty height at most $h\ge3$. Remove the empty member throughout. Suppose every point occurs in at most half the $m$ members. We prove
$$
\boxed{\quad h=7\quad\Longrightarrow\quad m<2^{360}.\quad}
$$
This improves the earlier exponent 3164. It applies to ordinary strict counterexamples because deleting the empty member preserves the weak upper bound of one half by integrality. It leaves a large finite problem at height seven.

More generally, with $L=\ln m$ and $M=2^{h-2}-1$,
$$
 L\le \frac{12}{5}+2M\big(2+\ln M\big). \tag{1}
$$
In particular $\log_2 m\le (1/2+o(1))h2^h$ as $h\to\infty$. This saves a factor of order $h$ in the exponent from the earlier uniform-threshold estimate.

The [mean version](#6-bounding-only-the-mean-chain-length) saves the same factor when only the average chain length is controlled. It also works for nonuniform inputs.

We use a different stopping threshold at each depth of a partition. At the last step the entropy loss is controlled by a bound on how often two different omission patterns can meet. We also bound the entropy error by a sum of squares over classes. All logarithms in the proof are natural.

## 1. The entropy cost of a partition

Let $X$ be a uniform member, and $C$ its class in any partition with class probabilities $w_c$. Write $K=H(C)$. Read the points in one fixed order, conditional on the label and previous bits. Write $Q_i$ for the conditional probability of absence of point $i$, $f$ for binary entropy and $Q'_i$ for the corresponding variable from an independent second input. Set
$$
 e_{ic}=\mathbb E[f(Q_i)\mid C=c],\quad
 z_{ic}=\mathbb E[Q_i\mid C=c],\quad
 u_{ic}=\mathbb E[Q_i{\bf1}_{Q_i<1}\mid C=c].
$$
Use subscripts $cd$ for expectations conditional on the ordered pair of labels. Set
$$
 G_{cd}=\sum_i\mathbb E_{cd} f(Q_i Q'_i),\qquad
 D(q,v)=vf(q)+qf(v)-f(qv),\qquad
 E_c=\sum_i\mathbb E_{cc} D(Q_i,Q'_i).
$$
Each $G_{cd}\le L$, by conditioning each bit of the union on both prior input histories. Also $\sum_i e_{ic}=\ln N_c$ for class size $N_c=mw_c$.

For $0\le q,v\le1$ the power series for the logarithm gives
$$
 D(q,v)=\sum_{j\ge1}\frac{q(1-q^j)v(1-v^j)}{j(j+1)} .
$$
In the unconditional expectation, each term after factoring out the coefficient is the square of a weighted mean over classes. Bounding it by the weighted mean of squares gives $\sum_i\mathbb E D(Q_i,Q'_i)\le\sum_c w_c E_c$. The two positive terms defining $D$ have total expectation at least $\sum_i\mathbb E f(Q_i)=L-K$, since each $\mathbb E Q_i\ge1/2$. Therefore
$$
 \boxed{\quad \sum_c w_c^2(L-G_{cc})\le K+\sum_c w_c E_c.\quad} \tag{2}
$$
Indeed the left side is at most $L-\sum_{c,d}w_c w_d G_{cd}$.

We use the following uniform bound with $\kappa=33/125$. Write $E_{ic}$ for the summand of $E_c$. Then
$$
 0\le E_{ic}\le\min(u_{ic}^2,\kappa u_{ic}). \tag{3}
$$
Each $q(1-q^j)$ is bounded by $q{\bf1}_{q<1}$, giving the square bound. For the linear one, restrict to $Q_i<1$ within class $c$, of probability $p$ and conditional mean $x$ (if $p=0$ the claim is immediate). Concavity of $q(1-q^j)$ and the series give $E_{ic}\le p^2 D(x,x)$. For $0<x<1$,
$$
 \frac{D(x,x)}x
 =\frac{1-x}{x}\big((1-x)\ln(1-x)+(1+x)\ln(1+x)\big)
 =x(1-x)\sum_{j\ge1}\frac{x^{2j-2}}{j(2j-1)}
 < \frac{33}{125}.
$$
For a short rational verification, bound each power after the first six by $x^{12}$ to get
$$
 \sum_{j\ge1}\frac{x^{2j-2}}{j(2j-1)}
 \le P(x):=\sum_{j=1}^6\frac{x^{2j-2}}{j(2j-1)}
   +x^{12}\left(\frac{1387}{1000}-\sum_{j=1}^6\frac{1}{j(2j-1)}\right).
$$
The full coefficient sum is $2\ln 2$. On each interval $[a,b]=[j/1000,(j+1)/1000]$, $0\le j<1000$, use $b(1-a)P(b)<33/125$. The [checker](check_adaptive.py) verifies these rational comparisons. This proves (3).

If the class was obtained by $d$ restrictions strictly decreasing the union of the candidate members, then
$$
 \sum_i u_{ic}\le h-1-d. \tag{4}
$$
Indeed follow any actual read in the class. Each absence when presence was possible strictly decreases the union of the compatible members. These unions are nonempty members by closure. Prepend the $d$ original strict decreases to obtain (4) on taking expectations.

## 2. The last two levels above a row

Suppose $d=h-3$. The class has at most two strict steps left between a member and its union. Two distinct nontrivial omission patterns on the class meet in at most one row. Otherwise the union of two different common rows lies below the union of each omission pattern, strictly below at least one because a pattern consists exactly of the class rows contained in its union. Starting at one common row strictly below their union and ending at the class union gives three strict steps.

Fix the class and abbreviate $N=N_c$. Keep only the first occurrence of each nondeterministic column pattern. Discarded reads have $e_{ic}=u_{ic}=0$. For nonnegative weights $b_i$ on the retained points put $S=\sum_i z_{ic} b_i$. Taking the second moment of the sum of the weights of absent points gives
$$
 S^2\le (\max_i b_i)S+\frac{(\sum_i b_i)^2}{N}. \tag{5}
$$
This includes the zero-weight case.

* Take $b_i=e_{ic}$. Then $S^2\le (\ln2)S+(\ln N)^2/N$. Since $\ln2<7/10$ and $(\ln N)^2/N\le4/\exp(2)<9/16$, we have $S<6/5$. Thus $G_{cc}\le 2S<12/5$.
* Take $b_i=E_{ic}/z_{ic}$. By (3), $b_i\le\kappa$ and $b_i\le u_{ic}$, so $\sum_i b_i\le2$ by (4). This gives $E_c^2\le\kappa E_c+4/N$, hence $E_c\le\kappa+2/\sqrt N$.

## 3. Thresholds that depend on depth

Set $b=h-3$. Choose fractions
$$
 1=\rho_0,\quad 0<\rho_{d+1}\le\rho_d/2\quad(0\le d<b),\qquad \rho_{b+1}=0.
$$
Start a class from all remaining rows, of probability $v$. At depth $d<b$, if some point occurs with positive probability and is absent on at least a fraction $\rho_{d+1}/\rho_d$ of the current candidates, restrict to those rows omitting the point and advance one step. Otherwise stop. Stop unconditionally at depth $b$. Output the current class of mass $w$, remove it, and repeat from the new residual rows. Each restriction strictly decreases the union and $w\ge v\rho_d$ at a stop of depth $d$.

Put $\gamma_d=1-2\rho_{d+1}/\rho_d$. For an early stop, every nondeterministic point is absent with probability less than $\rho_{d+1}/\rho_d$, so $G_{cc}\le 2\sum_i z_{ic}e_{ic}\le (1-\gamma_d)L$. For a stop at $b$, use Section 2. Hence for $A=L-12/5>0$,
$$
 L-G_{cc}\ge \gamma_d A.
$$

Let $F(x)=f(x)/x$ for $0<x\le1$. The label entropy is exactly $\sum_c v_c f(w_c/v_c)$ by the chain rule for successive classes. As $F$ is decreasing, this is at most $\sum_c w_c F(\rho_{d_c})$. Define
$$
 B_d=F(\rho_d)+\begin{cases}
 \kappa(h-1-d),&d<b,\\
 \kappa,&d=b.
 \end{cases}
$$
Combining (2)–(5) now gives
$$
 \sum_c w_c\big(A\gamma_{d_c} w_c-B_{d_c}\big)
 \le \frac4{\sqrt{m\rho_b}} . \tag{6}
$$
Indeed $\sum_c w_c/\sqrt{N_c}\le(m\rho_b)^{-1/2}\sum_c w_c/\sqrt{v_c}\le2/\sqrt{m\rho_b}$ by integrating $v^{-1/2}$ over the successive mass intervals.

## 4. The finite calculation at height seven

Use the following exact fractions in decimal notation.
$$
 (\rho_0,\rho_1,\rho_2,\rho_3,\rho_4)=(1,.49678,.23824,.10528,.03629).
$$
For $A_0=360\ln 2-12/5$ and $B=4.562$, each of the five depths satisfies
$$
 B\ge B_d,\qquad A_0(\rho_d-2\rho_{d+1})> B(1-\rho_d)+B_d+1/1000. \tag{7}
$$
The [rational calculation](adaptive_checks.txt) uses power series with a bounded tail for all logarithms.

Suppose $m\ge2^{360}$, so $A\ge A_0$. At each stop of depth $d$, (7) gives
$$
 A\gamma_d w \ \ge\ v A_0(\rho_d-2\rho_{d+1})
 > B(2v-w)-(B-B_d)+v/1000.
$$
Here $w\ge v\rho_d$, $v\le1$ and $B-B_d\ge0$. Multiply by $w$ and sum. Since $\sum w(2v-w)=\sum(v^2-(v-w)^2)=1$ and $\sum wv\ge1/2$, the left side of (6) is greater than $1/2000$. Its right side is smaller, a contradiction.

## 5. All heights

For (1) use $M=2^{b+1}-1$ and
$$
 \rho_d=\frac{2^{b+1-d}-1}{M}\quad(0\le d\le b).
$$
Then $\rho_d-2\rho_{d+1}=1/M$. The left gain $\sum_c A\gamma_{d_c}w_c^2$ is at least $A\sum_c w_c v_c/M\ge A/(2M)$. Also $F(x)\le1-\ln x$ and $\rho_d\ge2^{b-d}/M$, so $B_d\le1+\ln M+2\kappa$ using $\ln2>\kappa$. If $m\ge100M$ then (6) gives $A/(2M)\le1+\ln M+2\kappa+2/5<2+\ln M$. Otherwise (1) already follows from $L<\ln(100M)$.

## 6. Bounding only the mean chain length

For this section we can allow the empty member, counting **all** $m$ rows and still writing $L=\ln m$. Take any law of $X$ on the family with every occurrence probability at most half. Put $\Delta=L-H(X)$ and let $r$ be the expected maximum number of strict steps above $X$. For any $0<\epsilon<1$ we have
$$
 \boxed{\quad L\le \frac{4\exp(1)}{1-\epsilon}\,2^r
   \big(\Delta+1+\ln(1/\epsilon)+r\ln 2\big).\quad} \tag{8}
$$
For the uniform law, this implies
$$
 r\ge\log_2\ln m-\log_2\log_2\ln m-O(1)
$$
as $m\to\infty$, improving the coefficient of the second term from two to one. Use $\epsilon=1/2$ and consider $r\le \log_2\ln m$, since larger values already suffice.

**Proof.** Use the support of the law as candidates, measuring all fractions by probability. Section 1 still gives (2) with $\Delta$ added on the right because the conditional entropies sum to $H(X)-K$. Write $\bar d=\sum_c w_c d_c$ for the expected number of restrictions. The chain argument applied to each input gives
$$
 \bar d+\sum_c w_c\sum_i u_{ic}\le r.
$$

At each new class start, the remaining probability $v$ is known. Use a different sequence of fractions for that start. Put
$$
 R=r+2/\ln 2,\quad s=R+\log_2 v,\quad
 \lambda=(1-\epsilon)\frac{\exp(1)\ln2}{4}\,2^{-R},\quad
 a_d=\frac{\lambda}{v}(s-d)_+ \quad(d\ge0).
$$
Here $y_+=\max(y,0)$. Define $\rho_0=1$ and $\rho_{d+1}=(\rho_d-a_d)/2$. We claim
$$
 \sum_{d\ge0}2^d a_d\le1-\epsilon,\qquad
 \rho_d\ge\epsilon\,2^{-d}.
$$
If $s<0$ this is immediate. Otherwise write $s=t+f$ with $t$ an integer and $0\le f<1$. Then
$$
 \sum_{d\ge0} 2^d(s-d)_+
 \le 2^t\sum_{k\ge0}2^{-k}(f+k)
 = 2^{t+1}(1+f)\le\frac4{\exp(1)\ln2}\,2^s .
$$
The last bound follows by maximizing $(1+f)2^{-f}$. Since $2^s=2^R v$, this proves the first claim. The recurrence gives $2^d\rho_d=1-\sum_{j<d}2^j a_j$, proving the second.

With these fractions run the rule of Section 3 without any depth cap. The finite support guarantees termination, since a restriction strictly decreases the union. At every stop, $w\ge v\rho_d$ and $\gamma_d=a_d/\rho_d$ gives $L-G_{cc}\ge\gamma_d L$. Consequently
$$
 \sum_c w_c^2\gamma_{d_c}
 \ge\lambda\sum_c w_c (R+\log_2 v_c-d_c)
 \ge\lambda(R-1/\ln2-r)
 =\frac{1-\epsilon}{4\exp(1)}2^{-r}.
$$
The middle bound uses $\sum_c w_c \ln(1/v_c)\le1$ by integration over the mass intervals. This is why the remaining probability appears in the threshold.

Finally $K\le1+\ln(1/\epsilon)+\bar d\ln2$ from $w_c\ge v_c\epsilon\,2^{-d_c}$. By (3), $\sum_c w_c E_c\le\kappa(r-\bar d)$. Since $\kappa<\ln2$, combining these bounds with the modified (2) proves (8).

## Verification and scope

Run `python3 -IB check_adaptive.py` in this directory. The [exact checks](adaptive_checks.txt) also test the stopping and omission rules and the entropy accounting on small families. They do not formally verify the mathematical proof. The argument uses no external conjectural inequalities. It gives no exclusion for unbounded height at arbitrary size.

This draft and the accompanying program were prepared with AI assistance for independent review.
