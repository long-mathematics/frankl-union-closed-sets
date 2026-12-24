# Revealing one omitted point and bounding the number of columns

[Asymptotic correction](rate/) · [New frequency estimate](../../../research/frequency/core-margin/joint/bands/tail/) · [Earlier all-size argument](../all-sizes/) · [Scalar checks](check.py) · [Output](checked.txt) · [Research log](../../../research/ongoing.md)

**Computer-assisted research draft, 23 December 2026.** This argument uses the proposed labelled frequency bound and the earlier finite calculations below. Independent mathematical review is pending.

Write $m$ for the number of distinct sets in a finite union-closed family $F$ with nonempty union, $n$ for the number of distinct nonzero incidence columns and $L=\ln m$. Put
$$
              b=\frac{11228676}{27779183},\qquad P=b+\frac{.01}{L}.
$$
In every strict counterexample we obtain
$$
 \boxed{\quad m>1+\left(1+\frac1{1-2P}\right)n
        >1+\frac{33101014}{5321831}n>1+6.21985440725n .\quad}       \tag{1}
$$
For example, at 521 members this permits at most 82 distinct nonzero columns. No minimality is required.

The main step is a general deletion result. A random label specifies one point omitted by a row. This keeps the input uniform within a union-closed family at every label. The labels also reveal information about an independent union even when the two inputs are hidden.

## 1. Robustness under deletion

Keep one representative of each distinct column. Call a column maximal if no other support strictly contains its support. Suppose $L\ge40$ and every point is in **at most** half the rows. Let $E$ be any nonempty subfamily, $N=|E|$, and put $\varepsilon=.0005/L$. Suppose for every maximal point $i$,
$$
         |\{X\in F\setminus E:i\notin X\}|\le\varepsilon N.          \tag{2}
$$
Then some point occurs in **more than $PN$ rows of $E$**. In particular $E$ need not be union-closed.

Assume to the contrary that all frequencies on $E$ are at most $P$. Write $U,U_0$ for uniform counting on $F,E$. Over probability weights $w_i$ on the maximal points minimize
$$
                  \mathbb E_U(1-S)^2,\qquad S(X)=\sum_{i\in X}w_i .
$$
A minimizer exists by compactness. Give each row mass proportional to $1-S(X)$, obtaining a law $\mu$. The normalizer is positive by the half cap. Differentiating toward point mass at any maximal $i$ shows that its $\mu$-frequency is at most $R=\mathbb E_\mu S$, with equality at every positive weight by averaging. Every other column is dominated by a maximal one.

Draw label $I=i$ with probability proportional to $w_i|F_i|$, where $F_i$ consists of all rows of $F$ missing $i$. Draw $X$ uniformly from $F_I$. This has exactly law $\mu$. Draw an independent copy $(J,Y)$ and put $W=X\cup Y$. Write
$$
             M=H(X\mid I)\ge L-\ln 2,\qquad D=L-H(W\mid I,J).
$$
Each $F_i$ is union-closed and has at least $m/2$ rows. All union products lie in $F$. Hence the [arbitrary-cap transfer](../../../research/frequency/core-margin/projections.md#1-arbitrary-pooled-frequency) with the [updated labelled constants](../../../research/frequency/core-margin/joint/bands/tail/#6-global-conclusion) gives
$$
 \nu D\le L-f(R)M,\qquad \nu=\frac{889}{1389},\qquad
 f(R)=
 \begin{cases}
 (1+\delta)(1-R)/.5958 & R\le .4042,\\
 2-R/b & R\ge .4042,
 \end{cases}
 \qquad \delta=\frac{817}{27780000}.                               \tag{3}
$$

## 2. Variance from the choice of label

Put $r=P+2\varepsilon=b+.011/L$, $A=\mathbb E_{U_0} S\le P$ and $d=r-R$. By (2) the sum of $1-S$ over the discarded rows is at most $\varepsilon N$. Thus
$$
 \mathbb E_{U_0}(S-R)(1-S)\ge-\varepsilon,\qquad
     \operatorname{Var}_{U_0} S\le (1-A)(A-R)+\varepsilon.
$$
Since $1-A>1/2$, this implies $R\le r$, so $d\ge0$. Using $r<.4045<1/2$ and $d\le r$,
$$
 \begin{aligned}
 \mathbb E_{U_0}(S-r)^2
 &\le (1-r)d+(r-A)(d-(1-r))+\varepsilon
 \le (1-r)d+\varepsilon,\\
 \operatorname{Var}_{\mu} S
 &\le \mathbb E_\mu(S-r)^2
 \le\frac{\mathbb E_{U_0}(S-r)^2+\varepsilon}{1-A}
 \le d+.00005 .                                                    \tag{4}
 \end{aligned}
$$
The second line uses $(S-r)^2\le1$ on the discarded rows.

Both branches of $f$ have negative slope of magnitude at least $1.67$, and they agree at $.4042$. Thus $f(R)\ge1-(r-b)/b+1.67d$. In (3) use $L-M\le\ln 2$, $M\le L$ and $M\ge40-\ln2$. We get
$$
                  \nu D<.722-65d.                                 \tag{5}
$$
In particular $d<.012$ and $.392<R\le r<.4045$.

## 3. Two contributions to the output divergence

First, $D=D_{\rm KL}(\mathcal L(W)\Vert U)+I(W;I,J)$. Independence of $I,J$ implies $I(W;I,J)\ge I(W;I)+I(W;J)$. For every label $i$ of positive probability the bit $W_i$ has mean $R$ given $I=i$, and mean $2R-R^2$ unconditionally. Data processing for each label followed by binary Pinsker gives
$$
        I(W;I,J)\ge 2D_{\rm KL}(\operatorname{Ber}(R)\Vert
                \operatorname{Ber}(2R-R^2))\ge4R^2(1-R)^2>.225.     \tag{6}
$$

Second, use the variational inequality for divergence against $U$ with test
$$
              T(v)=5.5(v-r)-22(v-.85)_+ .
$$
For $0\le v\le1$ we have both bounds
$$
 e^{T(v)}\le 1+5.5(v-r)+42(v-r)^2,\qquad
 e^{T(v)}\le 1+72(1-v).
$$
Up to $.85$ the first bound follows since $(\exp(5.5u)-1-5.5u)/u^2$ increases by Taylor's integral formula, and $u\le.85-.4042$. Beyond $.85$ the exponential decreases while the polynomial increases. For the second bound use the maximum at $.85$ below that point, and convex interpolation from $.85$ to $1$ above it, using $T(1)<0$. Apply the first estimate on $E$ and the second on the discarded rows. By $A\le r$, (2) and (4),
$$
            \ln\mathbb E_U e^{T(S)}\le42(1-r)d+114\varepsilon
                                       \le 26d+.002.               \tag{7}
$$

It remains to lower-bound the expected test. On the weighted points $\mathbb E S(W)=2R-R^2$, so $\mathbb E S(W)-r>.2407-1.22d$. Also $S(W)\le S(X)+S(Y)$. The sum on the right has mean $2R$ and variance at most $2d+.0001$ by independence. Set $h=.041+2d\le.85-2R$. Using $2x_+=x+|x|$ and Cauchy–Schwarz on the centered sum minus $h$ gives
$$
          2\mathbb E(S(W)-.85)_+\le\sqrt{2d+.0001+h^2}-h .
$$
Bound the root by $B(d)=(2d+.0001+h^2+t^2)/(2t)$ at $t=.135$. By (6), (7) and the variational inequality,
$$
           D>5.5(.2407-1.22d)-11(B(d)-h)-26d-.002+.225 .
$$
Multiplying the right side by $.64$ and adding $65d-.722$ gives a concave quadratic greater than $.034$ at both $0$ and $.012$. Since $\nu>.64$ and $D\ge0$, this contradicts (5), proving the deletion result.

## 4. Applying it at every size

Suppose now that $F$ is a strict counterexample. Remove the top and the largest row $M_i$ omitting each point $i$. They exist by union closure, and $M_i$ misses $j$ exactly when the support of $j$ is contained in that of $i$. The rows are distinct and each maximal column is missing from just one removed row. Thus $N=m-n-1$, $N\ge(m-1)/2$, and the highest residual frequency is
$$
                       P_0=\frac{mp_*-n}{N}
                            \le\frac12-\frac n{2N},
$$
where $p_*$ is the largest frequency on $F$.

If $L\ge40$, then $N\ge 2000L$ by monotonicity of $(\exp L-1)/L$ and the check at 40. Thus (2) holds and $P_0>P$. For the remaining sizes:

* The [401-set result](../../../research/finite401/) gives $m\ge401$ and the [previous linear bound](../all-sizes/) gives $m>6n+1$. Hence $N>5(m-1)/6>e^{5.7}$ and $P<.406$.
* On $5.7\le\ln N\le9$, [Appendix A](../frankl_general.md#appendix-a-a-shorter-range-for-the-residual-entropy-estimate) with cap $.406$ excludes $P_0\le.406$. The only change is the initial cap as in the earlier linear proof. The new checker runs both endpoint tests.
* For $9\le\ln N\le40$, the [weighted-pairs tests](../../frankl_entropy.tex) in §§6–7 exclude $P_0\le.4167$. The slope assumption there supplies this cap. The only additional bound on the deleted fraction in the tests is $(n+1)/N\le 1-2p+1/N$, which follows from $p\le P_0$ for the tilted frequency $p$ and the displayed inequality for $P_0$.

Thus always $P_0>P$. Rearranging $n/N<1-2P$ proves (1).

## Verification

Run the [previous checks](../all-sizes/#4-verification), including the weighted-pairs calculation and the 401-set dependencies, and the [new frequency replay](../../../research/frequency/core-margin/joint/bands/tail/#7-replay). Then from this directory run

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The new checker uses exact fractions, rational upper and lower exponential bounds, and the original short-interval verifier. The comparison of both endpoints of the concave quadratic covers the entire remaining range. This verification addresses the arithmetic. The entropy inequalities and the mathematical implications require review.
