# Refinement to 40.3 percent through log size 90

This supplement uses the notation and the weighted triangle estimate of the preceding argument. It sharpens just the upper bound on the second moment of the union. All logarithms are natural.

**Theorem.** If the family is union-closed, has nonempty union and has at most $e^{90}$ members, some element occurs in more than $0.403$ of the members.

## A symmetric estimate

Write $m=p(1-p)$, $`V=\mathop{\mathrm{Var}}\nolimits S(X)`$, $`a=\mathbb E(S(X)-p)_+`$, and $`q_{ij}=\Pr(X_i=X_j=1)`$. Let $x=p-q_{ij}$, $y=p-q_{ik}$ and $z=p-q_{jk}$ for three independent active indices sampled according to the weights. Let $b\in[3/8,21/50]$ be *any* upper bound on $p-\min q_{ij}$. Define
```math
t=\frac{12}{25},\qquad
g=\frac{12b^3-6b^2t-8b^2+6bt+b-t}{2(6bt-b-t)},\qquad
G(x)=\frac{tg+gx-x^2}{t-x}.
```
We use the following two inequalities, verified below,
```math
-0.05\le G(x)\le 0.35,\qquad
x^2+y^2+z^2\le 3tg+\sum_{\rm cyc}G(x)(y+z-t). \tag{1}
```
The second holds for every triple in $[0,b]^3$ satisfying the triangle inequalities and having perimeter at most one.

For fixed $i$ put $\delta_i=\mathbb E[X_i(S(X)-p)]$. Then $|\delta_i|\le a$, $\mathbb E_i\delta_i=V$ and $\mathbb E(y\mid i,j)=m-\delta_i$. Averaging (1) gives
```math
\mathbb E x^2\le tg+(2m-t)\mathbb E G(x)-2\mathbb E[G(x)\delta_i].
```
Since $|G(x)-0.15|\le0.20$, the last term is at most $0.4a-0.3V$. Drop the nonpositive summand and use the slightly relaxed lower bound $G\ge-0.06$ in the mean term. The identity from the triangle estimate now gives
```math
\mathbb E(S(X\cup Y)-p)^2
\le tg+0.4a+0.7(m-0.24)_+ +0.12(0.24-m)_+ +2(1-p)V. \tag{2}
```
At $p=b=0.4$, $V=0$, the upper bound in (2) is $186/2125$, compared to $0.08861538\ldots$ in the weighted estimate.

## Proof of the scalar inequalities

The short exact-arithmetic program `symm.py` certifies the polynomial signs in this section. It uses only rational coefficients.

Write $N$ and $D$ for the numerator and denominator defining $g$. The program verifies $D>0$, $N>0$, $tD-2N>0$, and
```math
tN+Nb-b^2D+0.05(t-b)D\ge0,\qquad
4t(tD-2N)D-((2t-0.35)D-N)^2\ge0.
```
Indeed it substitutes $b=(3/8)L+(21/50)R$ for nonnegative $L,R$ summing to one, homogenizes by $L+R$, and checks each coefficient. The strictly positive cases have positive pure powers at both endpoints. The identity
```math
G(x)=x+t-g-\frac{t(t-2g)}{t-x}
```
shows concavity, so the minimum is at an endpoint. The first displayed weak inequality gives $G(b)\ge-0.05$ and $G(0)=g>0$. The arithmetic-geometric mean inequality gives $G(x)\le 2t-g-2\sqrt{t(t-2g)}\le 0.35$ by the other polynomial sign.

For the second inequality in (1), write $(x,y,z)=(v+w,u+w,u+v)$ with nonnegative $u,v,w$. Permuting coordinates allows $u\le v\le w$. The remaining constraints are $v+w\le b$ and $u+v+w\le 1/2$. With $O=(0,0,0)$, the other vertices are
```math
A=(0,0,b),\quad B=(0,b/2,b/2),\quad C=(1/6,1/6,1/6),\quad
D_1=(1/2-b,1/2-b,2b-1/2),\quad E=(1/2-b,b/2,b/2).
```
Every ray from $O$ reaches either the quadrilateral $ABED_1$ in $v+w=b$ or the triangle $CD_1E$ in $u+v+w=1/2$. Thus $OAD_1E$, $OAEB$ and $OCD_1E$ cover the domain. On each tetrahedron the program substitutes barycentric coordinates, clears the positive factor $D(t-x)(t-y)(t-z)$ by multiplication, and homogenizes using both the sum of the four barycentric coordinates and $L+R$. All coefficients of the resulting polynomial for the right side minus the left side are nonnegative, proving (1).

## Finite check

The program `verify403.py` uses the same interval inequalities and exponential envelope as the main verifier. Its only extra upper bound in the moment calculation is (2). It takes $b$ equal to the larger of $3/8$ and the interval upper bound on $p-\min q_{ij}$, skipping (2) if that exceeds $21/50$. It uses the following parameters, with $H$ denoting the logarithm of family size.

| $H$ | $L$ | Input boxes visited | Pair intervals visited |
|---|---:|---:|---:|
| $[60,85]$ | 46 | 239 | 1,931 |
| $[85,90]$ | 58 | 2,989 | 90,952 |

For the quadratic test $Ax-Bx^2$ both rows use $(A,B)=(25,30)$ multiplied by $1,0.9,0.7,0.5,0.3$ and the additional pairs $(24.8,30),(25,31),(24,29)$. To run the two checks together, use `python3 verify403.py` in this directory. For $0<H\le60$ the stronger frequency estimate in the main result suffices. A one-member family with nonempty union is immediate.
