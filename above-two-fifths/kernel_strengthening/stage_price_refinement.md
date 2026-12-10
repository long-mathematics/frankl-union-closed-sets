# A refinement of the published certificate to 0.38509156

Research derivation, 4 December 2026.

## Statement and verification status

The certificate estimates in Asaka Astronage, *A strict 38.50905% frequency
bound for union-closed families*, Hexagon 2612.00374v1, imply the stronger
statement

```math
\boxed{\max_{x\in\bigcup\mathcal F}
  \frac{|\{A\in\mathcal F:x\in A\}|}{|\mathcal F|}
  >\frac{9627289}{25000000}=0.38509156.}
```

Here $`\mathcal F`$ is any finite union-closed family containing a nonempty
member. Thus the universal maximum-frequency infimum is at least 0.38509156.

This is a paper-level corollary of the published certificate, not a new Lean
formalization. Its new finite checks use exact rational and integer arithmetic
in `verify_stage_price_refinement.py`. That verifier reads the adjoining
`stage_price_source_extracts.json`, containing verbatim packed-table lines
from the author's public Lean repository at commit
`67375c795007517d947ea4bf97e092bfc8dc4fb9`. It decodes the data and verifies
all affine bounds used below. The original large certificate, its analytic
soundness results, and its aggregate floors are assumed as published.

This improves the formalized headline 0.3850905 by 0.00000106. It remains
below the author's later unrefereed claims 0.38509615 and 0.3851086, so it is
not an overall record claim.

## 1. Inputs from the published proof

Use natural logarithms. Write

```math
p_0=\frac{770181}{2000000},\quad s_0=1-p_0,\quad
H_0=\frac{14658525}{122},\quad M_0=120712.
```

Let $`n,m`$ be the high- and middle-coordinate counts, and $`E`$ the total
low-coordinate input entropy. For a proposed frequency cap $`p`$, put
$`s=1-p`$, $`\eta=p-p_0=s_0-s`$.

The paper's equations (13)--(15) give a nonpositive weighted sum of valid
entropy inequalities. Its high and middle tables have aggregate lower floors
$`H_0 n+M_0m`$. The four local tests in column $`b`$ include the mean test
$`s_0-q`$, multiplied by a nonnegative node-price function $`u_b(q)`$.
Changing $`s_0`$ to $`s`$ changes the local signed contribution by
$`\eta E_\mu u_b`$ for each normalized one-sided posterior law $`\mu`$.

Consequently, if every high column has $`E_\mu u_b\le W_b`$, and the
middle column has $`E_\mu u_{122}\le W_M`$, the same tables yield

```math
0\ge
\left(H_0-\eta\overline W_H\right)n
+\left(M_0-\eta W_M\right)m+S_s(E,U,V),
\qquad
\overline W_H=\frac1{122}\sum_{b<122}W_b.
\tag{1}
```

The factor $`1/122`$ comes from the mass $`n/122`$ of each high pair
measure. Their clock lengths are already included in the priced columns.
The middle pair measure has mass $`m`$.

The low variables are

```math
U=\sum_{i\text{ low}}U_i,\qquad
V=\sum_{i\text{ low}}\max\{0,L_1(2se_i-U_i)\}.
```

Here $`e_i`$ is input entropy and $`U_i`$ is the conditional entropy
output from independent union. The published scalar expression is

```math
S_s=A(U-E)+B[L_{.53}(2sE-U)-E]
+D[L_1(2sE-U)-V]+F(V-E)-GE,
\tag{2}
```

with exact integer prices

| Symbol | Value |
|---|---:|
| $`A`$ | 90002082342 |
| $`B`$ | 9997917658 |
| $`D`$ | 8530124712 |
| $`F`$ | 10260782439 |
| $`G`$ | 425478465 |

The high/middle node tables do not depend on the low radii below. We may
change those radii whenever Lemma 4.1 remains valid.

## 2. Retain the low-variable constraint

The definition of $`V`$ implies

```math
V\ge\max\{0,L_1(2sE-U)\}.
\tag{3}
```

For $`\lambda\ge0`$, set $`A'=A+\lambda`$ and

```math
P_*=B L_{.53}+D L_1,\qquad Q_*=B L_{.53}+F L_1.
```

If $`F>D`$ and $`P_*\le A'\le Q_*`$, then

```math
S_s(E,U,V)+\lambda(U-E)
\ge[A'(2s-1)-B-F-G]E.
\tag{4}
```

Indeed, with $`x=U-2sE`$, subtracting the right side from the left side
gives $`(A'-P_*)x+(F-D)V`$. This is nonnegative for $`x\ge0`$.
For $`x<0`$, substitute $`V\ge-L_1x`$; the resulting lower bound is
$`(A'-Q_*)x\ge0`$.

This scalar calculation is exact. With $`\lambda=0`$, the formal point
$`U=2sE,V=0`$ shows that merely changing the low radii cannot exceed

```math
p_{\rm fixed}=\frac{A-B-F-G}{2A}
=\frac{17329475945}{45001041171}
=0.3850905555529152\ldots.
```

This is a barrier of that scalar relaxation, not a counterexample family.

## 3. Reprice one independent-union budget

For independent uniform family members, the entropy chain rule and union
closure give, in the same coordinate reading order,

```math
\sum_i(U_i-e_i)\le0.
\tag{5}
```

Chase--Lovett, *Approximate union closed conjecture*, Corollary 3.2, gives

```math
h(xy)\ge\frac{\varphi}{2}[xh(y)+yh(x)],
\qquad\varphi=\frac{1+\sqrt5}{2}.
```

Averaging over independent posterior histories with mean absence at least
$`s`$ gives $`U_i\ge\varphi s e_i`$. Write
$`\delta=1-\varphi s>0`$. Adding $`\lambda`$ times (5) to (1) costs
at most $`\lambda\delta\log2`$ per high coordinate and
$`\lambda\delta(19/50)`$ per middle coordinate. On low coordinates,
it gives exactly the repricing in (4). Thus

```math
\begin{split}
0\ge{}&[H_0-\eta\overline W_H-\lambda\delta\log2]n\\[0pt]
&+[M_0-\eta W_M-\lambda\delta(19/50)]m\\[0pt]
&+[(A+\lambda)(2s-1)-B-F-G]E.
\end{split}
\tag{6}
```

This remains valid after averaging coordinate orders. Each extra budget is
valid before averaging, and every bound is linear in the averages.

## 4. Sharpen the local-price sensitivity

The paper uses the single maximum
$`W=182040593309`$ across every node and column. Decoding all 123 mean
price columns reproduces that value exactly. But the high-stage maxima sum
to only

```math
\sum_{b<122}\max_j u_b(q_j)=14402030625100,
```

and the middle maximum is $`128243112536`$. Averaging stage maxima
already improves the perturbation bound. We can use the posterior constraints
again to improve it further.

### High columns: decreasing affine majorants

For each $`b<122`$, take the upper concave hull of the 233 points
$`(q_j,u_b(q_j))`$. The segment above $`q=s`$ gives an affine function
$`a_b+b_bq`$ such that

```math
u_b(q_j)\le a_b+b_bq_j\quad\text{for every }j,
\qquad b_b\le0.
```

Therefore $`E_\mu q\ge s`$ implies
$`E_\mu u_b\le a_b+b_bs`$. The exact verifier checks all 28,426
node inequalities and all 122 slope signs using fractions. At the selected
$`s`$, it obtains

```math
\frac1{122}\sum_{b<122}(a_b+b_bs)
=110025800801.8681\ldots
<\boxed{110026000000}.
\tag{7}
```

The displayed decimal is informative only; the strict rational comparison
with the boxed integer is the certified bound.

### Middle column: an entropy majorant

Let $`f_j`$ denote the author's integer table `Axes.field1_3` divided by
$`10^{12}`$. Its certified meaning is

```math
f_j\le L(q_j)-19/50.
```

The middle-coordinate input constraint in equation (11) therefore gives
$`E_\mu f\le0`$. The exact verifier checks all 233 inequalities

```math
u_{122}(q_j)
\le73100000000+181000000000\,f_j.
```

Consequently

```math
E_\mu u_{122}\le\boxed{73100000000}.
\tag{8}
```

No extra optimization assumption is needed: (7) and (8) are finite affine
majorants on the published nodes. The finite source extracts record the
original repository paths and file blob hashes.

## 5. Parameters and exact positivity checks

Take

```math
p=\frac{9627289}{25000000},\quad
\eta=\frac{53}{50000000},\quad \lambda=790000,
```

and use $`\overline W_H=110026000000`$, $`W_M=73100000000`$ in
(6). Keep the paper's constants

```math
a=23/200,\quad b=37/100,\quad M=203/100,\quad
C=123/50,\quad w=9/100,
```

and its $`t`$ parameters, while slightly reducing the radii:

```math
t_1=159764857/50000000,\qquad t_{.53}=10000/1827,
```
```math
r_1=1272553/1000000,\qquad r_{.53}=367317/250000.
```

Define $`L_\rho=(a/r_\rho+b)^{-2}`$. Lemma 4.1 requires
$`s>Cw`$, $`t_\rho Mw\le1`$, and

```math
1+\frac{2t_\rho(s-Cw)}M
-\frac{t_\rho^2\rho}{4M^2}-r_\rho^2\ge0.
```

All hold, with respective last-inequality margins

```math
\frac{55394893}{12500000000000}>0,
\qquad
\frac{38126582767539271}{8597044760062500000000}>0.
```

The scalar sandwich is strict: $`A+\lambda-P_*>868667`$ and
$`Q_*-A-\lambda>8164918697`$.

For the final arithmetic, use the rational bounds

```math
\varphi>1618033/1000000,\qquad\log2<347/500.
```

The first follows by substitution in $`x^2-x-1`$. The verifier proves
the second with five terms of $`2\mathop{\mathrm{atanh}}\nolimits(1/3)`$ and its
positive-series remainder. These give the following positive lower floors
in (6):

| Group | Exact lower floor | Approximate value |
|---|---|---:|
| High | $`57284053021746359/76250000000000`$ | 751.2662691 |
| Middle | $`5213454099891963/125000000000`$ | 41707.6327991 |
| Low | $`4691729581/6250000`$ | 750.6767330 |

They force $`n=m=E=0`$. If $`|\mathcal F|>1`$, this contradicts
total input entropy $`\log|\mathcal F|>0`$. A singleton family with a
nonempty member has an element of frequency one. The claimed strict
family-wise bound follows.

## 6. What the refinement establishes

The original certificate contains usable slack beyond its published uniform
perturbation estimate. Three inexpensive changes extract some of it:

1. Retain the positive-part relation defining the low output variable.
2. Increase one valid global independent-union budget multiplier.
3. Bound mean-test prices using each stage's actual posterior constraints.

All new arithmetic is exact. This result does not establish a numerical
record beyond the author's later informal certificates, and does not assert
that the author's original Lean theorem has been updated. It is a concrete
example of a reusable way to sharpen a certified entropy argument without
solving a new large certificate problem.

## Sources

- Asaka Astronage, *A strict 38.50905% frequency bound for union-closed
  families*, https://hexagonmath.org/pdf/2612.00374v1, especially Lemma 4.1,
  equations (11)--(15), and Section 5.1.
- Published certificate repository:
  https://github.com/Asaka-Astronage/frankl-3850905/tree/67375c795007517d947ea4bf97e092bfc8dc4fb9
- Zachary Chase and Shachar Lovett, *Approximate union closed conjecture*,
  https://arxiv.org/pdf/2211.11689, Corollary 3.2.
