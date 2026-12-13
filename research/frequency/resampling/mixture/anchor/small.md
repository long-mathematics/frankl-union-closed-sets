# An extra square at very small entropy

[Frequency bound](README.md) · [Rational comparisons](check.py) · [Output](checked.txt)

This note proves (1) of the [frequency proof](README.md#1-the-entropy-estimate) for $e\le e_0=1/8000$. Use its parameters $q,s,t,\kappa_0,\kappa_1,D,\epsilon$ and put $\alpha_j=\kappa_j+3/4$. We refine the single-orientation argument of [Mira, lines 385–474](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/paper/paper.tex#L385-L474). The signal of each of the first two experiments is constant in this range.

## 1. A second feature at high forecasts

Write $x,y$ for independent forecasts of mean $q$ and define
$$
 m=\frac{\max(x(1-y),y(1-x))}{1-xy},\qquad
 f_0(m)=\sqrt{8/3}\,m\sqrt{1-m^2},\qquad
 f_1(m)=\sqrt{0.24}\,m\sqrt{1-m^2}\,1_{m\ge0.999}.
$$
Set $m=0$ if $xy=1$. In the calculation for the independent pair the selected binary event has prior $b=mm'$ where $m'$ is computed in the posterior repetition. For any actual probability $a$ of that event, with $d$ the binary relative entropy, we claim
$$
     h(a)+4\kappa_0 d(a\Vert b)\ge f_0(m) f_0(m')+f_1(m) f_1(m').       \tag{1}
$$
Indeed $4\kappa_0\ge3$. Comparing with the normalized $3/2$ powers of $b,1-b$ gives a lower bound
$$
 -2\ln\big(b^{3/2}+(1-b)^{3/2}\big)
     =-\ln(1-3z^2+2z^3),\qquad z=\sqrt{b(1-b)}.
$$
Mira's Bernstein estimate gives at least $(8/3)z^2$. If both $m,m'\ge0.999$, then $z<0.045$ and the same logarithm is at least $(3-2z)z^2\ge(8/3+0.24)z^2$. Since $1-mm'\ge\sqrt{(1-m^2)(1-(m')^2)}$, this proves (1). All endpoint cases follow directly or by continuity of the log comparison.

Apply the [single-orientation proof](../../proof.md#from-zero-to-0001) with (1). Conditional independence given the common record gives the same conditional square for **each** feature. Apply Cauchy–Schwarz to each separately. Thus
$$
 S_{0,i}\ge \alpha_0\mathbb E h(xy)
   +\frac{\big(\mathbb E(1-xy)f_0(m)\big)^2+
           \big(\mathbb E(1-xy)f_1(m)\big)^2}{4(1-q^2)}.               \tag{2}
$$

Put $D_0(x)=2xh(x)-h(x^2)$ and $T(x)=-\ln(1-x)$ with $T(1)=+\infty$. Define
$$
 V_0=\mathbb E\,1_{x>0.9}\sqrt{D_0(x)},\qquad
 V_1=\mathbb E\,1_{T(x)\ge7.3}\sqrt{D_0(x)},\qquad
 \eta_0=\frac{8(1-q)}{3(1+q)\ln2},\quad
 \eta_1=\frac{0.24(1-q-4e_0)^2}{(1-q^2)\ln2}.
$$
The first square divided by $4(1-q^2)$ is at least $\eta_0 V_0^2$ by the cited proof. For the second, restrict to $T(x)\ge7.3,\ y\le1/4$, and the disjoint reverse event. Then $1-x\le e^{-7.3}<3/4000$ and
$$
 1-m=\frac{1-x}{1-xy}<0.001,\quad
 m\le x,\quad (1-xy)m=x(1-y).
$$
Hence $(1-xy)f_1(m)\ge\sqrt{0.24}(1-y)x\sqrt{1-x^2}$. Use $D_0(x)\le x^2(1-x^2)\ln2$ for $x>0.9$ from the same proof. Since $h(y)\ge y(1-y)$,
$\mathbb E(1-y)1_{y\le1/4}\ge1-q-4e_0$.
Independence now gives the lower bound $\eta_1 V_1^2$ for the second normalized square.

## 2. Combining the comparisons

Let $A=\sqrt{\alpha_0}\mathbb E\sqrt{D_0(x)}$, $B=\sqrt{\eta_0}V_0$, $C=\sqrt{s\alpha_1}\mathbb E\sqrt{h(x^2)}$ and $E=\sqrt{\eta_1}V_1$. The kernel and dependent-pair inequalities (6)–(7) in [the two-experiment proof](../proof.md#3-very-small-conditional-entropy) give
$$
         S_{0,i}+s S_{1,i}\ge 2q\alpha_0 e-(A^2-B^2-C^2-E^2).
$$
If the parenthesis is positive write it as $z^2$. Applying Cauchy–Schwarz to $(z,B,C,E)$ with multipliers $(1,u,v,w)=(1,3.763,2.545,1.126)$ gives
$$
 z\le\sqrt{1+u^2+v^2+w^2}\,A-uB-vC-wE=\mathbb E g(x).
$$
We show $g(x)\le7h(x)$. The [rational checks](check.py) give
$$
 \sqrt{(1+u^2+v^2+w^2)\alpha_0}<5.89,\quad
 u\sqrt{\eta_0}>3.698,\quad w\sqrt{\eta_1}>0.331,\quad
 v\sqrt{s\alpha_1/\ln2}>0.488 .
$$
For $x\le0.9$ use $D_0(x)\le h(x)^2$, and for $x=1$ all terms vanish. For $0.9<x<1$, write $l=T(x)>2.3$. As in §3 of the same proof,
$$
 D_0(x)\le(1-x^2)\ln2,\quad h(x)\ge(1-x)(l+0.9),\quad
 h(x^2)\ge(1-x^2)(l+0.1).
$$
It suffices to check
$$
 \frac{1.18\exp(l/2)}{l+0.9}
 \big(2.192-0.331\,1_{l\ge7.3}-0.488\sqrt{l+0.1}\big)_+\le7 .
$$
For $l\ge15$ the positive part vanishes. On the 127 intervals $[i/10,(i+1)/10]$ from $2.3$ to $15$ the checker uses $1.05132^{i+1}$ for the exponential and the lower endpoint for the other factors. Thus the total loss is at most $49 e^2$.

Finally $S_{*,i}\ge 2.618qe$ by the [elementary fixed-parent comparison](fixed.md#1-the-two-entropy-accounts). The surplus over $(D+\epsilon)e$ is at least
$$
 \big(2q\alpha_0+2.618tq-49e_0-D-\epsilon\big)e
          =\frac{13185993}{31250000000}e .
$$
This also covers $e=0$.
