# A proposed 203-set lower bound for Frankl counterexamples

Research draft for independent review · 12 December 2026

**Claim.** If a union-closed family of distinct finite sets has nonempty union and every element belongs to strictly fewer than half its members, it has **at least 203 members**, counting the empty set if present.

**Scope.** With the empty member present and at least 16 distinct nonzero incidence columns, this calculation excludes every odd size through 201. The [proof guide](../README.md) covers the other grounds.

**What to run.** From this directory, run

```sh
sha256sum -c SHA256SUMS
python3 -IB check.py
python3 -IB audit.py
```

Only Python 3.10 or newer and the checksum utility are needed. The two JSON files give a covering by scalar inequalities. The verifier covers all possible real parameters within each cell and recomputes the bounds from integers. The two trees have 74 and 110 tests respectively. They apply to all families simultaneously. No family enumeration enters the proof. The audit is a separate diagnostic.

## 1. Reduction and dependencies

Take a smallest strict counterexample. If its size is even, delete an inclusion-minimal member. This preserves union closure and strict failure. The top survives since a failure must have at least three members. So the size is odd, say $m=2n+1$. If the empty member is absent replace a minimal member by it, retaining the size and decreasing degrees weakly. Merge points with identical nonzero incidence columns. This preserves every distinct row. Apply the following dichotomy **after** these changes.

* At most 15 columns. Use the [fifteen-column proof and selected certificates](../README.md#which-fifteen-column-cases-count).
* At least 16 columns. The rest of this note is independent of the earlier finite-size calculations. We extend the [repository weighted-pair argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/62d5593e19d0b20367ea43753314adff1bd528ea/entropy/frankl_entropy.tex). The new ingredients are a quadratic tilt, a shared second moment on both sides of the entropy test, a correction from sixteen large rows and a weighted triangle-free graph argument.

Write $M_i$ for the union of all rows missing point $i$. This row belongs to the family. It omits $j$ exactly when the column of $j$ is contained in that of $i$. The $M_i$ are distinct, proper and nonempty, the last because at least $n+1$ distinct rows miss each point. For a point maximal in the column order, only its own $M_i$ omits it. Including the top gives degree at least the number of distinct columns. Thus $n\ge16$ and $m\ge33$.

Take nonnegative weights of sum one supported on the maximal points and set $S(A)=\sum_{i\in A}w_i$. For **any** choice of sixteen of the rows $M_i$,
$$
 \sum_{\text{chosen }M_i}(1-S(M_i))\le1. \tag{1}
$$
Each positive weight is lost at most once. These rows, the top and the empty member are eighteen distinct rows.

## 2. A law that keeps the second moment

Use natural logarithms. Let $U$ be uniform on the rows, $L=1.65$, $K=2.5$ and $F(s)=\exp(-Ls-Ks^2)$. Minimize
$$
 E_U\int_{S(A)}^1 F(t)\,dt
$$
on the weight simplex. Compactness gives a minimum. Define
$$
 h=E_U F(S),\qquad \nu(A)=U(A)F(S(A))/h,\qquad
 p=E_\nu S,\quad W=E_\nu S^2 .
$$
A derivative toward each maximal point gives marginal at most $p$ under $\nu$. Every other point is dominated by a maximal one. The weighted average is $p$, so every active point (positive weight) has marginal $p$. Since $F$ is decreasing, $p\le E_U S\le n/m<1/2$. Also $p^2\le W\le p$, and by Jensen
$$
 h\ge E_U e^{-(L+K)S}\ge e^{-(L+K)/2}>1/8.
$$
In particular
$$
 \mathsf H(\nu)=\log m+\log h+Lp+KW. \tag{2}
$$

Let $Z=X\cup Y$ for independent $X,Y$ of law $\nu$. Write $q=1-p$, $\phi=(1+\sqrt5)/2$, $\lambda=\phi q$ and $G=\mathsf H(Z)-\lambda\mathsf H(\nu)$. For **any** list of active bits, $G$ is at least their output entropy minus $\lambda$ times their input entropy. Read these bits first in the entropy chain rule. For each remaining bit condition its output on both input histories. The conditional absence probabilities $a,b$ are independent and identically distributed with mean at least $q$. By [Chase and Lovett, Corollary 3.2](https://arxiv.org/pdf/2211.11689), binary entropy satisfies
$$
 H_2(ab)\ge\tfrac\phi2\{aH_2(b)+bH_2(a)\}.
$$
Averaging proves the assertion, since conditioning on both histories gives at most the entropy conditioned on output history. The empty list gives $G\ge0$.

## 3. A distance, its second moment and a triangle

For active $i,j$ put $d_{ij}=p-\Pr_\nu(i,j\in X)$. This is half the disagreement probability. Let $D=\max d_{ij}$ and let $T=d_{ij}$ for independent indices of law $w$, allowing repeats. Then
$$
 E T=p-W,\quad E S(Z)=2p-p^2,\quad E S(Z)^2=p^2+2qW+E T^2. \tag{3}
$$
Indeed the output joint presence probability is $1-2q^2+(q-d_{ij})^2$. Initially use $E T^2\le D(p-W)$.

For the pair attaining $D$, put $a=(q-D)^2$, $b=q^2-a$, $c=1-a-2b$. If $H$ denotes entropy of a probability vector, the preceding chain argument gives
$$
 G\ge g(p,D)=H(a,b,b,c)-\lambda H(q-D,D,D,p-D). \tag{4}
$$
This includes repetitions when $D=0$.

Here is the additional restriction that is decisive near 199. At a threshold $C_0$ join active points when $d_{ij}>C_0$. If this graph is triangle-free, its ordered edge mass under $w\otimes w$ is at most $1/2$. Indeed the weighted degrees at the ends of an edge sum to at most one. Multiplication by the endpoint weights and summation gives twice the mean squared degree at most the mean degree. Jensen gives the assertion. For $C_0\le D$ it follows that
$$
 E T^2\le C_0(p-W)+\tfrac12 D(D-C_0). \tag{5}
$$
Use $T(T-C_0)\le0$ off edges and $\le D(D-C_0)$ on edges.

If a triangle exists, reveal its three bits first. The next table gives certified **lower bounds on $1000G$** whenever all three distances are at least the column threshold and at most $0.350$.

| Range of $p$ | .270 | .275 | .280 | .285 | .290 | .295 | .300 |
|---|---:|---:|---:|---:|---:|---:|---:|
| .365–.390 | 13 | 19 | 26 | 34 | 45 | 57 | 72 |
| .390–.400 | 11 | 16 | 22 | 30 | 39 | 50 | 63 |
| .400–.415 | 9 | 14 | 19 | 26 | 34 | 43 | 54 |

The rows are nonincreasing down each column. Bounds from a later row thus remain valid over preceding rows. In each distance interval where triangles are used, consider the first threshold up to the left endpoint at which the graph is triangle-free. Use (5) there and the entropy bound at the preceding threshold, or zero if there is none. If all these graphs contain triangles, use the last entropy bound and the original moment estimate. This covers all graphs without listing them.

## 4. One inequality for each parameter cell

Choose a real price $f(s)=c+As-Bs^2$ with $B\ge0$. Relative entropy against the law proportional to $e^{f(S)}U$, followed by $e^x\ge1+x$, gives
$$
 1+\lambda\mathsf H(\nu)+G-\log m+c+A(2p-p^2)
       -B[p^2+2qW+R]\ \le\ E_U e^{f(S)}, \tag{6}
$$
where $R$ is any of the applicable upper bounds for $ET^2$. Closure puts $Z$ in the family.

For $t,r\ge0$ and real $z,u,v$, put
$$
 J(s)=e^{f(s)}-ts-(z+us+vs^2)F(s),\quad
 c_0=\max_{[0,1]}J,\qquad c_2=\max_{[0,1]}(J(s)-r(1-s)).
$$
By (1), the empty and top scores, and the exact tilted moments,
$$
 E_U e^{f(S)}\le
 h(z+up+vW)+\frac{nt+(m-18)c_0+16c_2+J(0)+J(1)+r}{m}. \tag{7}
$$
In particular $W$ in the upper bound is the **same** $W$ as in (2) and (3). Replacing its appearances by separate worst cases loses information. The checker proves the left side of (6) strictly greater than (7) in every cell. It reserves an additional $10^{-8}$ of slack before comparing.

## 5. Checking the table of triangle gains

The procedure in `triangle.py` uses the five variables $(p,d_1,d_2,d_3,y)$, where $d_i$ is the distance on the opposite edge and $y$ is the input probability of three ones. In order of empty, singleton $i$, doubleton missing $i$, full, the input probabilities are
$$
 a_0=1-\sum d_i-y,\qquad a_i=d_j+d_k-p+y,\qquad
 a'_i=p-d_i-y,\qquad a_3^*=y.
$$
By squaring exclusion probabilities, the outputs in the same order are
$$
 a_0^2,\qquad (q-d_i)^2-a_0^2,\qquad
 q^2-(q-d_j)^2-(q-d_k)^2+a_0^2,\qquad 1-3q^2+\sum(q-d_i)^2-a_0^2.
$$
Sort the three distances by relabeling. Nonnegativity gives $0\le y\le\min(p-d_3,1-\sum d_i)$. These restrictions and interval emptiness are the only pruning needed before entropy bounds.

Write $\eta(x)=-x\log x$ with $\eta(0)=0$. For each affine input probability upper bound $\eta$ by its tangent $t-(1+\log t)x$ at a positive reference near the box center. Multiply their sum by $-\phi q$, using an upper bound on $\phi$ since the tangent sum majorizes nonnegative entropy. Keep the constant and linear parts. Bound the remaining product of deviations by the product of their absolute radii.

For each output probability, expand the listed squares at the center. A square with center argument $x$ and argument radius $b$ varies by at most $(2|x|+b)b$. Sum these radii, clip to $[0,1]$ and use the lower chord of $\eta$ there. Combine the chords before bounding variation. A square with net coefficient $a$ contributes its constant and linear terms and at least $\min(0,a)b^2$ from the remainder. Subtract the absolute linear coefficients times the corresponding radii. The result bounds the entropy gain below throughout the box. Bisect until the requested bound holds or report failure. The integer arithmetic in `bound` uses products on a common fourth power of the fixed-point scale.

## 6. Checking continuous parameter coverage

The two trees start from $0\le p,W\le1/2$ and $1/8\le h\le1$. Internal nodes give a coordinate to bisect and both children. The checker reconstructs all endpoints in thousandths. A skipped cell must violate $p^2\le W\le p$. Each test stores a mode and $10^8$ times $(c,A,B,t,z,u,v,r)$. Floating point linear programs suggested the coefficients. Neither their optimality nor the discovery implementation is used. All odd integers in the stated ranges are checked.

**Score envelope.** On the grid of step $1/N$ evaluate $J$ with upper rounding. For $E$ the largest grid value of $e^f$, its continuous maximum is at most $E\exp(B/(4N^2))$ by quadratic interpolation. A lower bound for $J''$ and $(J-r(1-s))''$ is $-D_0$, where
$$
 D_0=2B E\exp(B/(4N^2))+2|v|+14(|u|+2|v|)+54(|z|+|u|+|v|).
$$
Indeed $F\le1$, $|F'|\le7$, $|F''|\le54$. Add $D_0/(8N^2)$ to each grid maximum by the chord inequality. The endpoint values are bounded separately. The script tries successively finer grids as needed.

**Interpolation of the test.** The difference of (6) and (7) is affine in $W$, concave in $h$, and before the gain has quadratic coefficient $-A-B-\phi L$ in $p$. Subtract its positive part times the squared cell width divided by four. The dependence on $D$ is affine or concave in each moment branch. Thus tensor products of endpoint chords bound the difference below with this correction. Mode zero takes $G\ge0$ and checks $D$ from zero to the upper endpoint of $p$, even at artificial corners with $W>p$. It uses the affine expression $D(p-W)$ as a function on this larger box.

**Pair bonus.** In pair mode $0.330\le p\le0.480$. For $D\le0.230$ zero suffices. For $0.230\le D\le0.480$ check the mesh of step $0.001$ in $p,D$. Extend the input term $\eta(p-D)$ by its upper tangent at $0.020$ for smaller arguments. This gives a lower estimate for (4) on its physical domain and a smooth extension across artificial corners. The two pure second derivatives of the resulting gain are bounded above by 200. Indeed $q-D\ge0.04$, all output cells are at least $0.0016$ (in particular $c\ge1-2(0.67)^2$), and their pure second derivatives have magnitude at most 2. Discarding negative curvature of $\eta$ costs at most $4\cdot2\cdot6$ from the output derivatives. The input reciprocal terms cost at most $1.1(25+2/0.23+50)$ and the derivative of $\lambda$ costs at most $2\phi\cdot 4$ since the relevant log ratio has magnitude below 4. The tangent joins with continuous first derivative. Thus subtract $2\cdot200\cdot0.001^2/8=0.00005$ at mesh nodes. Grid products such as $D(D-C_0)/2$ are exact at the chosen scale.

**Combining gains.** A cell may use both (4) and a constant triangle lower bound $G_0$. The function `prove` finds a single convex combination of these two lower estimates giving strict positivity at all four $p,D$ corners of that mesh rectangle. This validates interpolation even when the stronger bound switches inside it. The combination can be chosen separately at each $W$ endpoint because both gain bounds hold simultaneously, independently of $W$. Every qualifying triangle branch must pass. Any uncovered cell raises an error.

**Numerical enclosures.** The scale is $S_0=10^{16}$. Integer products and divisions round in the required direction. For exponentials reduce by $1024$, use the degree-18 Taylor sum with remainder below $3/19!<1/S_0$, then square ten times. Use reciprocals for negative arguments. For logs reduce by powers of two and evaluate $2\operatorname{atanh}t$ through degree 35 with $0\le t\le1/3$. The remaining tail is below one scale unit. The lower sum is within 100 units on $[1,2]$. Rounding $t$ costs at most three units, rounding $t^2$ and the Horner operations costs at most five units per stage before geometric discount by $1/9$. The same bound applies to the stored lower $\log2$. At most 54 doublings are needed. Padding by 10,000 units bounds log and entropy errors, including multiplication by an argument in $[0,1]$. For negative arguments of the extended tangent the upper log endpoint is used. In the score bounds all grid squares and tilt exponents are exact at this scale.

The two finite checks and the table use only integer arithmetic. The separate audit compares the OR formulas with direct ordered pairs in 745 rational laws, checks the omission identity on 1,807 families, and samples numerical enclosures with high-precision decimal arithmetic. It is a diagnostic. The proof relies on the inequalities and exhaustive coverage above. Independent mathematical review of these and of the earlier fifteen-column dependency remains important.
