# Keeping decision weights in the boundary estimate

29 December 2026 · [Notation and sign test](README.md#2-signs-and-simultaneous-changes) · [Obstruction](obstruction.md)

The earlier test can lose exponentially more than the available sign margin. We give a refinement that recovers a strict sign on **all coordinates together** on the same examples. For each column it suffices to keep one other decision on suitable faces. This is a result about the strength of a sufficient test. It gives no universal choice of faces for Frankl's conjecture.

## A local bound

Use fair coins and unnormalized sums. Fix a target $j\in S$ and partition the cube into faces, possibly differently for each target. In a face with varying directions $T\subseteq S$, choose any set $L$ of decision indices and put

$$
g(y)=2^{-|F(y)\cap L|},\qquad
d(y)=\#\{i\in T\cap y:y\setminus\{i\}\notin F_j\}.
$$

Use the coefficient

$$
q=\min_H\frac{\sum_{H\cap F_j}g(y)d(y)}
                      {\sum_{H\cap F_j}g(y)},
$$

over downsets of the face meeting $F_j$, or zero if none exist. The internal entry sum into $F_j$ is at least $q$ times the mass of $F_j$ on that face. Indeed $u/g$ is decreasing by the decoding lemma, including across the edge of the shadow. Its positive superlevel sets are downsets. Integrate the defining inequality over these levels to obtain the result, since each upper endpoint pays $u(y)d(y)$ when in $F_j$.

In (3) replace $c_jw_j$ by the larger of that payment and the sum of the face bounds for $j$. Edges between faces can be ignored since they have nonnegative payments. Keep the original surplus and the payments to columns outside $S$. This preserves the inequality. For fixed $g$ the local coefficient is optimal among bounds assuming only that $u/g$ is nonnegative and decreasing, by taking this quotient to be a minimizing downset indicator.

## When the event is a hit

Suppose $F_j$ on the face means hitting some nonempty $A\subseteq T$. Fix the other varying bits temporarily. For any downset let $I\subseteq A$ index the allowed singletons in this slice. The numerator is precisely the total weight of these singletons. The denominator is at most the total weight of all nonempty subsets of $I$. Thus the minimum over slices and nonempty $I$ of

$$
\frac{\sum_{i\in I}g(\{i\})}{\sum_{\varnothing\ne U\subseteq I}g(U)}
$$

is valid, with fixed bits understood. When $g$ depends only on $A$, equality is attained by allowing exactly the subsets of a minimizing $I$ on $A$.

For $|A|=b\ge3$ suppose one distinguished point has singleton weight one and all other nonempty words have weight $1/2$. The coefficient is $(b+1)/2^b$. Indeed with the point included and $m$ others the ratio is $(m+2)/2^{m+1}$, decreasing in $m$. Without it the ratio is $m/(2^m-1)$ for $1\le m\le b-1$, also decreasing and still larger at $m=b-1$. With constant weights the coefficient is simply $b/(2^b-1)$.

## Application with arbitrary additions inside single blocks

Start from all unions of $k\ge2$ disjoint blocks of size $b\ge3$ in the dual. In each block $A$ add $m_A$ distinct nonempty proper subsets, requiring intersection closure together with the empty and full block. Write $M=\sum_A m_A$. Let $a_j$ count added sets containing $j$. The refined right side for $S=[bk]$ is strictly negative if for every block $A$ and $j\in A$,

$$
M-2a_j>b(m_A+1)+(k-1)(b+1)/2^b. \tag{4}
$$

In particular the singleton additions in the obstruction satisfy (4) for $b=3,k=16$ ($46>19.5$), and for each fixed $b$ and sufficiently large $k$.

**Proof.** For target $j\in A$ fix every bit outside $A$. On words hitting two or more blocks the decoder agrees with the unperturbed product. As in the obstruction proof, every failed witness query contains a point of the tested block and a point of a different block, so no new row can witness it. On words missing $A$ no decision in $A$ is free.

Consider a face with an outside hit. For the first point $r$ of $A$, the event $F_r$ means hitting the other $b-1$ points. On this event the weight is constant on the face, so the constant-weight hit bound with $L=\varnothing$ is exact. For any other target in $A$, the event means hitting $A$. Choose $L=\{r\}$. The resulting $g$ has exactly the distinguished singleton weights above and $u/g$ is constant on the event. Hence the bound is again exact.

On the face with no outside hit discard all internal payments. Every nonempty word there closes to the full block or an added row inside it, so the discarded payment is at most $b(m_A+1)$ by the class identity. An outside edge can enter $F_j$ only on the first outside hit with $A$ already hit. Its upper weight factors. Summing over nonempty words in $A$ contributes one, and the singleton weights on each outside block sum to $(b+1)/2^b$. This bounds the remaining loss by the second term on the right of (4).

For full shadow and unit weights the refined upper bound equals the sum of the actual signs plus the lost entry payments, by equality in (2). Each sign is $2a_j-M$, since the original block unions balance exactly. This proves the claim.

The signs in this application are easy to compute directly. Their purpose is to measure the error of the refined inequality. The open step is to control the sum of local bounds and surplus on families without a prescribed block structure.

## Reproduction

Run `python3 -IBS weighted.py`. The [integer check](weighted.py) constructs the rows and queries directly. It checks the two internal payment identities summed over outside-hit faces and both error estimates for all 2,025 pairs of allowed additions on two interleaved triples. For four interleaved triples with only the first singleton added in each, the upper bound using just these face payments is $-112640/4096$ even though (4) is inconclusive. The program evaluates this bound via the sign-plus-loss identity. The proof above covers general sizes.
