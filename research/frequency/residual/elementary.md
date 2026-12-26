# The residual entropy curve at small frequencies — elementary proof for the shorter interval

[Stronger theorem](README.md) · [Threshold paper](../conditional/) · [Rational checks](check.py) · [Output](checked.txt) · [Research log](../../ongoing.md)

**Research draft for independent review, 26 December 2026 UTC.** In [§9 of The residual entropy curve of union-closed families](https://hexagonmath.org/pdf/2612.07043v1#page=11), David Ganz asks about the entropy attainable at small maximum frequency. We obtain the one-bit answer throughout a positive interval. The proof couples just two of the inputs to a many-fold union. It also gives the equality cases.

## 1. Statement

Use nats. Write $a=\ln2$ and $h$ for binary entropy. Let $P$ be a probability law supported on a finite union-closed family $F$, $|F|\ge2$, with every point probability at most $u$. The law can give zero probability to some members. Put
$$
      E(u)=\sup_{F,P}\frac{H(P)}{\ln |F|}.
$$
For
$$
       0<u\le1/400\qquad\text{or}\qquad
       u=1-2^{-1/k}\quad(k=2,3,\ldots),
$$
we prove
$$
                         E(u)=h(u)/a.                               \tag{1}
$$
At each such $u$, equality for a finite pair $F,P$ requires a power set after removing unused points and duplicate incidence columns, with independent membership bits of probability $u$. These examples attain equality.

In particular
$$
                    \lim_{u\downarrow0}\frac{E(u)}{u\ln(1/u)}
                          =\frac1{\ln2}.
$$
For the minimum residual entropy fraction $R_m(u)$ after revealing all points of frequency at most $u$ in a uniform family of size $m$, [Ganz, Theorem 1.1](https://hexagonmath.org/pdf/2612.07043v1#page=2) therefore gives $\lim_m R_m(u)=1-h(u)/a$ at these caps. The question of (1) throughout $0<u<1/2$ remains open. It would imply Frankl's conjecture. The results here give no increase of the unrestricted global frequency bound.

## 2. Independent forecasts

Use the fixed-entropy calculation of [Pebody, Lemma 8](https://arxiv.org/pdf/2211.13139v1#page=2) and the power ratio from [Ho](https://arxiv.org/abs/2601.19327), also used by [Ganz, §4](https://hexagonmath.org/pdf/2612.07043v1#page=6). We supply the details. Define
$$
 g(t)=e^t h(e^{-t}),\qquad
 g'(t)=-e^t\ln(1-e^{-t})=\sum_{j\ge0}e^{-jt}/(j+1),\quad t>0.
$$
Thus $g$ increases from zero to infinity, is concave, and $g'$ is log-convex by Hölder. Suppose $Z\in[0,1]$ has mean $q>0$, let $T=-\ln q$ and choose $t$ by $qg(t)=\mathbb E h(Z)=e$. Then $0\le t\le T$ by Jensen. For independent copies $Z_1,\ldots,Z_n$ and any $b\in[0,1]$,
$$
              \mathbb E h(bZ_1\cdots Z_n)\ge
                    q^n e^{nt}h(be^{-nt}).                         \tag{2}
$$
For $b>0$, tilt each law by $Z/q$. Under the tilt the mean of $g(-\ln Z)$ is $g(t)$. After division by $bq^n$ the left side is the tilted expectation of $g(-\ln b-\sum\ln Z_j)$. Apply Jensen successively in the variables $g(-\ln Z_j)$. Indeed $v\mapsto g(g^{-1}(v)+s)$ is convex for $s\ge0$, since its derivative at $v=g(t)$ is $g'(t+s)/g'(t)$, nondecreasing by log-convexity. Continuity handles zero arguments and $b=0$ is trivial.

For $n>1$, $g(nt)/g(t)$ is strictly decreasing while $e^{-nt}\ge1-e^{-t}$. To see this put $x=e^{-t}$ and
$$
  U(x)=\frac{\ln x\ln(1-x)}{h(x)},\qquad Q(x)=\frac{g(t)}{g(nt)}
                              =\frac{x^{n-1}h(x)}{h(x^n)} .
$$
The reciprocal of $U$ is $\int_0^1[x^s+(1-x)^s]\,ds$, strictly concave and symmetric. Differentiation gives $xQ'(x)/Q(x)=(U(x)-U(x^n))/\ln x$. This is negative for $x^n>1-x$, proving the claim.

Take $q=1-u$. At $q^k=1/2$, (2) with $b=1,n=k$ gives
$$
           \mathbb E h(Z_1\cdots Z_k)\ge q^k g(kt)
                             \ge\frac{a}{h(u)}e,                   \tag{3}
$$
strictly for $0<e<h(u)$. More generally the multiplier is $h(q^k)/h(u)$ whenever $q^k\ge u$, extending [Sawin's two-input bound](https://arxiv.org/abs/2211.11504) in this regime. Taking $k$ nearest to $a/T$ already proves the claimed limit after the chain rule argument below. We now remove the rounding loss at small $u$.

## 3. Correcting the last two draws

Suppose $0<u\le1/400$. Set
$$
 k=\lceil a/T\rceil,\quad n=k-2,\quad c=\tfrac12 q^{-n}\in[q^2,q].
$$
Use $n$ independent forecasts as above and two more, $V,W$, each with the law of $Z$. Their pair is independent of the first $n$. No independence is required between $V,W$. For $x,y\in[0,1]$ put
$$
             B(x,y)=\max\{xy,\min(c,x,y)\},\qquad B=B(V,W).
$$
This is a feasible common omission probability for two bits of omission probabilities $x,y$, since $x+y-1\le xy\le B(x,y)\le\min(x,y)$. It gives $B(q,q)=c$.

**Claim.** We have
$$
      \mathbb E h(BZ_1\cdots Z_n)\ge a e/h(u),                        \tag{4}
$$
with strict inequality for $0<e<h(u)$. By (2) it suffices to prove, with $d=1-e/h(u)$,
$$
       \mathbb E h(Be^{-nt})/a\ \ge\ (1-d)e^{n(T-t)}.                \tag{5}
$$
Concavity of $g$ gives
$$
 n(T-t)\le nd\,g(T)/g'(T)
 = nd\,h(u)/\ln(1/u)\le a(1+1/\ln400)d<.82d.                       \tag{6}
$$
The final strict inequality here is for $d>0$. We used $n\le a/u$ and $h(u)\le u(1+\ln(1/u))$.

**Near maximal bit entropy.** Suppose $0\le d\le .06$. Pinsker gives
$$
  2\mathbb E(V-q)^2\le\mathbb E D(\mathrm{Ber}(V)\Vert\mathrm{Ber}(q))
                    =h(u)d.
$$
Since $|B(x,y)-c|\le|x-q|+|y-q|$, this yields $\|B-c\|_2\le\sqrt{2h(u)d}$. It follows that
$$
 \begin{aligned}
 \|2Be^{-nt}-1\|_2
 &\le e^{n(T-t)}-1+\frac{e^{n(T-t)}}{c}\sqrt{2h(u)d}\\
 &\le .82(1.051)d+\frac{1.051}{(399/400)^2}\sqrt{.035d}
 \le .42\sqrt d .
 \end{aligned}
$$
Here $h(u)<.0175$ and $\exp(.82\cdot.06)<1.051$. The inequality $h(z)/a\ge1-(2z-1)^2$ follows by expanding $1-h((1-s)/2)/a$ in even powers of $s$ with nonnegative coefficients summing to one. Hence the left side of (5) is at least $1-.42^2d$. The right side is at most $(1-d)e^{.82d}\le1-.18d$ by concavity. This proves (5), strictly for $d>0$ in this range.

**Smaller bit entropy.** Take $.06\le d<1$ and let $g(t_*)=.94g(T)$, so $0<t\le t_*$. By (2), concavity of $h$, and $\mathbb E B\ge\mathbb E VW\ge1-2u$,
$$
       \mathbb E h(BZ_1\cdots Z_n)
          \ge q^n\mathbb E B\, g(nt)\ge q^n(1-2u) g(nt).
$$
Since $nT<a$, the monotonicity in §2 reduces the comparison with $a g(t)/g(T)$ to $t=t_*$. There (6) gives $e^{-nt_*}\le q^n\exp(.82\cdot .06)$, and $g(s)\ge4a(1-e^{-s})$. With $q_0=399/400$ and $1/(2q)\le q^n\le1/(2q^2)$ we get
$$
 \frac{q^n(1-2u)g(nt_*)}a
 \ \ge\ \frac{2(2q_0-1)}{q_0}
             \left(1-\frac{1.051}{2q_0^2}\right)>.94.
$$
Indeed $(1-2u)/q=2-1/q$ is increasing in $q$. This proves (4). The case $e=0$ requires only nonnegativity.

## 4. From bits to sets

For either (3) or (4), if the actual common omission mean is $q'\ge q$, multiply **each** forecast by an independent Bernoulli variable of mean $q/q'$. The mean becomes $q$, and the mean bit entropy is multiplied by $q/q'$. The left side is multiplied by $(q/q')^k$ since $B(0,y)=B(x,0)=0$. Thus both bounds still hold at the original mean, strictly for $e>0$ and $q'>q$.

In any fixed point order generate $k$ copies of the input row. At the discrete caps use independent copies. For the small interval take the first $n$ copies independently and separately generate the final pair. At each step of this pair take the two conditional omission probabilities given their **own** respective pasts, and couple the next bits with common omission probability $B(x,y)$. The transition marginals preserve each row law by induction. The two forecasts have the same distribution as the forecasts in the independent arms. Their joint law need not be a product, which is why (4) was proved for an arbitrary pair.

Let $U$ be the union of these $k$ rows. Its entropy increment is bounded below by conditioning on all individual pasts, since they determine the union past. This gives the left side of (3) or (4) at the given position. Summing proves
$$
                \ln |F|\ \ge\ H(U)\ \ge\ \frac{a}{h(u)}H(P).
$$
Only the first inequality requires closure. The coupling bound applies to arbitrary input laws.

Suppose equality holds between the outer quantities. At each step either the input bit is determined by the past, or its marginal is $u$ and its conditional entropy is $h(u)$ by strictness in the bit estimate. The latter bit is independent of the past. The $r$ bits of the second kind are independent, and the row on the support is a function of them. Since $H(P)=r h(u)$, equality gives $|F|=2^r$. All $2^r$ traces occur with positive mass, so projection to these bits is a bijection on $F$. Its inverse preserves unions, and each extra bit is therefore constant or an OR of some of these bits. Constant one and an OR of two or more have frequency above $u$. This proves the classification.

## 5. Checks

From this directory run `python3 -IBS check.py | diff -u checked.txt -`. The checks use rational comparisons and cover the constants in §3, feasibility of the pair transition on a grid and the mean adjustment on finite tables. They do not constitute a formal verification of the analytic argument.
