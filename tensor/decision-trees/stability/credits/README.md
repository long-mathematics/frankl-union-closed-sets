# Failed deletions and a stronger entropy bound under a frequency cap

[Decision-tree proof](../../) · [Previous frequency correction](../) · [Local allocations](../../../../research/feedback/adaptive/) · [Rational checks](check.py) · [Output](checked.txt) · [Research log](../../../../research/ongoing.md)

**Research draft for independent review, 23 December 2026.** Use bits for entropy. Let $X$ have a probability law increasing under inclusion on a finite nonempty union-closed family $F$. The empty row is optional. Write $p_i=\Pr(i\in X)$ and $P=\sum_i p_i$. We prove
$$
 \max_i p_i\le 17/40\quad\Longrightarrow\quad
              H(X)\le 2P(1-0.02599662).                             \tag{1}
$$
Thus for uniform counting on $n>0$ points,
$$
                    \boxed{\ \log_2 |F|<0.827903\,n\ } .
$$
This improves [the earlier estimate](../#4-a-frequency-cap-and-an-exterior-trace) of $0.829854\,n$ under the same cap. It does not establish an unrestricted frequency of $0.425$. For $|F|>1$ the new bound requires more than $1.207871\log_2|F|$ points.

A second inequality applies **without any frequency cap**. For uniform counting let $m=|F|$, $s=\sum_{Y\in F}|Y|$ and let $e$ count the unordered pairs of rows differing by a single point. Then
$$
                \boxed{\ 2m\log_2 m\le 3s+e\ }.                      \tag{2}
$$
In particular the gap $2s-m\log_2 m$ is at least half the number of failed one-point deletions. The full cube attains equality in (2).

## 1. What an earlier witness prevents

Allow a finite random label $E$ and a row from a union-closed family with an increasing law given that label. All probabilities below include the labels. Define
$$
 L=H(X\mid E),\quad D=2P-L,\quad
 r_i=\Pr(i\notin X,\ X\cup\{i\}\in F_E),\qquad R_i=p_i-r_i,\quad R=\sum_iR_i .
$$
Increasing masses give $R_i\ge0$. For a fixed order let $x_i$ be the conditional probability of presence given the label and earlier bits. Put
$$
 A_i=\mathbb E(2x_i-1)_+,\qquad
 g(x)=h(x)-2\min(x,1-x),
$$
where $h$ is binary entropy. We have $g\ge0$ by concavity, and
$$
              \sum_i\mathbb E g(x_i)=2\sum_i A_i-D .                \tag{3}
$$
Use the [marked omissions and upward matches](../../#2-matching-omissions-to-larger-rows) separately for each label in this order. Let $M_i$ be $p_i$ minus the probability of a marked omission at $i$. Marks match injectively to larger rows having the same earlier bits, so their mass is at most the sum of smaller child masses at the split nodes, namely $p_i-A_i$. Every paired omission must be marked since its completion avoids every other mark. Those same pairs contribute at least $r_i$ to the sum of smaller child masses. Thus
$$
                   A_i\le M_i\le R_i .
$$
For $0<q<1$ set
$$
 r=-\log_2(1-q),\qquad e_q=-\log_2(4q(1-q)),\qquad B=(D+e_q P)/r .
$$
The marked intervals give $L\le-P\log_2 q-(P-\sum_iM_i)\log_2(1-q)$, so $\sum_i M_i\le B$. Indeed each row's interval, with its present bits required and its marks forbidden, has the corresponding product probability and these intervals are disjoint within each label. Apply the entropy bound by cross entropy, then average.

**Witness estimate.** Give the points independent, identically distributed continuous clocks and read in increasing order. Let $T$ consist of those read by a fixed time, with each point included with probability $z$. Then
$$
                 \mathbb E_{\rm order}\,{\bf1}_{i\in T}M_i
                       \ \ge\ z^2 R_i/2 .                            \tag{4}
$$
To prove this fix the label and an occurrence of $i$ at $Y$. If $Y\setminus\{i\}$ is present, any matched omission sent to $Y$ must come from that row. In fact the source is the largest row inside $Y$ omitting $i$ by the matching construction. Thus at least the difference of the two masses is unused, contributing with probability $z$. If no row inside $Y$ omits $i$, the occurrence cannot be used at all. In the remaining case the deletion fails but some subrow omits $i$. The union of all such subrows belongs to the family, so it misses a further point $j\in Y\setminus\{i\}$. This is the same implication $j\preceq i$ as in the [allocation proof](../../../../research/feedback/links/#2-proof). Choose one such $j$ before drawing clocks. If both points lie in $T$ and $j$ comes first, no eligible source has the required earlier bits. This event has probability $z^2/2$. Summing the unused masses proves (4).

For $q=1/2$ and the whole order, (4) gives $D\ge R/2$. Under the uniform law $R=(s-e)/m$, proving (2).

## 2. Retaining more entropy in the two-copy argument

Take $p=17/40$, assume all pooled $p_i\le p$, and set
$$
         \lambda=1-h(3/4),\quad \kappa=0.95357,\quad b=1-2p .
$$
Write $J$ for any common upper bound on the union entropy conditioned on both labels in the following experiments. The expected log size of the union product of two independent labelled families works. For one increasing law we can take $J=L$, since the union is in $F$ and its probability under the input law is at least that of either input. Cross entropy against the input law proves the bound.

For a fixed order and prefix $T$, sample two independent labels and their prefixes independently. Then use a shared fresh uniform random number to sample the two bits at every later position, comparing it with the two conditional probabilities. Given the two histories, both marginal transitions are the prescribed ones. As in [the earlier argument](../#2-a-fixed-prefix), conditioning each output bit on the full histories of both inputs gives a lower bound on the union entropy. Put
$$
               B_i=2p_i(1-2p_i),\qquad C_i=4\lambda p_i^2 .
$$

**Inside the prefix.** For two independent copies $x,y$ of $x_i$ the contribution is $\mathbb E h(x+y-xy)$. Round $y$ randomly to adjacent endpoints of $0,1/2,1$, preserving the mean. This decreases the bound by separate concavity. Round $x$ the same way but keep the exact improvement when the rounded $y$ is zero. That event has probability $1-2p_i+A_i$ and the improvement then is $\mathbb E g(x_i)$. With both rounded the entropy is $4(p_i-A_i)(1-p_i)-4\lambda(p_i-A_i)^2$. Since $A_i\le p_i$, the contribution is at least
$$
        2p_i+B_i-C_i-4[1-(1+\lambda)p_i]M_i+b\,\mathbb E g(x_i).   \tag{5}
$$
Here $A_i$ can be increased to $M_i$ in the error term because the bracket is positive.

**After the prefix.** With current forecasts $x,y$ the union probability is $\max(x,y)$. The estimate $h(t)\ge2t-2(2t-1)_+$ gives at least $2p_i+\mathbb E|x-y|-4M_i$ after averaging. Write $u,u'$ for the independent forecasts at $i$ given just the respective prefixes and labels. Conditional Jensen gives $\mathbb E|x-y|\ge\mathbb E|u-u'|\ge2\mathbb E(p_i-u)_+$. We claim that
$$
             2(p_i-u)_+\ge 2p_i(1-2u)-\kappa g(u).                 \tag{6}
$$
It is immediate for $u\ge1/2$ or $p_i=0$. For $0<p_i\le1/2$ the required payment is piecewise linear on $[0,p_i]$ and $[p_i,1/2]$, vanishing at zero and half. Thus concavity on this half interval reduces it to $\kappa g(p_i)\ge B_i$. The ratio $g(x)/(2x(1-2x))$ decreases on $(0,1/2)$. Indeed put $t=1-2x$. The entropy series $h(x)=1-\sum_{j\ge1}c_jt^{2j}$ has positive $c_j=1/((2j)(2j-1)\ln 2)$ of sum one. The ratio is $\sum_j c_j(1+t+\cdots+t^{2j-2})$. The [rational check](check.py) verifies the endpoint at $p$. Thus the suffix contribution is at least
$$
                    2p_i+B_i-4M_i-\kappa g_i(T),\quad
                    g_i(T)=\mathbb E g(u).                         \tag{7}
$$

## 3. Average over stopping times

Use independent rate-one exponential clocks, let $T=T(t)$ be the prefix by time $t$, and write $z=1-\exp(-t)$. Put
$$
   G(t)=\mathbb E_{\rm order}\sum_{i\in T(t)}\mathbb E g(x_i).
$$
Then $G(0)=0$, $G(t)\le 2B-D$ by (3), and
$$
 G'(t)=\mathbb E_{\rm order}\sum_{i\notin T(t)}g_i(T(t)).
$$
Indeed, conditional on all other clocks, the density of arrival for a given point equals its probability of still waiting. The forecast at arrival uses exactly the points already read. Equivalently differentiate the finite sum of the corresponding integrals.

Sum (5) and (7) and average over clocks. The positive term recovered from the prefix $M_i$ in (5) is at least $2(1+\lambda)z^2\sum_i p_i R_i$ by (4). We may replace $p_i$ there by $p$ using
$$
 B_i-2p_i b=4p_i(p-p_i)\ge2(1+\lambda)z^2(p-p_i)R_i .
$$
Also $\sum_i C_i\le4\lambda pP$. The net loss from the $M_i$ is therefore bounded by
$$
 4\min(B,R)-2(1+\lambda)pz^2R\le [4-2(1+\lambda)pz^2] B ,
$$
as the expression on the left is largest at $R=B$. We conclude
$$
 2P(b-2\lambda p z)
 \le J-L-D+[4-2(1+\lambda)p z^2]B+\kappa G'(t)-bG(t).              \tag{8}
$$

Set $U=0.755$, $q=0.513$, $c=b/\kappa$, $x=\exp(-cU)$ and
$$
 I_j=\frac{1-\exp(-(c+j)U)}{c+j},\quad
 N=bI_0-2\lambda p(I_0-I_1),\quad
 M=4I_0-2(1+\lambda)p(I_0-2I_1+I_2)+2\kappa x .
$$
Integrate (8) against $\exp(-ct)$ from zero to $U$. The last two terms integrate to $\kappa xG(U)\le\kappa x(2B-D)$. Hence
$$
             2PN\le I_0(J-L)+MB-(I_0+\kappa x)D .
$$
Substitute $B=(D+e_q P)/r$. With
$$
 d=M/r-I_0-\kappa x,\qquad \delta=(N-Me_q/(2r))/d,\qquad \eta=I_0/d
$$
this gives the labelled form
$$
              \boxed{\quad L\le 2P(1-\delta)+\eta(J-L).\quad}       \tag{9}
$$
The [constant check](checked.txt) proves $d>0$, $\delta>0.02599662$ and $0.2597558<\eta<0.2597559$. When using the rounded constants the sign of $J-L$ matters. With $J=L$ this gives (1).

## 4. Verification

Run from this directory with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py | diff -u checked.txt -
(cd .. && python3 -IB check.py | diff -u checked.txt -)
(cd ../.. && python3 -IB check.py | diff -u checked.txt -)
~~~

The new checker uses rational bounds on natural logs from the series for twice the inverse hyperbolic tangent and alternating Taylor bounds on exponentials. It checks (2) for all 4,959 nonempty union-closed families on four labelled points and checks the unavailable matches at all 476,064 positions in their 119,016 reading orders. It also tests the numerical consequence of (9) using product sizes on all 7,381 unordered pairs of nonempty three-point families with equal probabilities, mixing with a singleton family consisting of the empty row when needed to reach the cap. None of these mixtures has a negative product gap. The proof for all orders, increasing laws and arbitrary labels is analytic and awaits independent review.
