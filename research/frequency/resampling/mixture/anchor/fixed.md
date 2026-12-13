# The fixed-parent entropy inequality

[Frequency bound](README.md) · [Golden-ratio information inequality](../../../golden/) · [Interval code](anchor.hpp)

Let $A,B$ be independent copies of a random set $X$. With omission bits, $G=A\cup B$ has bits $G_i=A_i B_i$. Given $A,B$, draw conditionally independent binary symbols $M_i$ with laws to be chosen. Conditional on $(A,G,M)$, take $B'$ with the same conditional law as $B$, independently of $B$. Thus both triples $(A,B,M)$ and $(A,B',M)$ have the same distribution. Put $U=B\cup B'$.

The calculations below work for arbitrary omission probabilities $q_i$. Write $\mu_i$ for the law of the forecast of $X_i$ given its own earlier bits and $e_i=\int h\,d\mu_i$. At step $i$, write $u,x,y$ respectively for these forecasts in $A,B,B'$. The pairs $(u,x)$ and $(u,y)$ have common law $\mu_i\otimes\mu_i$.

## 1. The two entropy accounts

Abbreviate $F=(A_{<i},B_{<i},B'_{<i})$, $S=(A_i,B_i,B'_i)$ and put
$$
\begin{aligned}
 L_i&=H(U_i\mid F),\\
 R_i&=3e_i+2H(M_i\mid A,B)-\ln2-H(S,M_i\mid F),\\
 I_i&=H(G_i\mid G_{<i})-H(G_i\mid A,G_{<i}).
\end{aligned}
$$
Then $S_{*,i}=L_i+R_i+I_i$ satisfies
$$
                    H(U)+H(G)\ge\sum_i S_{*,i}.                       \tag{1}
$$
Indeed $U_{<i}$ is determined by $F$, and $\sum I_i=H(G)-H(G\mid A)$. For $R_i$, the posterior construction gives
$$
 H(A,B,B',M)=2H(A,B,M)-H(A,G,M)
 =3H(X)+2H(M\mid A,B)-H(G\mid A)-H(M\mid A,G).
$$
Use conditional independence of the symbols given $A,B$, the bound $H(M\mid A,G)\le n\ln2$, and $\sum H(S,M_i\mid F)\ge H(A,B,B',M)$ by the chain rule. It follows that $\sum R_i\le H(G\mid A)$.

There are two ways to bound $S_{*,i}$, and one may use different choices at different indices. For the elementary bound use an independent fair symbol at this step. Since $U_i$ is determined by $S$,
$$
 L_i+R_i\ge 3e_i-H(S\mid F,U_i).
$$
First account for $A_i$ at cost at most $e_i$. When $A_i=1$, equality of the first unions forces $B_i=B'_i=U_i$. When $A_i=0$, the remaining cost averaged over this event is at most $2e_i$, since $B$ and $B'$ are each individually independent of $A$ and their own pasts are in $F$. Hence $L_i+R_i\ge 2q_i e_i$. By (5) of the [information inequality](../../../golden/#2-a-conditional-comparison), averaged over the union past, $I_i\ge(\sqrt5-1)q_i e_i/2$. In particular
$$
                         S_{*,i}\ge 2.618\,q_i e_i .                  \tag{2}
$$

## 2. A joint score for two unions

For the sharper bound let $w=\Pr(G_i=1\mid G_{<i})=\mathbb E[ux\mid G_{<i}]$. All the rules in this section may depend on which interval of a finite partition contains $w$. This information is determined by $F$. In each interval take an affine function $a+bw\le h(w)$ on that interval, for example the chord. Choose a predictor $0<p(u)<1$. The calculation in [§2 of the information inequality](../../../golden/#2-a-conditional-comparison) gives
$$
 I_i\ge\mathbb E\big[a+bux+
    u\big((1-x)\ln(1-p(u))+x\ln p(u)\big)\big].                      \tag{3}
$$
In fact given all of $A$ and the union past, $B$ is constrained only on the earlier points omitted by $A$. The conditional probability of $B_i=1$ is $\mathbb E[x\mid A_{<i},G_{<i}]$. Use the cross entropy of the predictor for this bit on $A_i=1$. Conditional on the two input pasts the bits are independent with means $u,x$. This justifies the linear replacement by $x$ in (3). No lower bound on $h(ux)$ by the chosen chord outside its interval is needed.

Use a signal on $\{-1,1\}$ with probabilities $(1+\beta(u,x)m)/2$ for symbol $m$, where $|\beta|\le1$. For labels $a_0,b_0\in\{0,1\}$ choose positive numbers $Z_{a_0b_0}(u,x)$. For each fixed $u$ and all $x,y$, require
$$
 \big(1+\beta(u,x)\beta(u,y)\big)
 \sum_{\substack{a_0,b_0,d_0\in\{0,1\}\\
                 a_0b_0=a_0d_0,\ b_0d_0=j}}
 Z_{a_0b_0}(u,x)Z_{a_0d_0}(u,y)\le1
                 \qquad(j=0,1).                                     \tag{4}
$$
Indeed, given $F,U_i=j$, put mass
$$
 2\,\Pr(M_i=m\mid u,x,w)\Pr(M_i=m\mid u,y,w)
                Z_{a_0b_0}(u,x)Z_{a_0d_0}(u,y)
$$
on each allowed $(a_0,b_0,d_0,m)$ in (4). The signal probabilities here denote the prescribed rule applied to the two pairs, respectively. Summation over $m$ gives the factor in (4). Cross entropy against this subprobability bounds $H(S,M_i\mid F,U_i)$ from above. The two signal log terms cancel the two conditional signal entropies in $R_i$ by equality of the triple laws. This also works with signal probabilities zero, since an actual symbol has positive probability under each rule almost surely.

Let $\pi(u,x)=((1-u)(1-x),(1-u)x,u(1-x),ux)$ in label order $00,01,10,11$. Since $S$ determines $U_i$, the result is
$$
 L_i+R_i\ge 3e_i+2\mathbb E[\pi(u,x)\cdot\ln Z(u,x)].                 \tag{5}
$$
Here the weights are known from the two input pasts, and we used their original next-bit laws, averaging out the posterior copy. In particular conditioning the three bits on all of $F$ need not preserve these laws.

### Two signal classes

For fixed $u$ and a fixed interval for $w$, divide the possible values of $x$ into at most two classes. In a single class take $\beta=0$. With two classes choose $0\le z\le1$ and put
$$
               \beta_{\rm low}=-(1-z)/(1+z),\qquad
               \beta_{\rm high}=z .
$$
Choose $0<r<1$ separately per class, put $v=\sqrt{1-r^2}$ and choose $0<d<\min(1,v/r)$ separately for each $x$. The vector used is
$$
  Z(u,x)=\frac1{\sqrt{1+\beta^2}}
    \big(r-(1-v)d,\ d,\ v-rd,\ \sqrt{1-d^2}\big) .                     \tag{6}
$$
Require all entries positive. The signal factor in (4), after the two normalizations, is one within a class and $1/\sqrt2$ across classes.

For $j=1$, the unnormalized sum in (4) is the inner product of unit vectors $(d,\sqrt{1-d^2})$ and its counterpart for $y$. For $j=0$, using primes for the second vector, the unnormalized sum is
$$
         (r+vd)(r'+v'd')+(v-rd)(v'-r'd')-dd'.
$$
Within one class this equals one. Across classes Cauchy–Schwarz bounds it by
$$
             \sqrt{(1+d^2)(1+(d')^2)}-dd'\le\sqrt2 .
$$
For the last inequality square after moving $dd'$ to the right and use $(1-d^2)(1-(d')^2)\ge0$. This proves (4) for all forecast pairs, including the case $x=y$.

## 3. Corner tests

On each rectangle of the $u,x$ grid keep the choices fixed, subject to (6). For a chord interval $k$ set
$$
 W_k(u,x)=\pi(u,x)\cdot\ln Z_k(u,x)
        +\frac u2\big((1-x)\ln(1-p_k(u))+x\ln p_k(u)\big).
$$
The symmetric kernel is
$$
 P(u,x)=\tfrac32(h(u)+h(x))
     +\min_k\{a_k+b_kux+W_k(u,x)+W_k(x,u)\}.                          \tag{7}
$$
Add (3) and (5) and symmetrize under interchanging $A,B$ in the original pair. The union history and $w$ are invariant under this interchange. Each realization uses its actual chord before taking the pointwise minimum, so
$$
                    S_{*,i}\ge\mathbb E_{\mu_i\otimes\mu_i}P.
$$
For each $k$ the braces in (7) are separately affine on the rectangle. The minimum is separately concave. This proves the curvature assertion used in [the certificate](README.md#2-checking-1). Grids for the two forecasts are identical. If a forecast is on a grid boundary, use one deterministic interval convention for all roles throughout this step. The corner checks include both choices.
