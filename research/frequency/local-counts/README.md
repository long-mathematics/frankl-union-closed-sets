# How many small members can low-frequency points support?

[Research log](../../ongoing.md) · [Finite checker](check.py) · [Results](checked.txt) · [Weighted block filling](../../full-conjecture/union-products/tilt.md) · [Linear Frankl-completeness](../../../generators/completeness/)

**Research draft, 12 December 2026.** Let $F$ be a nonempty finite union-closed family, and let $S$ consist of $n$ designated points. Frequencies refer to *all* members of $F$, with no restriction on the number or frequencies of points outside $S$. Write
$$
 N_k(F,S)=|\{A\in F:A\subseteq S,\ |A|=k\}|.
$$

**Theorem.** Fix $2/5<p<4/9$ and $k\ge4$. Over families in which every point in $S$ has frequency at most $p$,
$$
 \max N_k(F,S)=\Theta_{p,k}\big(n^{\lfloor k/4\rfloor}\big).
 \tag{1}
$$
For $1\le k\le3$ the count is zero. In particular (1) holds at **$p=0.425$**. Every such family also satisfies
$$
 N_k(F,S)=O_{p,k}\big((1+\log_2 |F|)^{\lfloor k/4\rfloor}\big).
$$
The construction attaining the order in (1) has $\log_2 |F|=\Theta_k(n)$ at $p=0.425$.

For instance, the counts are at most linear for $4\le k\le7$, quadratic for $8\le k\le11$, and cubic for $12\le k\le15$. The implied constants can be large. The finite inequality in §2 is more suitable for testing individual candidates.

The [two-row theorem](two-fours.md) gives the exact maximum $\lfloor n/4\rfloor$ for $k=4$ and $2/5<p\le63/143$. It also gives sharp local frequency bounds for all three possible sizes of a nonempty intersection.

The result concerns a local frequency threshold. Its lower examples have abundant points outside $S$. We obtain **no universal increase** in the [current frequency lower bound](../resampling/mixture/gram/). The question at exactly half is the classical [Frankl-completeness problem](https://arxiv.org/abs/2301.01331). Constants in our estimate need not stay bounded as a threshold approaches half.

## 1. The one-block parameter

For a positive integer $b$, put
$$
 a_b=\min_D \frac{\sum_{A\in D}|A|}{b|D|},
$$
where $D$ runs over union-closed families on $[b]$ containing $[b]$. The first four values are
$$
 a_1=a_2=1/2,\qquad a_3=4/9,\qquad a_4=2/5.
$$
These follow by the [finite enumeration](check.py). The last two are attained by adjoining the full set to a cube on one or two points, respectively. More generally, [Balla, Bollobás and Eccles, §6.1](https://www.igorballa.com/nov-30-UC.pdf) identify the minimum average size for a family containing a set of the given size, addressing a conjecture of Wójcik. Our proof only uses the defining finite minimum and the four small values.

The numbers $a_b$ are nonincreasing. Duplicate a least frequent point, always including its copy with it. They tend to zero, as seen by adjoining the full set to a cube on $\lfloor\log_2 b\rfloor$ points. If $F$ contains a $b$-set $P$, fix all points outside $P$. Every occupied fibre on $P$ is union-closed and contains $P$, by taking a union with it. Thus the mean of the frequencies on $P$ is at least $a_b$.

We prove the following generalization. Given $s\ge1$ with
$$
 a_{s+1}<p<a_s,
$$
replace $4$ in the exponent of (1) by $s+1$, with zero count for $1\le k\le s$. The upper bound only requires $p<a_s$, and the construction only requires $p>a_{s+1}$. We leave the boundary cases separate.

## 2. A finite inequality for disjoint sets after deleting a core

For $0<z\le1$ define
$$
 R_b(z)=\max_{D\ne\varnothing}
 \frac{\sum_{A\in D}z^{|A|}}{|D\cup\{[b]\}|},
$$
where now $D$ need only be union-closed on $[b]$. Take any core $T$ and members $A_j\in F$ such that the sets $P_j=A_j\setminus T$ are nonempty and pairwise disjoint. The parts $A_j\cap T$ can be different. Write $b_j=|P_j|$, and let $U$ be the family obtained from $F$ by allowing **any subset of the whole blocks** $P_j$ to be added to a member. Then for arbitrary $0<z_j\le1$,
$$
 \boxed{\quad
 \sum_{X\in F}\prod_j z_j^{|X\cap P_j|}
 \le |U|\prod_j R_{b_j}(z_j).
 \quad} \tag{2}
$$
The count $|U|$ is at most
$$
 |\{B\setminus D:B\in F,\ D\subseteq T\}|
 \le \sum_{B\in F}2^{|B\cap T|}\le 2^{|T|}|F| .
 \tag{3}
$$

**Proof.** Fill the blocks in order. Just before filling $P_j$, condition on the trace outside $P_j$. The nonempty fibre on $P_j$ is union-closed, and filling the block adjoins its top if necessary. The weights on all remaining blocks are constant in this fibre. Apply the definition of $R_{b_j}$, remove this block's weight, and sum. The enlarged family is union-closed since the operation adjoins arbitrary unions with a fixed set. This proves (2) by iteration. For (3), add the corresponding $A_j$ instead of $P_j$. This produces a member $B$ of $F$ differing from the desired result only by extra points of $T$.

The argument also works on any occupied trace outside $T\cup\bigcup_j P_j$, with counts restricted to that trace. In a search, (2) and the middle estimate of (3) give a linear inequality in the counts of traces for rational $z_j$.

**Entropy version.** Let $X$ have any law on $F$, write $\Delta=\log_2|F|-H(X)$ and suppose all points of the $P_j$ have probability at most $p$ of being present under this law. Use bits throughout. Applying the entropy variational inequality to (2), or just taking divergence from the normalized weights, gives
$$
 \sum_j\big[p b_j\log_2 z_j-\log_2 R_{b_j}(z_j)\big]
 \le \log_2(|U|/|F|)+\Delta\le |T|+\Delta.
 \tag{4}
$$
In particular, one may take a uniform law on a retained portion of the rows and use the logarithm of the reciprocal retained fraction as $\Delta$.

For $p<a_s$, there is a single $z<1$ and $\eta>0$ such that
$$
 p b\log_2 z-\log_2 R_b(z)\ \ge\ \eta b\qquad(1\le b\le s).
 \tag{5}
$$
Indeed for $z=2^{-u}$ near $u=0$ each family missing the top has ratio strictly below one at $u=0$. For the other families the derivative in $u$ of the base-two log ratio at zero is minus their mean size, at most $-b a_s$. There are finitely many families to consider.

At $p=17/40$ take $s=3$ and $z=26/27$. The [integer checks](checked.txt) give
$$
 R_1=53/54,\qquad R_2=1405/1458,\qquad R_3=56213/59049.
$$
In (5) one may take $\eta=1/1890$. Thus blocks of size at most three have total size at most $1890(|T|+\Delta)$.

## 3. Bounding every point reached by a small addition

For any core $T$ let $B(T)$ contain $T$ and the union of **all** sets $A\setminus T$ for $A\in F$ such that $A\setminus T$ lies in the designated low-frequency set $S$ and has size at most $s$. Here the cap may refer to the law in (4).

We claim that
$$
 |B(T)|\le C(|T|+\Delta),\qquad C=(1+1/\eta)^s. \tag{6}
$$
Take a maximal disjoint collection of the nonempty additions of size at most $s$. Enlarge the core by all points of these additions. By (4) and (5) the new core size plus $\Delta$ is at most $1+1/\eta$ times the previous size plus $\Delta$, with the factor applied to the entire sum. Every original nonempty addition loses at least one point by maximality. Repeat on the remnants of the original list, always using their original members of $F$ and the enlarged core. After $s$ rounds nothing remains. This is where allowing the parts inside the core to vary is useful.

## 4. Counting by removing groups of $s+1$ points

Fix a background $D$ disjoint from a set $V\subseteq S$ of $n$ points. Count distinct $k$-sets $E\subseteq V$ realized as $A\setminus D$ for $A\in F$. Denote their collection by $\mathcal H$. Put $d=s+1$ and $b=1+|D|+\Delta$. We show
$$
 |\mathcal H|\ \le\ C_{k,p,s}
     \sum_{r=0}^{\lfloor k/d\rfloor} n^r b^{k-dr}.
 \tag{7}
$$
This counts each exterior set just once, even if it has many lifts. There is no assumption on the frequencies inside $D$.

For $k=0$ this is immediate. For $1\le k\le s$ all the points used lie in $B(D)$, so (6) suffices. Assume $k\ge d$.

**Finding a point.** If $n\ge 4Cb$, some $i\in V$ has the following property. For each $P\subseteq V$ with $i\in P$ and $|P|\le s$, the collection
$$
 \mathcal L(P)=\{E\setminus P:E\in\mathcal H,\ P\subseteq E\}
$$
has no $R$ pairwise disjoint members, where $u=1/(8C)$ and $R=\lceil u^{1-k}\rceil$.

Otherwise for every $i$ fix a witnessing $P_i$ and $R$ disjoint remainders. Form $T\subseteq V$ by independent selections of probability $u$. Each remainder is contained in $T$ with probability at least $u^{k-1}$, independently for the disjoint list for this $i$. With probability at least $1-(1-u^{k-1})^R\ge1-\exp(-1)>1/2$, some remainder is contained in $T$. In that event $i\in B(D\cup T)$, since only a subset of $P_i$ can remain outside the enlarged core in the corresponding row. Consequently $\mathbb E|B(D\cup T)|>n/2$. But (6) gives at most $C(|D|+\Delta+un)\le3n/8$.

**Covering all sets through the point.** Start with $P=\{i\}$. While $|P|\le s$, take a maximal disjoint list in $\mathcal L(P)$. Its union has fewer than $kR$ points and meets every remainder. Branch by adjoining each possible point of this union to $P$. Empty lists terminate that branch. After $s$ steps there are at most $(kR)^s$ possible $d$-sets $P$. Every $E\in\mathcal H$ containing $i$ contains one of them.

**Induction.** For each such $P$, count the remaining $k-d$ points using background $D\cup P$ and designated set $V\setminus P$. Apply (7) at $k-d$, with $b+d\le(1+d)b$. This bounds the number of sets lost on deleting $i$. Repeat on the smaller designated set until fewer than $4Cb$ points remain. Its remaining count is at most $(4Cb)^k$. There have been at most $n$ deletions, so the sum of the inductive bounds has precisely the powers $n^r b^{k-dr}$ for $r\ge1$ in (7). All constants depend only on the displayed parameters.

For the uniform law and $D=\varnothing$, (7) gives the desired upper bound. One may first restrict $V$ to the union of the $k$-sets being counted. A minimal subcollection covering this union has a private point in each member, so all its nonempty subunions are distinct members of $F$. Hence at most $k\log_2(|F|+1)$ points are used. This proves the bound in terms of the family size.

## 5. A matching construction

Let $p>a_d$. For every fixed $j\ge d$ there is a finite union-closed family on $j$ designated points and some additional points with all designated frequencies **strictly below** $p$, containing the empty set and the set of all $j$ designated points with no additional points.

To see this, choose a family $W$ on $j$ points containing its top and attaining $a_j\le a_d$. Average its cyclic relabellings equally often so that all point frequencies average to $a_j$. Use $M\ge2$ additional points as tags, with $M$ divisible by $j$. Write $T$ for their set. Take the following layers.

* With no tags take the empty set and the full designated set.
* With exactly $T\setminus\{i\}$ as tags take the $i$-th relabelling of $W$, repeating the cycle as needed.
* With all tags take the entire cube on the designated points.

Unions within a layer stay in it. Adding the full designated set is allowed in every layer, and joining two different layers missing one tag gives all tags. For $M$ large the designated frequencies are less than $p$, since they tend to $a_j$. The use of tags to combine test families is related to the [construction for linear systems](../../../generators/completeness/).

Write $k=rd+\ell$ with $r\ge1$ and $0\le\ell<d$. Use $r$ groups of blocks, each with $t=\lfloor n/k\rfloor$ blocks. The first group has $d+\ell$ designated points per block and every other group has $d$. Take the Cartesian product over all blocks and, if needed, pad the designated ground with unused points. A full designated set in one block from each group, empty elsewhere, gives $t^r$ different $k$-sets. The block sizes and tag counts are fixed as $n$ grows. If designated points must all occur, for large $n$ one may instead reserve one block of size between $d$ and $d+k-1$ for the leftover points by reducing $t$ by one when the leftover size is between $1$ and $d-1$.

At $p=17/40$ take $W=\{\varnothing,\{1\},\{2\},\{1,2\},[j]\}$ for $j=4,5,6,7$. Here the [checker](check.py) verifies the following blocks explicitly.

| Designated points | Tags | Members | Each designated frequency |
| ---: | ---: | ---: | ---: |
| 4 | 12 | 78 | $11/26$ |
| 5 | 10 | 84 | $5/12$ |
| 6 | 12 | 126 | $53/126$ |
| 7 | 21 | 235 | $98/235$ |

Every tag in these examples has frequency above half.

## Checks

Run with Python 3.10 or later in this directory.

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The replay enumerates the four one-block minima and the first three weighted maxima. It raises the inequalities in (5) to the common power 7560 to use integer comparisons. It also checks (2) and the first inclusion in (3) on all nonempty union-closed families on four points at the stated $z$, and verifies the four tagged constructions. The counting argument in §§3–4 is analytic.
