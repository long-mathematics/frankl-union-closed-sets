# A strict decrease of maximum frequency and the exact half case

The [23 December paper](../../../research/equality/) gives a finite sampling proof and explains the link to Bouchard’s question.

[Amplification](../) · [A common weighting for row laws](weights/) · [Balanced separators](weights/separators.md) · [Exact sizes for regular families](sizes.md) · [Arithmetic checks](check.py) · [Output](checked.txt) · [Research log](../../../research/ongoing.md)

**Research draft for independent review, 13 December 2026.** Families here are finite union-closed families of distinct finite sets with nonempty union. Frequencies count rows uniformly. Write $b(F)$ for the maximum frequency and $c=\inf_F b(F)$. We use natural logarithms.

* **Descent.** If even one used point has frequency strictly below half, there is a larger family of strictly smaller maximum frequency. In particular, **if $c<1/2$ then no finite family attains $c$**. Section 2 gives a quantitative decrease. Section 3 strengthens it using several trace coordinates.
* **Equality.** Frankl's conjecture is equivalent to Poonen's strict version for separating families. It is also equivalent to the assertion just for separating families in which **every** point occurs exactly half the time, that all such families are power sets.
* **Exact frequencies.** For every rational $r$ with $c<r<1$, [the construction for prescribed sizes](sizes.md) gives a separating regular family at exactly $r$ for every sufficiently large row count $N$ with $rN$ integral. This uses [Peng, Theorem 1.2](https://hexagonmath.org/pdf/2612.00255v1#page=2) to start from a regular family below $r$.

A separating family has different incidence columns at different points of its union. Regular means all these columns have the same number of ones. For Poonen's statement see [Bruhn and Schaudt, Conjecture 14](https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.081/Henning/UCSurvey.pdf#page=14). [Carvalho and Machiavelo, Theorem 5.3](https://www.cmup.pt/sites/default/files/2024-09/2408.11213v1.pdf#page=21), relate Poonen's version to classification at maximum frequency exactly half. Our assertion 3 in §4 imposes equality at every point.

None of these conclusions determines whether $c=1/2$. The one-point decrease can tend to zero as the size grows, and the constructions can increase size very rapidly.

## 1. Turning a gap for independent draws into a finite family

For nonempty union-closed families on one finite ground use $A\vee B=\{a\cup b:a\in A,\ b\in B\}$. Let $A_1,A_2,\ldots$ be independent draws from one finite distribution on such families. The empty-only family $E=\{\varnothing\}$ is allowed. Put
$$
 L=\mathbb E\ln |A_1|,\qquad
 L_s=\mathbb E\ln |A_1\vee\cdots\vee A_s|,\qquad
 \bar p_i=\mathbb E p_i(A_1).
$$
Means refer to drawing the family first, then using a uniform row of that family.

**Lemma.** Suppose $D>0$ and $L_s\le L-D$ for every $s\ge2$. Then for any $0\le\delta<D/(L+D)$ there are arbitrarily large finite union-closed families, on disjoint copies of the given ground, whose frequencies at all copies of each point $i$ are arbitrarily close to $(1-\delta)\bar p_i$, simultaneously. In particular
$$
                    c\le \frac{L}{L+D}\max_i\bar p_i .               \tag{1}
$$

**Proof.** Replace each draw independently by $E$ with probability $\delta$. The new one-draw mean log size is $L'=(1-\delta)L>0$. Let $K$ count the surviving draws among $s$. The union product gives $E$ when $K=0$, with conditional mean log size $L$ for $K=1$ and at most $L-D$ for $K\ge2$. In particular
$$
\begin{aligned}
 L'-L_s'&\ge D\Pr(K\ge2)-(\delta-\delta^s)L\\
         &\ge (1-\delta^{s-1})[(1-\delta)D-\delta L]>0 .
\end{aligned}
$$
For the second line require that the first draw survives and so does at least one of the remaining draws. The gap is uniform in $s\ge2$.

We spell out the passage to finite products because arbitrarily many different draws can contribute to one union. Take a list of length $t$ with proportions tending to the new probabilities, using only positive-probability families. Write $b_s$ for the mean log size of the union product at $s$ positions sampled **without** replacement. For each fixed $s$, $b_s\to L'_s$ by comparison with sampling with replacement, since the probability of a repeated position is at most $\binom{s}{2}/t$. For large $s\le t$, both forms of sampling contain every positive-probability family with probability tending uniformly to one. Indeed each has proportion at least some $\eta>0$ for all large $t$, and the chance of missing one specified family is at most $(1-\eta)^s$. When all occur the product is fixed because $A\vee A=A$. All log sizes are bounded by the ground size times $\ln 2$. These facts give $b_1> b_s$ simultaneously for $2\le s\le t$ for all sufficiently large $t$.

Use the [permutation construction](../../../research/full-conjecture/union-products/equivalence.md#3-from-the-list-to-one-union-closed-family). For each permutation of the list positions take a disjoint copy of the ground. Form $P_j$ as the Cartesian product, over all permutations, of the family appearing at position $j$. For any $s$ different positions, the log size of the union product of their $P_j$ is $t!\,b_s$ by symmetry and independence of the choices in different blocks.

Now take $a$ disjoint copies of this construction. For each nonempty $I\subseteq[t]$ form
$$
                          Q_I=\bigvee_{j\in I}P_j^{\times a}.
$$
Their ordinary union is union-closed since $Q_I\vee Q_J=Q_{I\cup J}$. For $I$ a singleton these families have common size $M=\exp(a\,t!\,b_1)$. Every other one has size at most $M\exp(-a\,t!\,g)$, where $g=b_1-\max_{2\le s\le t} b_s>0$. An intersection of two distinct singleton-indexed families lies in their union product, so the same small bound applies. Thus at fixed $t$ as $a\to\infty$ the total size is $(t+o(1))M$, and the frequency at any copy of any point differs by $o(1)$ from its mean over the list. Taking $t$ sufficiently large first gives the asserted approximation. Let $\delta$ approach the permitted endpoint to obtain (1). $\square$

## 2. One deficient point

Let $F$ have $m$ rows, including $\varnothing$, and let $x$ have frequency $0<p<1/2$. Put $q=1-p$, $a=mq$, $d=mp$. Use the two sections $F_0,F_1$ at $x$, retaining all coordinates, with probabilities $q,p$. We have
$$
                   F_0\vee F_1=F_1,\qquad F_j\vee F_j=F_j .
$$
The cross identity uses $\varnothing\in F_0$. Thus
$$
 \bar p_i=p_i(F),\quad L=q\ln a+p\ln d,\quad
 L_s=q^s\ln a+(1-q^s)\ln d,\quad
 D=L-L_2=pq\ln(q/p)>0 .
$$
These sections satisfy the hypothesis for **all** $s\ge2$. The lemma gives
$$
 \boxed{\quad c\le (1-\delta_*)\,b(F),\qquad
       \delta_*=\frac{pq\ln(q/p)}{\ln(mq)-p^2\ln(q/p)}>0 .\quad}      \tag{2}
$$
Since $a>d\ge1$, $L>0$. Any strictly smaller positive dilution is attainable to arbitrary accuracy. In particular we can make each copy of each used point strictly less frequent than the original point. If $F$ omits the empty set, first adjoin it, decreasing all positive frequencies. This proves strict descent whenever any point is deficient.

The argument works also after erasing $x$ in the two sections. Each product has a fixed bit at $x$ before erasure so its cardinality is unchanged. Thus one can use the largest frequency among the remaining points in place of $b(F)$ in (2). These points have nonempty union since $a>1$.

**Consequences.** If the infimum is attained it is half, as a two-row cube realizes half and (2) precludes any smaller minimum. Conversely Frankl would imply attainment. This resolves the attainment question left in the [gluing criterion](../../../sparse/notes/glue.md) and the [earlier amplification note](../).

For a finite-size bound, put $b=b(F)<1/2$ and take $p=b$. For any certified universal lower bound $c_0\le c$, (2) gives
$$
        (b-c_0)\,[\ln(m(1-b))-b^2\ln((1-b)/b)]
               \ \ge\ b^2(1-b)\ln((1-b)/b).                        \tag{3}
$$
One may use the [ordered entropy bound](../../../research/frequency/resampling/mixture/ordered/). The one-bit improvement is of order $1/\ln m$ at a fixed sub-half frequency. For any $\beta<1/2$ with $c<\beta$, a sequence approaching $c$ with $b\le\beta$ must have $\ln m=\Omega_\beta(1/(b-c))$, by (3) with $c_0=c>0$ and the upper bound $\ln m$ on the bracket. Here and in (3) sizes and frequencies refer to families containing the empty row.

## 3. Several trace coordinates

Let $X$ be uniform on $F$ and $S$ a set of points. Write $Y=X\cap S$ and $\pi_y=\Pr(Y=y)$. Use as random family the fibre of a sampled trace, with the trace coordinates kept or erased. Its mean log size is
$$
                       L=\sum_y \pi_y\ln(m\pi_y).
$$
A union of fibres lies in the fibre of the union of the traces. Thus for independent copies $Y_1,\ldots,Y_s$ any uniform lower bound
$$
           \mathbb E[\ln\pi_{Y_1}-\ln\pi_{Y_1\cup\cdots\cup Y_s}]
                            \ \ge\ D>0\qquad(s\ge2)                  \tag{4}
$$
suffices for the lemma, even when the trace law has zeros. All the unions have positive probability by closure. The left side of (4) can also use the actual union-product sizes as in §1 if they are known. Here $L>0$ is automatic under (4), since the largest possible drop cannot exceed the mean log size of a fibre. This strengthens the [two-draw trace comparison](../../../research/full-conjecture/union-products/traces.md) when the drop persists for all numbers of draws.

**A sufficient test.** Suppose all traces have positive probability and $\ln\pi$ is submodular on $2^S$. If each $p_i=\Pr(i\in Y)$ on $S$ is at most half, put $q_i=1-p_i$ and
$$
 R_i=\mathbb E\left[\left.\ln\frac{\pi_Y}{\pi_{Y\cup\{i\}}}\ \right|\ i\notin Y\right],
 \qquad D=\sum_{i\in S}p_iq_iR_i .
$$
Writing the two conditional laws on the other bits as $P_0,P_1$ gives $R_i=\ln(q_i/p_i)+D_{\rm KL}(P_0\Vert P_1)\ge0$. In forming the union, insert the new points one by one. The contribution to the log drop for $i$ first inserted from draw $j\ge2$ is at least $\ln(\pi_{Y_1}/\pi_{Y_1\cup\{i\}})$, by submodularity at the larger base. The event has probability $q_i^{j-1}p_i$ and conditions $Y_1$ just on omitting $i$. Hence the drop is at least
$$
             \sum_{i\in S}(q_i-q_i^s)R_i\ \ge\ D.
$$
This proves (4) when $D>0$. In particular for independent coordinates of frequencies less than half the gains $p_iq_i\ln(q_i/p_i)$ add. No condition on the dependence outside $S$ is required.

**Example of the restriction.** Suppose the trace coordinates are independent with common frequency $b=17/40$, and all other frequencies are at most $b$. Write $z=H(Y)/\ln m$, $h$ for binary entropy in nats and $\gamma=b(1-b)\ln((1-b)/b)/h(b)$. Then (1) gives
$$
                z\le\frac{b-c}{b-c+c\gamma}.
$$
Using $c\ge0.40168055558$ gives $z<0.348905$ as checked below. In particular an independent part cannot account for most of the row entropy at the target frequency. The existence of a sufficiently large trace meeting these hypotheses is open.

## 4. What equality at half would mean

We show the equivalence of the following three assertions.

1. Frankl's conjecture holds.
2. Every separating family with maximum frequency at most half is the full power set of its union.
3. Every separating family with all frequencies equal to half is the full power set of its union.

**From 1 to 2.** Assume Frankl, so $c=1/2$. The descent in §2 rules out any used point below half in any family whose frequencies are all at most half. Thus all its frequencies are exactly half. Such a family must include the empty set, since otherwise adjoining it gives a strict counterexample.

We first rule out negative pair covariance. If two points have negative covariance their four trace probabilities, in the order $00,01,10,11$, are
$$
                     v,\ w,\ w,\ v,\qquad 0<v<1/4<w,\quad v+w=1/2 .
$$
The top row ensures $v>0$. In the union of $s$ independent traces the probability of unequal bits is $2(2^{-s}-v^s)$, at most $1/2$ for all $s\ge2$. In a single row it is $2w>1/2$. Thus the expected log drop in (4) is at least $(2w-1/2)\ln(w/v)>0$. By (1) this would give $c<1/2$.

Now take a separating family as in 2 and induct on the number of points. On one point the assertion follows from the frequencies. For any point $i$, every other point $j$ occurs among the rows omitting $i$, since their incidence columns are distinct and of the same size. In this zero section each such $j$ has conditional frequency at most half by nonnegative covariance. By the descent argument it is exactly half there. Applying this to every $i$ shows that all pairs are independent.

Each zero section is still separating. If two other points had identical columns there, independence between those two points would put all their disagreements, of total probability $1/2$, in the one section. They would disagree even on the top row, which is impossible. Therefore the zero section after erasing $i$ is a power set by induction. Since it accounts for half the rows, the whole family has $2^n$ members on $n$ points and is a power set.

**From 2 to 3** follows by restriction. Assertion 2 also directly implies Frankl by retaining one copy of each distinct incidence column.

**From 3 to 1.** If Frankl fails, $c<1/2$. By [Peng's regularization theorem](https://hexagonmath.org/pdf/2612.00255v1#page=2) there exists a separating regular family of common frequency $p<1/2$. We give a direct construction at half from this single family. Take a large Cartesian power on disjoint grounds, with $M$ rows, $n$ points and common degree $d=pM$. Replace the $n$ points by disjoint blocks of identical copies having total length
$$
                              N=M-2d+2 .
$$
Make each block have length at least two, possible since $N$ grows exponentially in the exponent and $n$ only linearly. Add the $N$ rows omitting exactly one of these new points from the top. Each is new since the original rows use whole blocks. A union with such a row is itself or the top, so closure persists. The new degree of every point is
$$
                         d+N-1=(M+N)/2 .
$$
The new rows separate the points. For large powers $2^N>M+N$, contradicting 3.

This last implication can also be read from the prescribed-size result by taking a large even row count that is not a power of two. Together the proofs give the following alternative for regular families of common frequency half.

* If Frankl holds, the possible sizes are exactly the powers of two greater than one. Repeated columns can be identified without changing the row count.
* If Frankl fails, every sufficiently large even size occurs, including in separating families with the empty member.

In particular, proving impossibility at half for **infinitely many even sizes** would suffice for the unrestricted conjecture.

## 5. Verification

Run the [integer and rational checks](check.py) with Python 3.10 or later in this directory.

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The [log](checked.txt) records finite tests of the dilution inequalities, an explicit example of the product construction, and the building blocks for the [prescribed-size theorem](sizes.md). For the three-row chain $\varnothing,\{a\},\{a,b\}$ the checker uses 105 blocks to lower both frequencies. It counts each distinct product only once and checks closure block by block. The large arithmetic tests start with a two-row cube and target common frequency $3/4$. They count sets and incidences without enumerating the resulting families. The general conclusions use the proofs. No strict counterexample is assumed in the checks.
