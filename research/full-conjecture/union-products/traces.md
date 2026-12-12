# Eliminating two coordinates and the limit of a trace test

Research draft · 12 December 2026 · [Two-family equivalence](equivalence.md) · [One-sided splits](splits.md) · [Exact checks](trace_checks.txt)

**Two-coordinate descent.** In a smallest counterexample with $n$ points, **every occurring point** has a partner such that conditioning on the pair and erasing it gives a strict violation of the [averaged product inequality](equivalence.md) on $n-2$ points. This is a distribution on at most four union-closed families. It need not be a single ordinary counterexample on fewer points.

The proof gives a quantitative gain from negative correlation. There are also tests for erasing larger sets of points. The last section shows why negative pair correlations alone cannot justify a third erasure. We construct a union-closed example with three deficient points and all three pair correlations negative where the product comparison reverses for the triple. It has abundant exterior points.

## 1. The trace quantity

For a finite uniform union-closed family $F$ write $X,Y$ for independent uniform members. On a set $S$ of points let $\pi$ be the law of $X\cap S$, and $\nu$ the law of $(X\cup Y)\cap S$. Define
$$
        D(S)=\sum_{s:\pi_s>0}(\pi_s-\nu_s)\ln\pi_s .
$$
Union closure ensures that $\nu$ is supported on the same traces. The fibre $H_s$ consists of the rows with trace $s$, with $S$ erased. Each is union-closed. For $s,t$ independently drawn from $\pi$ put
$$
          L=\mathbb E\ln|H_s|,\qquad J=\mathbb E\ln|H_s\vee H_t|,
$$
where $H_s\vee H_t$ consists of distinct unions. The [fibre comparison](README.md#2-a-test-using-fibres) gives
$$
                 L-J\ge D(S),                                      \tag{1}
$$
since $H_s\vee H_t\subseteq H_{s\cup t}$ and $|H_s|=|F|\pi_s$. Equality holds if and only if every one of these product inclusions is equality. Each remaining point has the same mean frequency in the law of the fibres as in $F$.

In particular if all remaining frequencies are at most half and $D(S)>0$, this law violates $J\ge2(1-P)L$, where $P$ is the maximum mean frequency. If there is no remaining point then $L=J=0$ already makes $D(S)>0$ impossible.

## 2. A two-bit inequality

Let $x,y$ be the probabilities of the two points, and $c$ their joint probability. Write $t=xy-c$ and
$$
       g(x)=x(1-x)\ln((1-x)/x).
$$
For $0<x,y<1$, all four probabilities positive and $t\ge0$, we have
$$
 \boxed{\quad D(S)\ge g(x)+g(y)+t+\frac{t^2}{2xy} .\quad}           \tag{2}
$$
The bound is strict if $t>0$. The single-point quantity is $g(x)$.

**Proof.** Hold the marginals fixed and move $t$ up from zero. Denote the probabilities of $00,10,01,11$ by $u,a,b,c$. Thus $c=xy-t$, $a=x-c$, $b=y-c$, $u=1-x-y+c$, and $ab-uc=t$. In this order
$$
 \pi'=(-1,1,1,-1),\qquad
 \nu=(u^2,a(2u+a),b(2u+b),2c-c^2+2ab),\qquad \nu'=2u\pi'.
$$
At independence $D(0)=g(x)+g(y)$, writing $D(t)$ for the two-bit expression. Also $D'(0)=1$. Indeed $\sum\pi'_j\ln\pi_j=0$ there, and the remaining derivative is $-\sum_j\nu_j\pi'_j/\pi_j$. The four ratios factor as products of the two single-bit ratios, which differ by one in each coordinate.

Putting $K=\ln(uc/(ab))\le0$ and $M=1/u+1/a+1/b+1/c$, differentiation gives
$$
\begin{aligned}
 D''(t)&=-2K+(1-4u)M+\sum_j\nu_j/\pi_j^2\\
       &=-2K+\frac1u-2+(1-2u)(1/a+1/b)+\frac{3-2u}c+\frac{2t}{c^2}.
\end{aligned}
$$
If $u\le1/2$ the second line is at least $2/c$. If $u>1/2$, use $1/a+1/b\le(1-u-c)/(uc)$ in the negative term. The terms other than $-2K$ and $2t/c^2$ now sum to at least $1/(uc)$. In either case $D''(t)>1/(xy)$ throughout the interval. Integration gives (2).

**Application.** Suppose $F$ is a strict counterexample of minimum size among families containing the empty set. Choose any occurring point of frequency $x$. The subfamily avoiding it is union-closed, smaller and has more than one member. It therefore has a point of conditional frequency at least half. For that second point the original frequency $y$ is strictly below half, so $t=xy-c>0$. The empty set and the full union ensure $u,c>0$, and $ab>uc$ gives $a,b>0$. Thus (2) gives $D(S)>0$ and proves the claimed descent by (1).

There is a further option. The $00$ fibre contains the empty set, and adjoining its rows preserves every fibre. As long as it has more than one member, one may apply the [stable split](splits.md#4-splitting-distributions-and-a-descent-by-stable-families) there using minimality. This retains the gain in (2) and increases $L-J$ further. The new splits are local to that fibre.

## 3. Two ways to test larger traces

**Conditional frequencies.** Let $i$ be a further point of frequency $0<p<1$, let $s=X\cap S$, $t=Y\cap S$ and set $f_s=\Pr(i\in X\mid X\cap S=s)$. Write $h$ for binary entropy in nats. Then
$$
 D(S\cup\{i\})-D(S)\ \ge\
 p\left(\mathbb E[-\ln f_{s\cup t}\mid i\in Y]-\mathbb E h(f_s)\right). \tag{3}
$$
Indeed, in the output cross entropy the new bit is charged against the conditional probabilities at $s\cup t$. When $i\notin Y$ its conditional law given $s,t$ and this event is Bernoulli with parameter $f_s$. Its cross entropy is at least $h(f_s)$. When $i\in Y$ the bit is forced to one. Subtract the input entropy increment $\mathbb E h(f_s)$, using independence of $s$ and the event $i\in Y$.

In particular, if $\mathbb E[f_{s\cup t}\mid i\in Y]\le p$ the increment is at least
$$
            g(p)+p\big(h(p)-\mathbb E h(f_s)\big)
$$
by Jensen's inequality. The condition holds if $f_s$ is nonincreasing under inclusion of occupied traces, since $s$ is independent of the second row. Starting at the empty trace, the test allows any successive choices meeting the condition.

**Log-submodular trace counts.** Suppose every trace occurs, and $s\mapsto\ln\pi_s$ is submodular, meaning that each increment for adding a point is nonincreasing as the base grows. Put $p_i=\Pr(i\in X)$ and $q_i=1-p_i$. For the two conditional laws of the other trace bits given bit $i$, denoted by $P_{i,0},P_{i,1}$, one has
$$
 D(S)\ge\sum_{i\in S}\left[g(p_i)+p_iq_i\,\mathrm{KL}(P_{i,0}\Vert P_{i,1})\right].  \tag{4}
$$
Here $\mathrm{KL}(P\Vert Q)=\sum_z P(z)\ln(P(z)/Q(z))$. In fact
$$
 \ln\pi_{s\cup t}-\ln\pi_s\le
             \sum_{i\in t\setminus s}\ln(\pi_{s\cup\{i\}}/\pi_s).
$$
Average, using independence. For each $i$ the event $i\in t\setminus s$ has probability $p_iq_i$, and the negative of the conditional mean log ratio is $\ln(q_i/p_i)+\mathrm{KL}(P_{i,0}\Vert P_{i,1})$. This proves (4) without needing the preceding conditional test on smaller projections.

## 4. Exact realization of trace proportions with all products full

**Realization theorem.** Given arbitrary positive integers $m_s$ for $s\subseteq S$, there is a union-closed family containing the empty row with exactly $C m_s$ rows over each trace $s$, for one positive integer $C$, such that
$$
                  H_s\vee H_t=H_{s\cup t}\qquad(s,t\subseteq S).
$$
Thus (1) is sharp at **every** rational trace law of full support if one knows only the proportions and allows extra points and a common scale factor. No bound on exterior frequencies is asserted.

Take positive rational factors $r_D=u_D/v_D$ in lowest terms such that
$$
                  m_s=\prod_{D\supseteq s} r_D .
$$
They exist by working in decreasing order of cardinality, dividing by factors already assigned to strict supersets.

For each $D$ take two disjoint new blocks carrying union-closed families of sizes $u_D$ and $v_D$, each including the empty and full rows. One can realize any size $b$ on $\lceil\log_2 b\rceil$ bits by using zero and the $b-1$ greatest binary masks. Bitwise OR never decreases a mask. A size-one factor uses an empty ground. All blocks for all factors are disjoint.

* On the first block allow the whole local family when $s\subseteq D$, and just its full row otherwise.
* On the second allow just the empty row when $s\subseteq D$, and the whole local family otherwise.

Take the Cartesian product of these choices for $H_s$, adjoining the trace $s$ to its rows to form the global family. In the first block the full row absorbs, and in the second the empty row acts as identity. A local family joined with itself is unchanged. Since $s\cup t\subseteq D$ exactly when both inputs are subsets of $D$, the desired identities follow blockwise. The number of rows over trace $s$ is $m_s\prod_D v_D$, and the empty row is present.

## 5. A triple with the opposite sign

For three marked points use the following counts per trace, before common scaling.

| Trace size | 0 | 1 | 2 | 3 |
| --- | ---: | ---: | ---: | ---: |
| Count for each trace | 50 | 59 | 50 | 58 |

The total is 435. Each frequency is $217/435$ and each joint pair frequency is $108/435<(217/435)^2$. After avoiding any one mark either other mark is at exactly half. After avoiding any two the last is at $59/109$. Thus every pair satisfies (2) with positive gain, and taking the third point even meets the conditional half-frequency rule on the all-zero fibre.

Yet on the triple the coefficients of $435^2D(S)$, grouped by trace size, give
$$
     435^2D(S)=19250\ln 50+48852\ln 59-13536\ln 50-54566\ln 58<0 .
$$
The [checker](check_traces.py) compares the integer powers directly. By Section 4 this yields $L-J<0$ for the triple itself. The same product identities also hold after retaining only a pair of marked coordinates, since the omitted third bit can realize every required output by taking the same bit in both input traces.

The construction uses 147 exterior bits with the binary-mask choice above. It has abundant points. For instance for any singleton $D$ the factor is $1711/1250$, and the first block is forced full on every trace outside the subsets of $D$. Such traces have total probability $326/435$. The example rules out a third automatic erasure from these local data alone. Any argument using the deficient frequencies of **all** exterior points has more information available.

## Verification

Run `python3 -IB check_traces.py | diff -u trace_checks.txt -` here. The [recorded checks](trace_checks.txt) include all 32,352 strictly negatively correlated positive two-by-two tables with entries at most 16, all products for 256 explicitly realized two-point profiles, multiplicative inversion on 6,561 three-point profiles and the triple sign. The large family is specified by factors. Its rows were not enumerated. These tests are supplemental to the proofs. This AI-assisted research draft needs independent review.
