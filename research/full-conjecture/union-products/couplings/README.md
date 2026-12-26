# Coupling two increasing laws on two points

[Different matchings](cycles.md) · [Conditional block theorem](blocks.md) · [Optimized product rates](../rate-equivalence.md) · [Uniform family comparison](../) · [Exact checks](check.py) · [Output](checked.txt) · [Research log](../../../ongoing.md)

**Research draft, 26 December 2026 UTC.** A law is admissible if its support is union-closed and its probabilities are weakly increasing along inclusions within the support. We prove a two-law entropy bound on two points. Both input laws can be nonuniform, and the output is an actual union of the two inputs. The weights for each law are fixed before seeing the other law. This gives an asymptotic half-frequency result allowing dependence within pairs of columns.

## 1. Statement and weights

Use bits. Let $h$ be binary entropy, $q_i(X)=\Pr(i\notin X)$, and write $X_i$ for a membership bit. For each admissible law on $\{1,2\}$ assign weights $a_i(X)$ of sum $H(X)$. Unless otherwise specified these are the two conditional entropy increments in the following order.

* For an upward-closed support, read the **less frequent** point first, breaking ties by its index.
* For a three-member chain, read the point in its middle member first.
* For support $\{\varnothing,\{1,2\}\}$ use half the entropy on each point.
* For a singleton or a law varying on one bit only, use its individual bit entropies.

These rules agree on overlaps. In particular $0\le a_i(X)\le h(q_i(X))$. Every weight vector is a convex combination of chain rule allocations.

**Theorem.** For each pair of admissible laws there is a coupling with
$$
 H(X\cup Y)\ \ge\ \sum_{i=1}^2 \big[q_i(Y)a_i(X)+q_i(X)a_i(Y)\big].      \tag{1}
$$
Averaging over two independent names of laws drawn from any common distribution yields the [first rate inequality](../rate-equivalence.md#1-two-equivalences) in dimension two even if enlargement of the union is forbidden. The [earlier finite checks](../) for uniform inputs compare the log sizes of union products. Here the coupling has to preserve the two prescribed marginals.

We shall use
$$
 4z(1-z)\le h(z)\le 1,\qquad h(z)/z\text{ decreasing on }(0,1].
$$
For the first inequality expand $1-h((1-s)/2)$ as the sum of $s^{2j}/(2j(2j-1)\ln2)$ over $j\ge1$. The positive coefficients sum to one by continuity. The other facts follow from concavity. In particular $h(z)\ge 2z$ on $[0,1/2]$. For $z\le1/3$ we have $h(z)\ge (11/4)z$, since $3h(1/3)=3\log_2 3-2>11/4$ by $3^{12}>2^{19}$.

For a single bit, an admissible omission probability lies in $[0,1/2]\cup\{1\}$. With omission probabilities $a,b$ in that range, nest the events of omission. Then
$$
             h(\min(a,b))\ge b h(a)+a h(b).                          \tag{2}
$$
Indeed if $a\le b\le1/2$, use $(1-b)h(a)\ge a\ge a h(b)$. An argument equal to one gives equality. After specifying the other bit in an admissible law, every non-null conditional law is admissible on its one remaining bit.

## 2. A common order

Suppose for both laws that at point 1 each row omitting the point has a partner obtained by adjoining it, of at least the same probability. Then (1) holds if both weight vectors are obtained by reading point 1 first.

Write $q=q_1(X)\le r=q_1(Y)\le1/2$, interchanging laws as needed. Couple the first omissions by nesting, and conditionally nest the second omissions given the first pair, using the original conditional laws. Let $a,b$ be the conditional probabilities of the second omissions on the two sides, each determined by its own first bit. By conditioning and (2) the output entropy is at least
$$
                        h(q)+\mathbb E[b h(a)+a h(b)] .
$$
In the target the first charges are $r h(q)+q h(r)$ and the second charges use products of the means. The two covariance terms can cost at most
$$
             q(1-r)(\lambda_q+\lambda_r),\qquad
                     \lambda_z=(1-2z)/(1-z).
$$
Indeed the covariance of functions of the two omission indicators is $q(1-r)$ times the product of the two differences. The oscillation of $h$ is at most one. The two values of $a$ differ by at most $\lambda_q$, since the second-bit law given presence contains at least $q/(1-q)$ times the second-bit law given omission by the partner assumption. The same argument applies to $b$. A constant first bit gives zero covariance.

For $q>0$ the first charges leave enough slack because
$$
 \frac{h(q)}q-\lambda_q\ \ge\ 4(1-q)-\lambda_q\ \ge\ 2\ \ge\ \frac{h(r)}{1-r}+\lambda_r .
$$
The gap between $4(1-q)-\lambda_q$ and $2$ is $(1-2q)^2/(1-q)$. This proves the common-order claim, with $q=0$ immediate.

For two upward-closed supports both coordinates meet the partner assumption. If their chosen orders agree we are done. Otherwise take the order chosen by $X$. In $Y$ changing to this order moves $I(Y_1;Y_2)$ of weight to the point of larger omission probability in $X$, so the bound proved in the common order is sufficient. Two three-member chains with the same middle member are also covered. The same holds for a chain and an upward-closed support whose chosen first point is in the chain's middle member.

## 3. Small supports

A constant input leaves a projection of the other, which suffices by the weight bounds. Suppose $Y$ varies only at point 1 and point 2 is always absent in $Y$. Reveal $X_2$ and then use (2) on the first bits, keeping the law of $Y$ the same given either value. The entropy is at least
$$
       H(X_2)+q_1(Y)H(X_1\mid X_2)+q_1(X)H(Y).
$$
This suffices since $H(X_2)\ge a_2(X)$. The case of a varying bit with the other always present is included among upward-closed supports.

Suppose $Y$ varies between $\varnothing$ and the full set with empty probability $r\le1/2$. By the cases already handled we may assume $X$ has the full set in its support. Put $z=\Pr(X\ne\{1,2\})$ and $c=H(X\mid X\ne\{1,2\})$, ignoring the trivial $z=0$ case. Align the event that $Y$ is empty with the event that $X$ is non-full by nesting, then draw $X$ on the latter event with its original conditional law. Put $s=(q_1(X)+q_2(X))/2$. We have $s\le z$ and $s\le1/2$ since the full row has probability at least that of the empty row. With $l=\min(r,z)$ the required comparison is
$$
                     h(l)+lc\ge r[h(z)+zc]+s h(r).
$$
For $l=r$ use $(1-s)h(r)\ge r\ge r h(z)$. For $l=z$ use $(1-r)h(z)\ge z\ge s h(r)$.

## 4. Opposite orders with a nested omission

Suppose $X$ is a three-member chain with middle row $\{1\}$. Set
$$
 u=q_1(X),\quad m=\Pr(2\notin X\mid1\in X),\quad v=q_2(X)=u+(1-u)m .
$$
Then $u\le1/3$ and $u\le(1-u)m$, $m\le1/2$. Let $Y$ be read in order $2,1$ with omissions $w=q_1(Y),t=q_2(Y)\le1/2$. The target is
$$
             D=w h(u)+t(1-u)h(m)+v h(t)+uH(Y_1\mid Y_2).             \tag{3}
$$

When $t\le m$, draw $X_1$ and $Y_2$ independently. Conditional on $X_1$, the required omission probability of $X_2$ is either one or $m$, so we can force $X_2$ absent whenever $Y_2$ is absent, adding further omissions at random as needed. Couple $Y_1$ with $X_1$ by (2) given $Y_2$, then draw $X_2$ as just described. The second output bit is $Y_2$. The output entropy is at least
$$
                     h(t)+w h(u)+u H(Y_1\mid Y_2).
$$
This suffices since $(1-v)h(t)=(1-u)(1-m)h(t)\ge t(1-u)h(m)$.

For opposite three-member chains this completes the proof by interchanging their roles and the point names if needed. Indeed choose $Y$ as the chain with the smaller first-read omission, so $t\le u\le m$.

## 5. A chain and an upward-closed support

The remaining case has $Y$ upward-closed in support, read in order $2,1$, with $w\le t\le1/2$ and $m<t$. Put
$$
 \alpha=\Pr(2\notin Y\mid1\notin Y),\qquad
 \beta=\Pr(2\notin Y\mid1\in Y).
$$
Both are at most $1/2$, with $\alpha=0$ permitted when $w=0$, and $t=w\alpha+(1-w)\beta$.

**Case $u\le w$.** Nest the first omissions, so $X_1$ is the first output bit. Draw $Y$'s second bit with its conditional law given its own first bit, independently of $X_1$ given $Y_1$. Conditional on $X_1$ present the omission probability of $Y_2$ is
$$
                       r=(t-u\alpha)/(1-u)\le1/2 .
$$
In that branch couple $X_2$ of omission probability $m$ to $Y_2$ by nesting. In the other branch $X_2$ is always absent. This gives entropy
$$
                 J=h(u)+u h(\alpha)+(1-u)h(\min(m,r)).
$$
Subtracting (3) and using $H(Y_1\mid Y_2)\le1$ gives
$$
 J-D\ge(1-w)h(u)-u+u[h(\alpha)-h(t)]
         +(1-u)[h(\min(m,r))-t h(m)-m h(t)].                         \tag{4}
$$
If $r<m$, then $\alpha>t$ and the last bracket is at least $2r-2t$. Thus the last term costs at most $2u(\alpha-t)\le u(1-2t)$, paid by $(1-w)h(u)-u\ge u(1-2w)$.

If $r\ge m$, the last bracket is at least $m(1-2t)$. Using $(1-u)m\ge u$ and $h(u)\ge(11/4)u$, (4) divided by $u$ is at least
$$
                    \tfrac{11}4(1-w)-1-2t+2\alpha .                 \tag{5}
$$
The probability $w(1-\alpha)$ is at most $(1-t)/2$ by the partner property at point 1. Insert $2\alpha\ge\max(0,(2w+t-1)/w)$. On $w\le t\le1/2$ the resulting lower bound is minimized at $t$ equal to $1-2w$ clipped to this interval, since its slopes are $-2$ and $1/w-2$. For $w\le1/4$ it is at least $1/16$. For $1/4\le w\le1/3$ the minimum is $(5w-1)/4\ge1/16$. For $1/3\le w\le1/2$ it is $19(1-w)/4-1/w$, positive by concavity and its endpoint values.

**Case $w<u$.** Nest the first omissions, so the first output bit is $Y_1$. Generate $X_2$ using its own first bit. Given $Y_1$ absent, $X_2$ is absent. Given $Y_1$ present, its omission probability is $l=(v-w)/(1-w)$. Couple $Y_2$ by nesting the second omissions given $Y_1$. This gives
$$
                    J=h(w)+w h(\alpha)+(1-w)h(\min(l,\beta)).
$$
If $l\ge\beta$ then $J=H(Y)$. Its excess over (3) is
$$
 (1-u)[H(Y_1\mid Y_2)+(1-m)h(t)-t h(m)]-w h(u)\ge0.
$$
Indeed the last two terms in the bracket have nonnegative sum by (2), and $H(Y_1\mid Y_2)\ge2w$ by the partner property.

If $l<\beta$, the entropy of the three probabilities $w,v-w,1-v$ gives
$$
                J=h(v)+v h(w/v)+w h(\alpha).
$$
As $v\ge2u>2w$,
$$
 v h(w/v)-u H(Y_1\mid Y_2)
 \ge(v-u)h(w/v)\ge w\ge w h(u).
$$
It remains to prove $h(v)+w h(\alpha)\ge t(1-u)h(m)+v h(t)$. For $v\le1/2$ use (2) and $h(v)\ge(1-u)h(m)$. Otherwise $0<2v-1\le w$ since $l<\beta\le1/2$. The left side is at least $1-(2v-1)^2+2w\alpha$ and the right side at most $t(1-u)+v\le1-(1-u)(1-2t)$. Finally
$$
        (1-u)(1-2t)+2w\alpha\ge(1-u)w\ge w^2
$$
since $2t\le 2w\alpha+1-w$. This completes the proof.

## 6. Verification

Run `python3 -IBS check.py | diff -u checked.txt -` with Python 3.10 or later. The test constructs couplings, checks their marginals and compares actual union entropy with the assigned charges. It collects rational coefficients of the logarithms of prime factors. Vanishing coefficients give equality. Otherwise the bit length of $p^k$ gives consecutive integer bounds on $k\log_2 p$ for each prime $p$, and the lower bound on the combination has to be positive. It covers a finite grid. The continuum proof and [block application](blocks.md) await independent review.
