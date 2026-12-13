# A cube with an optional point

Research draft · 12 December 2026 · [Averaged equivalence](../equivalence.md) · [Integer checks](checked.txt)

Let $S$ be a set of free points, $z\notin S$ and $E\subseteq 2^S$ increasing. Consider the union-closed family
$$
 A(S,z,E)=2^S\ \cup\ \{X\cup\{z\}: X\in E\}.
$$
Thus the extra point can be chosen when an arbitrary increasing condition holds. Use any number of such blocks on disjoint sets $S\cup\{z\}$, taking their Cartesian product. Allow any other points to be fixed present or fixed absent. This includes the case of no blocks. For instance, one block can require at least two of a specified three points and another can require all the points in any one edge of a graph.

**Theorem 1.** Let $A,B$ be any two such families. The partitions, conditions and fixed points may be completely different. Use bits throughout, write $q_i$ for the uniform omission probability, and let $A\vee B$ count distinct unions. Give each free point weight one, each fixed point zero, and each optional point weight $b(f)=\log_2(1+f)$ where $f=|E|/2^{|S|}$. Then
$$
 \boxed{\quad\log_2|A\vee B|\ \ge\
       w(A)\cdot q(B)+w(B)\cdot q(A).\quad} \tag{1}
$$
The weights of each family sum to its log size and are chosen independently of its partner. Consequently the [inequality equivalent to Frankl](../equivalence.md) holds for **any distribution** of these products. Indeed for independent copies the right side averages to $2\mathbb E w(A)\cdot\mathbb E q(A)$, at least $2\min_i\mathbb E q_i(A)\,\mathbb E\log_2|A|$.

**Theorem 2.** For a single block with $E=\{S\}$, with no fixed present points, (1) holds against **every** nonempty union-closed $B$. Here $w(B)$ can come from any adaptive reading of the bits of a uniform row, assigning the expected conditional entropy to each queried point. If there are fixed present points in $A$, it suffices to query them first in $B$.

The two assertions use different hypotheses on the partner's weights. In particular a free point of weight one in Theorem 1 can have entropy strictly below one. The [one-exception theorem](../one-exception.md) concerns a different comparison with the entropy of a conditional union.

## 1. How the uniform row differs from a fair choice of the free bits

Put $a(f)=f/(1+f)$. The optional point is present with probability $a(f)$. For a fair subset of $S$, let $I_i(E)$ be the probability that flipping $i$ changes membership in $E$. Counting each base row with multiplicity $1+{\bf1}_E$ gives
$$
 q_i(A)=\tfrac12-\delta_i(E),\qquad
 \delta_i(E)=\frac{I_i(E)}{4(1+f)} \quad(i\in S).                   \tag{2}
$$
Indeed the difference between the two conditional probabilities of $E$ at bit $i$ is $I_i(E)$ by monotonicity. Also $b(f)\le 2a(f)$ since $(1+f)\ln(1+f)$ lies below the chord on $[0,1]$.

We need two facts about increasing events on independent fair bits. Increasing nonnegative functions have mean product at least the product of their means. For two functions condition on one bit, use induction, and observe that their two conditional means are ordered the same way. Iterate the result for any finite list.

For events $E,F$ depending respectively on sets $S,T$ of bits, put $c=\Pr(E\cap F)-\Pr(E)\Pr(F)$. We have
$$
 0\le c\le\tfrac14\sum_{i\in S\cap T} I_i(E),
 \qquad c\le\tfrac14\sum_{i\in S\cap T} I_i(F).                  \tag{3}
$$
Reveal just the shared bits in order, taking conditional expectations of both indicators. At the end the events are conditionally independent. The covariance is the sum of the expected products of corresponding martingale differences, since cross terms at different times vanish by conditioning. At bit $i$ the conditional product has mean $uv/4$, where $u,v\in[0,1]$ are the differences of the conditional means on giving answers one and zero. The unconditional mean of $u$ is $I_i(E)$, and likewise for $v$. This proves both bounds.

## 2. Counting outputs

Suppress the points forced present by either family. Their terms in (1) vanish. All remaining points free on either side form a set $R$. For **each** fair choice $X\subseteq R$, use this pattern on both sides wherever free, setting any suppressed free points to one. Leave optional points that are free on the other side unselected.

For an unsuppressed point $z\notin R$ optional on at least one side, let $G_z$ be the event that at least one of its conditions holds. We can independently select any subset of the available points. Each event is increasing in $X$. This gives
$$
 |A\vee B|\ge 2^{|R|}\mathbb E\prod_z(1+{\bf1}_{G_z})
             \ge 2^{|R|}\prod_z(1+\Pr(G_z)).                      \tag{4}
$$
For a lower bound on any one probability we may restore independent fair bits in place of the suppressed ones, using the same value on both sides. This can only reduce availability.

At each $i\in R$ the charge on the right of (1) is at most one. If it is free on just one side and absent on the other this is immediate. If the other side has an optional point there, the charge is $1-a(f)+b(f)/2\le1$. If it is free on both sides, the unused part of the unit is **exactly** the sum of the two quantities $\delta_i$ in (2).

A point outside $R$ optional on only one side and otherwise absent is paid for by its own factor in (4). It remains to treat points optional on both sides.

## 3. Two conditions at the same point

Let the two conditions at $z$ be $E,F$ of fair probabilities $f,g$, with $a=a(f),\,d=a(g)$. If the two events were independent, we would have
$$
 \log_2(1+f+g-fg)\ge (1-d)b(f)+(1-a)b(g).                        \tag{5}
$$
Indeed the left side is $b(f)+b(g)+\log_2(1-2ad)$. Expanding the negative logarithms in their convergent series, for each integer $k\ge1$ we have
$$
 (2ad)^k\le d a^k+a d^k
$$
since $2ad\le\min(a,d)$. This gives (5), including zero probabilities.

Write $u=f+g-fg-c=\Pr(E\cup F)$ with all bits fair. The loss in (5) is at most
$$
 \log_2\frac{1+u+c}{1+u}
 \le \frac{c}{(1+u)\ln2}
 \le \frac c{1+f}+\frac c{1+g}
 \le\sum_{i\in S\cap T}(\delta_i(E)+\delta_i(F)).
$$
We used $u\ge\max(f,g)$, $2\ln2>1$ and (3). The last sum is available at the shared free points of these two blocks. Such a point belongs to only one block on each side, so no part is used twice. This proves (1).

## 4. One extra top row against an arbitrary partner

Assume first that the whole ground is $S\cup\{z\}$. Set $s=|S|$, $D=2^s$, $\alpha=1/(D+1)$ and $b=\log_2(1+1/D)$. The weights of $A$ are one on $S$ and $b$ on $z$. Its omission probabilities are $(1-\alpha)/2$ on $S$ and $1-\alpha$ on $z$.

Write $B_0,B_1$ for the two sections of $B$ at $z$, erasing that bit. Let $t=\Pr_B(z=1)$, let $h$ be binary entropy in bits and put $H_*=(1-t)\log_2|B_0|+t\log_2|B_1|$, ignoring missing sections. We prove
$$
 \log_2|A\vee B|\ge
 \sum_{i\in S} q_i(B)+(1-t)b+(1-\alpha)h(t)+\tfrac{1-\alpha}{2} H_* . \tag{6}
$$
For each occupied section, [block rising with singleton blocks](../rising.md#1-a-block-rising-map) bounds the log size of its upward closure below by its mean number of omissions in $S$ plus half its log size. These upward closures occur in separate output sections.

If $t=0$, the extra top row adds one to the size of the upward closure, which has size at most $D$. The gain is at least $b$. For $t=1$ the section bound suffices immediately. Otherwise using the two sections with probabilities $1-t,t$ gives the lower bound $\sum_{i\in S}q_i(B)+h(t)+H_*/2$. To obtain (6) it suffices that
$$
 \frac{h(t)+H_*/2}{1-t}\ge b/\alpha .
$$
Write $a=|B_0|\ge1$. Since $|B_1|\ge1$, $t\ge1/(a+1)$. The function $h(t)/(1-t)$ is increasing, so the left side is at least
$$
 \log_2(1+1/a)+\frac{\log_2(a+1)}a+\tfrac12\log_2 a .
$$
For $D=1$ we have $a=1$ and both bounds are two. For $D\ge2$, $(D+1)\log_2(1+1/D)$ is decreasing, so $b/\alpha\le3\log_2(3/2)$. For $a\ge12$ the last term alone exceeds this. For $1\le a\le11$ the [integer comparisons](check.py) are $(a+1)^{2a+2}2^{6a}>a^a3^{6a}$.

On a larger ground first suppose all exterior points are absent in $A$. Condition on the exterior $V$ of a uniform row in $B$. The resulting sections are union-closed and the product retains $V$. Average (6) and add $H(V)$. This pays the charges of reading $V$, then $z$, then $S$ in $B$. That order maximizes the charge against $q(A)$ among entropy readings. Indeed the total charge on any subset is at most its entropy, since revealing one of its bits decreases the remaining entropy of the subset by the full charge and other queries cannot increase it in expectation. Apply this to the two prefixes $V$ and $(V,z)$ and use total entropy for the full ground.

If some points are fixed present in $A$, first condition on their pattern in $B$. Each resulting product with the forced points suppressed has size at most $|A\vee B|$. Average the section inequalities. The initial queries have coefficient zero and the omission probabilities on the other points average correctly. This proves Theorem 2.

## Verification and limits

Run `python3 -IB check.py | diff -u checked.txt -` here with Python 3.10 or later. The [checker](check.py) generates increasing events recursively by two nested sections and products by choosing a block containing the least remaining point. It checks (1) by integer powers on four points and both influence bounds by counts for pairs of events with up to four arguments per event and all overlap sizes, up to relabelling the arguments. It also checks the scalar inequalities and the exterior-first bound of Theorem 2 against each nonempty union-closed family on four points with each of four canonical block sizes. The entropy calculations use the integer powers of fibre sizes. [Output](checked.txt)

The proof of Theorem 1 uses the disjointness of the blocks **within each family** twice. It gives the simple uniform frequencies (2) and prevents charging a shared input twice. Arbitrary dependence between optional points remains outside this argument. The results and software were prepared with AI assistance for independent review.
