# What the union can reveal about the two histories

[Local obstruction](../iteration/) · [Posterior experiment](../proof.md) · [Whole-row comparison](../whole-row/) · [Rational checker](check.py) · [Output](checked.txt) · [Research log](../../../ongoing.md)

**Research draft for independent review, 13 December 2026.** Some local tests allow the union to disclose, at each coordinate, how many of its two parents were able to omit that point. We give a restriction on making all these disclosures at once. The argument compares two unions. The first uses independent rows. The second shares the entire sequence of indicators for the ability to omit. It is important to charge for how this sequence can affect the forecasts of earlier bits.

A basic case uses forecasts taking only the values $0,a_i$ at selected coordinates, where a forecast is the probability of omission given the past of one row. We obtain a positive term for **each** selected coordinate in any one row of the table in §1. This includes the range $0.647\le a_i\le0.745$ at omission probability $0.5983$. At the target omission probability $0.575$ the last two rows of the table give two separate tests. The statement concerns information in the actual union. A separate auxiliary signal can disclose additional information.

There is a cost for the other coordinates and a term for what the union leaves hidden. We do not eliminate those terms in general. The [universal frequency bound](../mixture/ordered/) is unchanged.

## 1. An inequality for two unions

Use nats, $h$ for binary entropy and $L=\ln 2$. Encode a finite random set $X$ by its omission bits, so union is coordinatewise multiplication. Fix any deterministic reading order. Write
$$
 x_i=\Pr(X_i=1\mid X_{<i}),\quad q_i=\mathbb E x_i,\quad
 e_i=\mathbb E h(x_i),\quad u_i=\mathbb E h(x_i x'_i)
$$
using an independent copy $X'$ and its forecasts $x'_i$. No closure or uniformity assumption is needed yet. Choose **one** line of the following table. All entries are exact.

| $q$ | Interval for $a_i$ | $b$ | $k$ |
| ---: | ---: | ---: | ---: |
| 0.5983 | [0.647, 0.745] | 0.473 | 1.654 |
| 0.5900 | [0.674, 0.741] | 0.470 | 1.644 |
| 0.5750 | [0.711, 0.731] | 0.450 | 1.628 |
| 0.5750 | [0.731, 0.750] | 0.360 | 1.580 |

Select a set $S$ of indices. For $i\in S$ first assume $x_i\in\{0,a_i\}$ with $q_i\ge q$ and $a_i$ in the specified interval. Set $Z_i={\bf1}_{x_i>0}$ there and zero elsewhere. Write $p_i=\Pr(Z_i=1)=q_i/a_i$ on $S$. For the two independent rows form
$$
                  G=X\cup X',\qquad W=Z+Z'
$$
where the sum is ordinary integer addition at each index. Thus $W_i$ counts the active parents before reading bit $i$. Let
$$
                 C_i=u_i-\big(1+b+(2q_i-k)_+\big)e_i.
$$

**Theorem.** There exists a second union $U$ of two rows each of law $X$ sharing the same $Z$, such that
$$
 \boxed{\displaystyle H(G)+bH(U)+H(W\mid G)-(1+b)H(X)
      \ \ge\ 10^{-4}\sum_{i\in S}p_i+\sum_{i\notin S} C_i .}          \tag{1}
$$
The left side can also be written $H(G,W)+bH(U)-(1+b)H(X)$. The construction of $U$ is given in §2. In particular if $C_i\ge0$ outside $S$ and $S$ is nonempty, either one of the unions has strictly more entropy than a row or the union $G$ cannot determine $W$. The conclusion is quantitative even when neither union grows.

If $X$ is supported on a union-closed family of size $m$, set $\Delta=\ln m-H(X)$. Draw another independent pair **conditionally on $G$** and let $\widehat W$ be its count vector. With $d_i=\Pr(W_i\ne\widehat W_i)$ we have
$$
 (1+b)\Delta+\sum_{i\in S}\big(h(d_i)+d_i L\big)
 \ \ge\ 10^{-4}\sum_{i\in S}p_i+\sum_{i\notin S} C_i.                 \tag{2}
$$
Indeed both output entropies are at most $\ln m$. The conditional independence gives $H(W\mid G)=H(W\mid G,\widehat W)$. At each index encode the error indicator and on error choose one of the other two values. More generally an extra common record $M$ in the posterior experiment adds the term $I(W;M\mid G)$ on the left, using error probabilities for the new experiment. This term is at most $H(M\mid G)$.

**Allowing other forecasts.** On $S$ let $Z_i$ be any bit determined by $X_{<i}$, with $p_i>0$. Define
$$
 a_i=\mathbb E[x_i\mid Z_i=1],\qquad
 v_i=h(a_i)-\mathbb E[h(x_i)\mid Z_i=1],\qquad
 t_i=\mathbb E[(1-Z_i)x_i],\quad d_i^0=\mathbb E[(1-Z_i)h(x_i)].
$$
Require $a_i$ in the table, $p_i a_i\ge q$ and $\mathbb E[x_i\mid Z_{\le i}]\ge a_i-0.003$ whenever $Z_i=1$. The last condition holds, for example, if $x_i\ge a_i-0.003$ on the marked event. Equations (1) and (2) still hold with $10^{-4}p_i$ replaced by
$$
 p_i\big(10^{-4}+(k-1-b)v_i\big)
       -(1+b-2p_i a_i)d_i^0-bh(t_i).                               \tag{3}
$$
In particular the variation $v_i$ of the forecasts inside the active class has a **positive** coefficient. We prove this version.

## 2. Revealing all the marks

Use refined forecasts $y_i=\Pr(X_i=1\mid X_{<i},Z)$, with $Z$ the whole word, including future marks. We have
$$
 \mathbb E[y_i\mid X_{<i}]=x_i,\qquad
 H(Z)=\sum_i (e_i-\mathbb E h(y_i)).
$$
For the first union the chain rule gives
$$
 H(G,W)\ge H(W)+H(G\mid Z,Z')\ge H(W)+\sum_i\mathbb E h(y_i y'_i).   \tag{4}
$$
In the last inequality condition on both parents' histories. The refined forecasts here are independent copies.

For the second union, draw $Z$, then generate two rows of the conditional law given $Z$ together. At step $i$ evaluate the refined forecasts $y,\tilde y$ on their respective histories. Given the two histories and $Z$, use a coupling of the bits with these probabilities of omission and with probability of joint omission
$$
              g(y,\tilde y)=\min\{y,\tilde y,\max(1/2,y+\tilde y-1)\}.
$$
It lies between $\max(0,y+\tilde y-1)$ and $\min(y,\tilde y)$, so the coupling exists and both marginals are preserved. With $U$ the union, conditioning as in (4) gives
$$
 H(U)\ge I(U;Z)+\sum_i\mathbb E h(g(y_i,\tilde y_i)).                \tag{5}
$$
Only in (5) do the forecasts share the word.

Here is the joint estimate for the two information terms.
$$
                  H(W)+b I(U;Z)\ge kH(Z)-b\sum_{i\in S} h(t_i).        \tag{6}
$$
For fixed $i\in S$ let $\pi=\Pr(Z_i=1\mid Z_{<i})$, with $\pi'$ the independent copy. In the chain rule for $W$ condition on both mark histories. Of the entropy $2\mathbb E h(\pi)$ of the two new marks, the sum loses only the orientation when the sum is one. At histories with probabilities $\pi,\pi'$ write $c=\pi(1-\pi')$, $d=(1-\pi)\pi'$. The loss is
$$
              (c+d)h(c/(c+d))\le 2L\sqrt{cd}.
$$
Use zero when $c+d=0$. The inequality $h(z)\le 2L\sqrt{z(1-z)}$ follows by differentiating the ratio. On $(0,1/2)$ the sign of the derivative is that of $(1-z)\ln(1-z)-z\ln z$, concave there with zero endpoints. The mean loss is thus at most $2L(\mathbb E\sqrt{\pi(1-\pi)})^2$.

By the chain rule $I(U;Z)\ge\sum_i I(U_i;Z_i\mid Z_{<i})$. For a lower bound use the information of $U_i Z_i$ minus $h(t_i)$. Indeed, the information of $U_iZ_i$ is at most that of $U_i$ plus the entropy of their difference indicator. The bits disagree with probability at most $t_i\le1-q<1/2$. When $Z_i=1$, conditional on $Z_{\le i}$, each parent omits with probability at least $a_i-0.003$. Both parents have the original joint law with their mark word, and $Z_{\le i}$ is determined by the past of each. Thus $U_i Z_i$ has probability at least $r=2(a_i-0.003)-1$ of being one in this case. It is zero for $Z_i=0$. Its information given the mark history is at least
$$
                        j(\pi,r)=h(\pi r)-\pi h(r).
$$
Indeed one can thin the ones separately at each history to make the active probability exactly $r$.

For every $a$ in the chosen interval and $0\le z\le1$ the [checker](check.py) establishes
$$
 2L z(1-z)\le (1+q/a-z)\big((2-k)h(z)+b\,j(z,2(a-0.003)-1)\big).    \tag{7}
$$
Apply this at $a=a_i,z=\pi$, take square roots and use Cauchy–Schwarz. The mean of the first factor on the right is $1+q/a_i-p_i\le1$. Hence the mean orientation loss is at most $(2-k)\mathbb E h(\pi)+b\mathbb E j(\pi,r)$. This proves (6).

## 3. A reduction to a law on one interval

Adding (4), $b$ times (5) and using (6) gives the following terms per coordinate, before paying $b h(t_i)$ on $S$,
$$
 \mathbb E h(y_i y'_i)+b\mathbb E h(g(y_i,\tilde y_i))
       -k\mathbb E h(y_i)+(k-1-b)e_i.                                \tag{8}
$$
Outside $S$ the first term is at least $u_i-2q_i(e_i-\mathbb E h(y_i))$. Indeed $h(sz)-s h(z)$ is convex in $z$ for $s\in[0,1]$, so apply conditional Jensen to each independent forecast in turn. Drop the second term to get the bound $C_i$.

For a selected index omit subscripts. Let $D$ be the law of $y$ conditional on $Z_i=1$. Its mean is $a$. In the iid term of (8), the contribution with exactly one active mark is at least $2pa\,\mathbb E[(1-Z_i)h(y)]$ since $h(sz)\ge s h(z)$. Since $2pa\le2a\le1.5<k$ and $\mathbb E[(1-Z_i)h(y)]\le d_i^0$ by conditioning, the inactive term after the subtraction with coefficient $k$ is at least $-(k-2pa)d_i^0$.

Put
$$
 \ell(y)=
 \begin{cases}
 2(L-h(y)) & y<1/2,\\
 0 & 1/2\le y\le3/4,\\
 L-h(2y-1) & y>3/4 .
 \end{cases}
$$
For any two forecasts, $h(g(y,z))\ge L-(\ell(y)+\ell(z))/2$. For the smaller one below half use the first line. If their sum exceeds $3/2$ use convexity of $v\mapsto L-h(\max(1/2,2v-1))$ on the upper half, evaluated at their average.

On the active event in the second experiment the two forecasts have marginal law $D$. In the first experiment two active marks give independent draws from $D$. As $p\ge q/a$, (3) follows from
$$
 \mathcal F(D):=(k-1-b)h(a)+\frac qa\mathbb E_{D^2} h(Y Y')
       -k\mathbb E_D h(Y)+b(L-\mathbb E_D\ell(Y))\ \ge\ 10^{-4}.      \tag{9}
$$
Indeed multiply by $p$, add the inactive terms of (8), and subtract $bh(t_i)$. We prove (9) for **every** finite law of mean $a$ on $[0,1]$.

## 4. Proof of the scalar inequality

The functional in (9) is concave on laws of fixed mean $a$. In fact
$$
 h(st)=st(1-\ln s-\ln t)-\sum_{j\ge2}\frac{s^jt^j}{j(j-1)}
$$
by continuity at zero. In the iid average the first term is affine at fixed mean and the remaining terms are negatives of squares of moments with positive coefficients.

**Eliminating values strictly between zero and half.** The first variation in the law, with the mean fixed, uses the function
$$
             f(v)=2(q/a)\mathbb E_D h(vY)-k h(v)-b\ell(v).
$$
On $0<v<1/2$,
$$
 v(1-v)f''(v)=k-2b-2(q/a)(1-v)\mathbb E\frac{Y}{1-vY}
        \le k-2b-2q\frac{1-v}{1-av}\le k-2b-\frac{2q}{2-a}<0 .
$$
Replace each mass in this open interval by a mixture of the endpoints of the same mean. The integral of $f$ cannot increase. It bounds the change in (9) from above by the tangent inequality for the negative squares. Now decompose the law of mean $a$ into laws of mean $a$ supported on at most two points. This follows by taking vertices of the polytope of weights on the remaining finite support with the mass and mean constraints. By concavity it suffices to consider laws supported on $\{0,t\}$ for $a\le t\le1$ and laws on $[1/2,1]$.

**A zero atom.** The weight at $t$ is $a/t$. Up to a constant independent of $t$, the expression in (9) equals $a$ times
$$
        F(t)= q\,h(t^2)/t^2-k\,h(t)/t+b(2L-\ell(t))/t .
$$
Write $J=t^2 F'(t)$. Up to $3/4$ we have
$$
 J=(2q/t)\ln(1-t^2)-k\ln(1-t)-2bL,\qquad
 J'=\frac{k-4q/(1+t)}{1-t}-\frac{2q}{t^2}\ln(1-t^2).
$$
The checker gives $J>0$ at the lower endpoint of the $a$ interval and $k>4q/(1+t)$ throughout, so $J>0$ up to $3/4$. Above $3/4$ add $b(L+2\ln(2-2t)-\ln(2t-1))$ to $J$. For $s=\sqrt{(1-t)/(1+t)}$,
$$
 (1-t)J'\le k-2b-2q(1+s^2-s)\le k-2b-3q/2\le0 .
$$
Here $-\ln(1-v)\le v/\sqrt{1-v}$ for $0\le v<1$, by $2\sinh(x/2)\ge x$ at $x=-\ln(1-v)$. Thus $F$ has its minimum at $a$ or at one. The corresponding values in (9) are
$$
 R(a)=(q/a)h(a^2)+bL-(1+b)h(a),\qquad
 E(a)=(k-1-b)h(a)-b(1-a)L .                                        \tag{10}
$$
Both exceed $10^{-4}$ by the checks in §5.

**Law on the upper half.** Let $d(y\Vert a)$ denote Bernoulli relative entropy. Put
$$
 B_a(y)=k d(y\Vert a)-\frac qa\big[
 d(ay\Vert a^2)+2(1-a)d(y/2\Vert a/2)+(2a-1)d(y\Vert a)\big].
$$
We claim
$$
                 \mathcal F(D)\ge R(a)+\mathbb E_D[B_a(Y)-b\ell(Y)]. \tag{11}
$$
To bound the decrease in the iid entropy from $h(a^2)$, first vary one input. This costs $\mathbb E d(aY\Vert a^2)$. Then vary the second. Given that the first took value $v$, the cost is $\mathbb E d(vY\Vert va)$. For fixed $y$ the function of $v$ here is convex by joint convexity of relative entropy, or by the log-sum inequality. Its expectation over the first input is at most its expectation on the endpoints $1/2,1$ with the same mean $a$. The two endpoint probabilities are $2(1-a),2a-1$. The term with coefficient $k$ in (11) uses $h(a)-\mathbb E h(Y)=\mathbb E d(Y\Vert a)$. This proves (11).

At $y=a$, $B_a$ and its first derivative vanish. Direct differentiation gives
$$
 y(1-y) B_a''(y)
 =k-q\left(1+\frac{1-y}{1-ay}\right)
     +\frac{q(1-a)y}{a(2-y)} .
$$
This is positive since $k>2q$. Thus $B_a(y)\ge0$. This suffices up to $y=3/4$. For fixed $y\ge3/4$, $B_a(y)$ decreases in $a$ on the intervals of the table. Indeed its second derivative in the displayed formula decreases with $a$ and we integrate twice from $a\le y$. It increases in $y$ on this range. Section 5 checks
$$
                       R(a)+B_a(y)-b\ell(y)\ge 10^{-4}
                         \qquad(3/4\le y\le1).                       \tag{12}
$$
This proves (9) and hence the theorem.

## 5. Finite checks and reproduction

All the numerical claims use [rational arithmetic](check.py). For $1\le v\le2$ the checker sums the first 16 terms for $2\operatorname{atanh}((v-1)/(v+1))$, rounding each term down in units of $10^{-14}$. The omitted tail is below one unit by a geometric series. Scaling by powers of two suffices for all the logs. The checker subdivides $a$ into intervals $[x,y]$ of length $0.001$.

* For (7), divide by $z(1-z)$ in the interior. Write $A(z)=(-\ln z)/(1-z)$, decreasing with limiting value one at $z=1$. The entropy quotient is $A(z)+A(1-z)$. The corresponding quotient for $j(z,r)$ is
$$
       rA(z)+\sum_{j\ge2}\frac{r^j(1+z+\cdots+z^{j-2})}{j(j-1)}.
$$
  This follows by expanding $-(1-z)\ln(1-z)$. Retain terms through $j=7$. Use $r=2(x-0.003)-1$ and $q/y$ in the two factors for a lower bound. On each of 512 equal subintervals for $z$, use each term's smaller endpoint value. At zero and one (7) is immediate.
* For (10), $R'(a)=q(h'(a^2)+\ln(1-a^2)/a^2)-(1+b)h'(a)$ is positive by bounding the first parentheses at $y$ and the last derivative at $x$. Both functions being evaluated are decreasing, as seen by differentiation or the log series. Evaluate $R$ at the left end of the whole interval. For $E$ use that $h(a)/(1-a)$ increases, checking positivity of the bracket before multiplying by the lower bound for $1-a$.
* For (12), on each subinterval $[v,w]$ of $[3/4,1]$ check $R(x)+B_y(v)-b\ell(w)$. Bisect when needed, allowing at most 14 levels.

The [recorded output](checked.txt) gives lower bounds in units of $10^{-7}$ for the margin in the divided form of (7), $R$, $E$ and the left side of (12), respectively. From this directory with Python 3.10 or later run

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~
