# A simultaneous bound from recursive point deletion

Research draft for independent review · 12 December 2026

Let $\mathcal F$ be a union-closed family of distinct finite sets on fifteen points, with full union, such that every point occurs in strictly fewer than half the members. Write $m=|\mathcal F|$. The empty member may be adjoined first. This preserves all positive rank counts and strict failure. The upper bounds for $m$ then apply to the original family too.

**Proposed size-independent bounds.** Each line uses one integer certificate for the entire range of possible family sizes. Repeated columns are allowed. No earlier computed lower bound on family size, fourteen-point theorem or assumption about a minimal counterexample is needed here.

| Smallest nonempty size at least | Statistic | Upper bound |
|---:|---|---:|
| 3 | All members | 1,826 |
| 4 | Four-element members | 70 |
| 5 | Five-element members | 123 |
| 5 | All members | 811 |

A singleton forces a frequent point by adjoining it to rows missing it. For a pair, adjoining it injects the rows missing both points into the rows containing both, contradicting strict deficiency. Thus the first line always applies. These upper bounds leave the existence question open.

**Structural result.** Under the additional assumptions in Sections 4 and 5, only three column orders survive at minimum five. The last step counts unions of blocks, with a required minimum of 193 against a maximum capacity of 191.

## 1. One random descent

Start at the top $K=[15]$. While $K$ is nonempty, choose $y$ uniformly in $K$, independently of past choices given $K$. Replace $K$ by
$$
 J=\bigcup\{A\in\mathcal F:A\subseteq K,\ y\notin A\}.
$$
The new set belongs to the family, since we included the empty set. Every member in $K$ that avoids $y$ lies in $J$. A single deletion may therefore remove several points without losing any of those members.

Record the sizes visited so far as a strictly decreasing sequence $p=(15,\ldots,k)$. With minimum nonempty size at least $s$ there are $2^{15-s}$ possible positive histories, including the start. These are indices in one system. We do not pick a history for the counterexample or solve a separate problem for each history.

For a history $p$ let $M_p(a,b,h)$ be the expectation of the following quantity, taken as zero unless the descent visits $p$. Count ordered pairs of members inside the current $K$ with sizes $a,b$ and intersection size $h$, and divide by
$$
 \binom ka\binom ah\binom{k-a}{b-h}.
$$
Equivalently, uniformly relabel the $k$ points and test membership of two specified sets. All entries are in $[0,1]$ and are **unnormalized** over the history event. Thus $M_p(0,0,0)$ is the probability of visiting $p$. Both the empty set and $K$ are always present on this event. At the root write $P=M_{(15)}$.

## 2. Linking parents and children

For $t=a+b-h\le k-1$, write $pj$ for the history obtained by appending $j$. Then
$$
 \binom{k-1}t M_p(a,b,h)
 =\sum_{0\le j<k,\ j\ge t}\binom jt M_{pj}(a,b,h). \tag{1}
$$
Ignore forbidden positive sizes below $s$. A fixed pair survives with probability $(k-t)/k$ because precisely the points of its union can destroy it. The surviving ordered pairs are exactly those inside $J$. The number of arrangements on a fixed $t$-point union is common to both sides and cancels. At $t=0$ this simply distributes probability, including the possible empty child.

When $j=k-1$, the deleted ground $K\setminus\{y\}$ itself is present. Two further identifications follow.
$$
 M_{pj}(0,i,0)=M_p(i,j,i),\qquad
 M_{pj}(a,b,h)=M_p(a,b,h)\quad(a+b-h=j). \tag{2}
$$
The first counts an $i$-set inside a uniformly chosen present $(k-1)$-set, weighting by the probability that this last set is present. The second uses the fact that a present pair spanning the deleted ground forces its union to be present. The code identifies these entries directly, using symmetry, the diagonal and the known top and bottom indicators first. The empty child requires only its probability. Keys with tag 200 encode a history and pair type. The root uses the empty tuple for the constant, one rank for a single membership and a triple for a pair.

## 3. Linear tests on each restriction

All the restrictions used here are union-closed and inherit the same forbidden configurations, since their sets are original members. No local restriction is assumed to be a strict counterexample. **The frequency inequalities are applied only to the global profile.**

Use the local Frankl-completeness bounds in [Pulaj, Corollaries 11–12](https://arxiv.org/pdf/1903.02317) and [Pulaj and Wood, introductory summary and Theorems 2.2–2.5](https://arxiv.org/pdf/2301.01331). Write $c(i,r)$ for an upper bound on the number of $i$-members inside any $r$-set. Start at one for $i=r$. For triples use $\lfloor r/2\rfloor$ for $r\ge4$. For four-sets use $4,6,9,11$ on five through eight points. Use 13 five-sets on seven points and 25 six-sets on eight. Else use $\lfloor r c(i,r-1)/(r-i)\rfloor$ from summing over one-point deletions. These are mathematical inputs to the calculation.

For an $r$-set $B$ and $i<r$, writing $x_A$ for membership, use
$$
 \sum_{C\subset B,\ |C|=i} x_C\le
 c(i,r-1)+\big(c(i,r)-c(i,r-1)\big)x_B . \tag{3}
$$
If $B$ is absent the union of all the contained members is proper, so they all miss a common point. Multiply (3) by $x_A$ or $1-x_A$ before averaging. For $|A\cap B|=h$ the number of terms with $|C\cap A|=t$ is $\binom ht\binom{r-h}{i-t}$. For nonroot histories use these tests with $|A|<k$ and $r\le k$. The code also uses $x_Ax_B\le x_A$, $x_A+x_B-1\le x_Ax_B$, and $x_Ax_B\le x_Ax_{A\cup B}$.

For the global profile, the inequalities $2\deg(p)+1\le m$ and $1\le m\le2^{15}$ may likewise be multiplied by a membership indicator or its complement. Inside an $a$-set $A$ conditioned present, fix a disjoint exterior and count the traces of partners by size $g_i$. Each occupied trace family contains its full trace by union with $A$. Applying the immediate-subset bound gives $(a-i)g_i\le i g_{i+1}+\binom a{i+1}g_a$. The analogous inequality applies above a fixed present member, on the complementary ground. Finally $(m-1)(m-2^{15})\le0$ uses the sum of ordered pair counts for $m^2$.

## 4. Comparable columns at minimum five

The fifth objective (`coat`) is the number of 14-sets. Its upper bound is 13 with no additional inputs. If a point's complement is absent, the union of all members avoiding that point misses at least one further point. Thus there are at least two distinct points each dominating some other column, with equality of columns possible here.

The sixth objective (`stable`) is the same count under the following additional hypotheses. Write $m=2D+1$, take all columns distinct and assume stability under the column compression of the [repository rank argument, pages 2–3](https://github.com/long-mathematics/frankl-union-closed-sets/blob/e2edf2816f95c0631be49eb523259bddd05e4a79/entropy/finite/rank-entropy/rank.tex). Assume at least five edges in every direction. The cited directional argument supplies this last hypothesis using the [fourteen-point theorem](https://github.com/long-mathematics/frankl-union-closed-sets/tree/e2edf2816f95c0631be49eb523259bddd05e4a79/entropy/finite/fourteen). To reach this setting one can include the empty member, remove a minimal nonempty member if the resulting size is even, and compress until stable. These steps preserve strict failure and the minimum nonempty size restriction. Loss or identification of columns would contradict the fourteen-point theorem.

Call $i$ a center if some column $z$ is properly below it, meaning that every row containing $z$ contains $i$. Stability allows adding $z$ to any row containing $i$. If $z$ had two strict superiors, the ability to add $z$ would imply their columns were equal. Thus each center can be matched to a distinct leaf and no center is a leaf. A center is exactly a point with absent complement. Write $x_i$ for the indicator that the complement is present, $c=15-\sum_i x_i$ for the number of centers, and $\delta_i=D-\deg(i)$.

For a center $i$ and its matched leaf $z$, every upper endpoint of an edge in direction $i$ contains $i$ and lacks $z$, since the lower endpoint lacks $i$. Consequently $\delta_z\ge\delta_i+5$. Summing over the matching, with nonnegative deficits at all other points, gives
$$
 \sum_i (1-2x_i)\,2\delta_i+10c\le 0. \tag{4}
$$
This is the second row of `order_rows`, divided by 15. Expand $2\delta_i$ as twice the number of rows missing $i$ minus $m+1$. The product with $x_i$ only requires the root pair entries.

The remaining rows use $0\le c\le7$, also multiplied by each membership indicator and its complement. If $A$ is a member of size $a$, then every center missing from $A$ has its matched leaf missing too. Hence at most $\lfloor(15-a)/2\rfloor$ points outside $A$ are centers. This accounts for the last inequality for each $a$.

The certificate gives at most **11** members of size fourteen, hence **at least four disjoint comparable pairs**. This restriction on the normalized family does not assert the same order before compression. Neither calculation uses a previous lower bound on $m$.

## 5. At most five leaves

The seventh calculation (`small`) uses the same normalized hypotheses as (4) and $341\le m\le811$. Its lower endpoint uses the earlier [marked-output correction and minimum-five proof](../../finite179/notes/MARKED-OUTPUTS.md) and its dependencies. The upper endpoint follows above. The code uses the membership-gated size inequalities and $(m-341)(m-811)\le0$ in place of the original size bounds. No split within this interval is needed.

Write $N$ for the number of members of sizes five through seven and $\Delta=\sum_i\delta_i$. The objective is
$$
 2(\Delta-N)=15(m-1)-2\sum_{A\in\mathcal F}|A|-2N.
$$
Its certificate gives an upper bound strictly below $-373$, so $N-\Delta\ge187$.

Suppose there are at least six leaves. Choose six of them, covering at least four centers, which is possible by the previous section. Group each chosen leaf with its center, leaving every other point in a singleton block. A row failing to be a union of blocks contains some chosen center without a matched leaf. For each chosen leaf $z$ with center $i$, the number of rows separating them is exactly $\deg(i)-\deg(z)=\delta_z-\delta_i\le\delta_z$. The number of rows failing the block condition is therefore at most $\Delta$, even when one center is used several times.

At least six of these failures occur **outside** sizes five through seven. Indeed the complement of each chosen leaf is present, because that leaf is not a center. These six distinct 14-sets separate their corresponding pairs. Consequently at least $N-(\Delta-6)\ge193$ members of sizes five through seven are unions of blocks.

For block sizes $b_i$ including singletons, the capacity is the sum of coefficients of degrees five through seven in $\prod_i(1+x^{b_i})$. The four partitions of six selected leaves over at least four centers give the following exhaustive list.

| Nonsingleton block sizes | Capacity |
|---|---:|
| 2, 2, 2, 2, 2, 2 | 191 |
| 3, 2, 2, 2, 2 | 185 |
| 4, 2, 2, 2 | 173 |
| 3, 3, 2, 2 | 180 |

Every capacity falls short of 193. Thus there are **four or five leaves**. Up to relabeling the only possible lists of positive leaf counts per center are **(1,1,1,1), (1,1,1,1,1), (2,1,1,1)**. This is a reduction to three column orders, each still representing many possible families. It gives no bound of three on the number of searches that might be needed to exclude them.

## 6. Positive squares and exact verification

Use the same [rank kernels](https://github.com/long-mathematics/frankl-union-closed-sets/tree/e2edf2816f95c0631be49eb523259bddd05e4a79/entropy/finite/rank-entropy) separately for every positive history. For any rank weights $d_a$ and $\ell$ disjoint ordered pairs of distinct points $(p_i,q_i)$ on a $k$-point ground, square
$$
 \sum_A d_{|A|}x_A\prod_{i=1}^\ell
 (\mathbf1_{p_i\in A}-\mathbf1_{q_i\in A}).
$$
Sum over such lists and divide by $2^\ell$. The coefficient per ordered pair of sets with intersection $h$ and union size $t$ is
$$
 \sum_{i=0}^\ell(-1)^i\binom\ell i
 (h)_{\ell-i}(k-t)_{\ell-i}(a-h)_i(b-h)_i ,
$$
where the parentheses denote falling factorials. Each coordinate pair uses either the intersection and common exterior, or the two differences with negative sign. Multiply by the ordered pair multiplicity and average on the indicated event. This proves positivity for each profile. At each $k$ the code uses ranks $0$ and $s$ through $k-1$ subject to $\min(a,k-a)\ge\ell$. Even a single admissible rank contributes a valid square test.

The objective $T$ is the total count, the indicated rank count or the signed combination in Section 5. Start at $-L^2T$, add nonnegative integer multiples of the nonpositive linear rows and subtract the integer squares in the certificate. The result is at most $-L^2T$. Since all nonconstant variables are in $[0,1]$, its constant plus all negative nonconstant coefficients is a lower bound. Negate and divide by $L^2$ to bound $T$ above, rounding down. The replay uses no entropy estimates, optimizer, numerical tolerances or fitted quantities. MOSEK supplied trial multipliers. The final checks are integer arithmetic.

## 7. Replay and independent checks

Six objectives use $1\le m\le32768$. The seventh uses $341\le m\le811$. Each uses the whole indicated interval without size splits. See `replay.txt` for counts of distinct linear rows, square blocks and the exact upper bounds before rounding. The optimization for each objective uses one system over the full range. These are the seven retained certificates. Exploratory runs testing different inequalities were also made.

From the extracted archive run with Python 3.10 or newer and the standard library.

~~~sh
sha256sum -c SHA256SUMS
python3 -IB check.py
python3 -IB audit.py
~~~

The auxiliary test constructs three explicit union-closed families by generating their unions. It computes the largest member of every host by union, propagates exact probabilities over the actual sets reached by deletion, and counts ordered pairs directly. It tests the shared entries and all local linear constraints on those examples. The example families have frequent points, so the test omits the global strict frequency requirement. This exercise checks the implementation on examples. The universal claim relies on the mathematical argument and certificate verification.

This AI-assisted research draft requires independent review of the combinatorial reductions, their translation into constraints and the cited inputs. It rules out large families. The seven certificates do not settle the conjecture on fifteen points.
