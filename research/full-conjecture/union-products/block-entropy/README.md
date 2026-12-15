# How much information must survive when blocks have many completions?

Research draft for independent review · 14 December 2026 · [Rank bound](../support-rank.md) · [Block compression](../eight-blocks.md) · [Exact checks](checked.txt)

Let $F$ be a finite union-closed family with $m\ge2$ distinct rows. Partition its union into nonempty blocks. For a uniform row $X$ write $S$ for the set of blocks it meets, $p_i=\Pr(i\in S)$ and $p=\max p_i$. For each block $i$ write $V_i$ for its points. Count the **distinct exterior traces among rows meeting the block** by
$$
 n_i=|\{X\setminus V_i:X\in F,\ X\cap V_i\ne\varnothing\}|.
$$
Thus $a_i=mp_i/n_i$ is the average number of nonempty completions per such trace. Put $B=\{i:a_i<4\}$, $G=\{i:a_i\ge4\}$ and $S_D=S\cap D$. Logs are natural.

**Theorem.** If $p\le1/2$, then
$$
 \boxed{\quad H(S_B\mid S_G)\ \ge\ \frac{161}{75}(1-2p)\ln m.\quad} \tag{1}
$$
In particular, if every block has at least four occupied completions on average, some block meets at least half the rows. In the strict sub-half case there must be at least $\lceil(161/75)(1-2p)\log_2 m\rceil$ blocks with fewer than four on average. Even knowing the entire pattern on the other blocks must leave the entropy in (1).

To apply this to a counterexample to Frankl, group points under distinct maximal incidence columns, keeping a representative in each block. Assign each other point to **any** representative whose column contains its own. Then a block is met exactly when its representative is present. Inequality (1) must hold for every such assignment. There is no bound on the sizes of the generators. The argument leaves the case of many blocks with few completions open. For singleton blocks the condition $a_i<4$ always holds.

A stronger version uses any order of the blocks. Set
$$
 \lambda_i=\min\{1,\tfrac{76}{33}(1/a_i-1/4)_+\}.
$$
Then
$$
 \sum_i\lambda_i H({\bf1}_{i\in S}\mid S_{<i})
 \ \ge\ \frac{161}{75}(1-2p)\ln m. \tag{2}
$$
Here $S_{<i}$ records exactly which earlier blocks are met. Reading $G$ first gives (1). Among all orders, sorting by nondecreasing $\lambda_i$ gives the smallest left side by the entropy chain rule and conditioning. For example if $p\le0.425$, (1) requires at least $0.322\ln m$ nats even after revealing $S_G$.

**At the true infimum.** Let $c$ be the infimum of maximum point frequency over finite union-closed families with nonempty union. Assume $2/5<c<1/2$ and the [low-frequency trace estimate](../../../../tensor/amplification/descent/orders/traces.md). Take any sequence with maximum frequency tending to $c$ and any of the maximal-column partitions above. Let $J$ consist of blocks in $B$ met with probability strictly greater than $1/3$. Then
$$
 \liminf \frac{H(S_J\mid S_{J^c})}{\ln m}\ge \frac{161}{75}(1-2c).
$$
Indeed the joint entropy of the omitted low-frequency representatives in $B$ is $o(\ln m)$ by that estimate. Reveal these first after $G$ and use the chain rule. In particular even allowing arbitrarily many low-frequency columns does not remove the need for many distinct higher-frequency columns with few occupied completions. This corollary uses the additional estimate. Statements (1) and (2) are independent of it.

## 1. Distinguishing two occupied inputs

Use the [support-preserving compression](../eight-blocks.md#1-a-normal-form-preserving-the-support-counts). In each step, for a point of one block, add it to every row already meeting that block whose extended row is absent. The map is injective and preserves the set of occupied blocks of each row. It preserves closure. If neither input is promoted but their union could be promoted, an input meeting the block already has its extended partner. Uniting that partner with the other input rules out the promotion. If either input is promoted, the extended union is present after the step.

No $n_i$ increases. A change inside block $i$ leaves it fixed. For a change in another block, group the occupied exteriors for $i$ by their projection away from the changed bit. In a group with only the lower bit present, all rows in the group move together if the other block is met, since there is no upper partner. A group with only the upper bit stays fixed, and a group with both cannot grow.

Iterate to stability, which follows from the strict increase in total incidences at each effective step. Every occupied block can now be filled completely. In this compressed family the fraction $\tau_i$ of the occupied rows where block $i$ is *partial* (nonempty and not full) satisfies
$$
                \tau_i\ge 1-1/a_i,
$$
since there is one full row for each remaining occupied exterior.

Take independent uniform rows $X,Y$ of the compressed family. Form $Z$ by taking their union and filling **every block met by both**. Then $Z$ is still a member. A partial output witnesses that just one input met this block. The information in this observation is the extra term in the proof.

## 2. The gain at a block

Fix a block and condition on the earlier detailed blocks of each input. Suppress $i$. Let $u,v$ be the two conditional probabilities of occupancy and $r,s$ the respective conditional partial fractions given occupancy, using zero if undefined. Let $e$ be the mean entropy of the detailed block given its past, $b$ the mean binary entropy of occupancy given that same past, and $D$ the entropy of the output block given both pasts. Write $p_0=\mathbb E u>0$, $q=1-p_0$, $d=1-2p_0$. We will prove
$$
 D\ \ge\ (1+\tfrac{23}{50}d)e-\tfrac3{14}\lambda_i b . \tag{3}
$$

Let $h$ be binary entropy. Conditional on the two pasts, charge the first input's entropy multiplied by $1-v$ and the second's multiplied by $1-u$. The mean charge is $2qe$. For the binary occupancy part the output entropy less this charge is
$$
 h((1-u)(1-v))-(1-v)h(u)-(1-u)h(v)=-uvR(x,y),
$$
where $x=(1-u)/u$, $y=(1-v)/v$, $f(t)=t\ln t$ and
$$
 R(x,y)=f(1+x+y)-f(1+x)-f(1+y).
$$
When either occupancy probability is zero there is no difference and no extra term below.

For the contents given occupancy, first condition further on which inputs met the block. This recovers exactly the two charges for contents because a lone input is copied and a collision gives the full block. Removing that extra conditioning gains at least the information about *whether* there was a collision. Conditional on output occupancy, the chance of a lone input is $(x+y)/(1+x+y)$. Every partial value certifies that event. In the mutual information formula as an average of posterior divergences, each such value contributes the negative log of this chance. The unconditional probability of a partial output at these pasts is $uv(yr+xs)$. Thus the extra gain is at least
$$
 uv(yr+xs)\ln(1+1/(x+y))\ \ge\ uv\,\frac{yr+xs}{x+y+1/2},
$$
with zero used at $x+y=0$. The last bound follows by integrating $1/t$ over a unit interval.

Tilt the distribution of the first past by $u/p_0$ and of the second by $v/p_0$. From now on expectations marked by a star are for these independent tilted pasts. Write
$$
 M=\mathbb E_* x\le q/p_0=1+d/p_0,\qquad
 \mathbb E_* r=\tau_i,\qquad C=11/6,\qquad W=\mathbb E_*\frac{x}{x+C}.
$$
The inequality in the first expression allows pasts with $u=0$. Put $g(x)=f(1+x)-f(x)$, with $f(0)=0$. Then $b=p_0\mathbb E_* g(x)$. We have proved
$$
 D\ge2qe+p_0^2\left(2\mathbb E_*\frac{x s}{x+y+1/2}
                 -\mathbb E_* R(x,y)\right). \tag{4}
$$

## 3. Averaging the gain and the loss

Write $A=139/100$ and $B_0=11/100$. Section 4 proves
$$
 \begin{aligned}
 (x+C)R(x,x)&\le Ax^2+B_0x,\\
 \tfrac72\,\frac{x}{x+C}&\le g(x),\\
 \left(A+\frac{2}{x+C}\right)\frac{x}{x+C}&\le\tfrac{27}{50}g(x).
 \end{aligned} \tag{5}
$$

The kernel $R$ is positive semidefinite. Indeed, integrating the mixed derivative $1/(1+x+y)$ gives
$$
 R(x,y)=\int_0^\infty e^{-t}(1-e^{-xt})(1-e^{-yt})\,\frac{dt}{t^2}.
$$
Apply Cauchy–Schwarz first to this integral and then to the expectation, using (5),
$$
 \mathbb E_* R(x,y)\le(\mathbb E_*\sqrt{R(x,x)})^2
 \le W(A M+B_0)\le W(3/2+A d/p_0). \tag{6}
$$
Dropping the gain in (4) already gives
$$
 D\ge 2qe-\tfrac3{14}b-\tfrac{27}{50}d b,
$$
since $p_0W\le2b/7$, $p_0\le1/2$ and $A p_0 W\le27b/50$.

For a second estimate, fix $x$ in the positive term of (4). Weight the other past by $s$ and use Jensen with $\mathbb E_* ys\le M$. Writing $\tau=\tau_i$ gives
$$
 2\mathbb E_*\left[\frac{x s}{x+y+1/2}\mid x\right]
 \ge \frac{2x\tau^2}{\tau(x+1/2)+M}.
$$
Use zero at a zero denominator. The quadratic over a linear function is convex in $(\tau,M)$ by Cauchy–Schwarz. Its tangent at $(3/4,1)$ has value $3x/(2(x+C))$ there. Its derivatives in $\tau,M$ are respectively
$$
 \left(2+\frac{8}{3(x+C)}\right)\frac{x}{x+C},
 \qquad -\frac{2}{x+C}\frac{x}{x+C}.
$$
The first coefficient in parentheses is at most $38/11$. Substituting the tangent and (6) in (4) cancels the term $3W/2$. By the last two bounds in (5),
$$
 \begin{aligned}
 D&\ge2qe-\tfrac{27}{50}d b-\tfrac{38}{11}p_0^2 W(3/4-\tau)_+\\
  &\ge2qe-\tfrac{27}{50}d b-\tfrac{38}{77}b(1/a_i-1/4)_+.
 \end{aligned}
$$
Take the better estimate, using $b\le e$ and $d\ge0$, to get (3).

Finally the earlier output blocks are functions of the two pasts. Thus $\ln m\ge H(Z)\ge\sum_i D_i$. The detailed entropies sum to $\ln m$, and each $b_i$ is at most the entropy of the occupancy bit conditioned only on earlier occupancies. The latter law survived compression unchanged. Summing (3) proves (2), since $(23/50)/(3/14)=161/75$.

## 4. Scalar details and verification

Let $J(x)=Ax^2+B_0x-(x+C)R(x,x)$. Its third derivative is
$$
 J'''(x)=\frac{2(5/2+4x/3-2x^2)}{(1+x)^2(1+2x)^2}.
$$
So $J''$ first increases and then decreases. It starts negative, is positive at $3/5$, and has positive limit $2A-4\ln2$. Hence $J'$ first decreases and then increases. It starts positive, lies between $-0.003$ and zero at $3/5$, and is positive at $7/10$. The only possible interior minimum lies between those two points. There $J$ is at least $J(3/5)-0.0003>0$ by convexity on the interval. Together with $J(0)=0$ this proves the first comparison.

For the other two use
$$
 g(x)=\ln(1+x)+x\ln(1+1/x)
 \ge 2\sum_{j=1,3}\frac{(x/(x+2))^j+x/(2x+1)^j}{j}.
$$
This is the two-term lower bound from the odd series for the logarithm, with continuity at zero. Substitute the right side, multiply by the required powers of $x+C$ and by $(x+2)^3(2x+1)^3$. The two polynomials have degree at most nine. On each consecutive interval with endpoints $0,1,2,3,5,8$ use $x=(l+rt)/(1+t)$ and multiply by $(1+t)^9$. On the final interval use $x=8+t$. All power coefficients are nonnegative. The [checker](check.py) obtains them by exact interpolation at integers 0 through 9 and verifies the signs. It also encloses the logarithms above by summing the odd series through degree 29 and bounding the remaining terms by a geometric series.

Run `python3 -IB check.py | diff -u checked.txt -` here. The additional exhaustive check of compression and the chosen union outputs on up to four points is a finite cross-check. The entropy argument and the passage to arbitrary families are written mathematics.
