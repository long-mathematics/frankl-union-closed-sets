# A finite-size bound for every log size above 32

[Two capped moments](README.md) · [Rational checks](large.py) · [Output](large.txt) · [Research log](../../../../../ongoing.md)

**Computer-assisted research draft for independent review, 13 December 2026.** Let $p$ be the largest point frequency of a finite union-closed family of $m$ distinct sets with nonempty union. Use $L=\ln m$, $b=2609805312/6494999995$ and $v=1-b$. For every $L\ge32$,
$$
 \boxed{\displaystyle
   p>b+\frac{bv}{L}\left[
         \left(1-\frac{1.85}{L^{0.81}}\right)\ln L
            +0.035-\frac{2.5}{L}\right].}                          \tag{1}
$$
In particular $p>0.40739$ at $10^{100}$ members. For $m\le10^{14}$ the [finite interval calculation](README.md) gives $p>0.42521$, covering the remaining sizes and overlapping the start of (1). The coefficient $bv$ of $\ln L/L$ is about $0.24036$. The [earlier adjustable calculation](../../../../../weighted-projections-20261213/weighted-revised.txt), with $\tau$ of order $(\ln L)/v$, has leading coefficient about $0.16143$. These coefficients describe explicit bounds at their respective certified baselines. They give no assertion about the rate at the unknown true infimum.

## Parameters for all sizes at once

Take $P$ equal to the right side of (1). Assume $p\le P$ and use the [two capped moment proof](README.md) through its equation (9). Take $\beta=0.79$, $r_0=0.30$, $Z=K\beta(1-r_0)/C$. Here $a_1=0.799$, $a_2=1$, $h_1=1$, $h_2=1/2$, $A=\sum a_j$ and $C=\sum a_j h_j$. Put
$$
 u_j=\frac{h_j}{1-h_j v},\qquad
 H_j=\frac1{\beta b}-\frac1{u_j},\qquad
 t_j=\frac{\ln[u_j(L-H_j)]}{b},\qquad d_j=b .
$$
The checker verifies $0<H_j<32$ and $u_j(32-H_j)>4$. In the notation of the finite proof we obtain
$$
 k_j\le t_j+
  \lambda\,\frac{e^{bt_j}-1-bt_j}{\lambda b-1}
     \le\frac{\lambda(e^{bt_j}-1)}{\lambda b-1}
     =\frac{u_j L}{b} .
$$
The advantage of these two parameters is that the resulting surcharges for changing the row law have a common minimizer after summation.

Indeed with $s=xL/b\ge0$, the second line of (9) is bounded below by
$$
 -\frac{CL}{b}(P-b)+
     Cs-\sum_j a_j\ln(1+u_j s)+
     \sum_j a_j t_j(h_j bv-T(b)).
$$
The $s$-dependent terms form a convex function minimized at $s=v$, since $u_j/(1+u_jv)=h_j$. Substituting, dividing by $Cv$, and expanding the logarithms, it suffices that
$$
 \frac{L(P-b)}{bv}
    < \ln L+c_0-E_1-E_2 ,
$$
where
$$
 \begin{aligned}
 c_0&=1+\frac1C\sum_j a_j[h_j\ln u_j-v^{-1}\ln(1+u_j v)],\\
 E_1&=\frac1C\sum_j a_j h_j\ln\frac{L}{L-H_j},\qquad
 E_2=\frac{T(b)}{Cv}\sum_j a_jt_j .
 \end{aligned}
$$

## Uniform estimates

The [rational checker](large.py) verifies the following constant comparisons.

* $P\le b+bv(\ln L+0.035)/L\le b+bv(\ln32+0.035)/32<0.42813$. This upper bound at 32 suffices for (3) and (7) of the finite argument, since $\lambda=\beta L$ increases. The bracket in (1) is positive throughout.
* In the first line of (9) use $t_j/L\le\ln(32u_j)/(32b)$, since $\ln(Lu_j)/L$ decreases. The resulting coefficient of $y$ is positive.
* $c_0>0.035925$ and $L E_1<2.46$. For the latter use $L=32$ since $L\ln[L/(L-H)]$ decreases for fixed $H>0$ by the power series.
* By the upper estimate for $P$,
  $$
    T(b)\le \frac{0.64}{\beta}e^{-1+0.035\beta bv}L^{\beta bv-1},
    \qquad
    \frac{\sum_j a_jt_j}{\ln L}
     \le\frac1b\left(A+\frac{(\sum_j a_j\ln u_j)_+}{\ln32}\right).
  $$
  The checker gives $1-\beta bv>0.81$ and the product of these constant factors divided by $Cv$ is below $1.837$. Thus $E_2<1.85(\ln L)/L^{0.81}$.

These prove (1). Run the [prerequisite checks](README.md#5-interval-verification-and-all-smaller-sizes), then `python3 -IB large.py` here to reproduce [the output](large.txt). The script uses the exponential and log bounds from the finite calculation, also bounding $\ln x$ from above for $0<x<1$ by negating the positive partial series for $\ln(1/x)$. For the numerical example it verifies $L^{0.81}>81$ by integer powers.
