# Three points of maximum degree in a first counterexample

Research note · 12 December 2026

Let $\mathcal F$ be union-closed, with nonempty union and $2n+1$ distinct members. Assume Frankl’s conjecture through $2n-1$ members and suppose every degree is at most $n$. Identify equal incidence columns first. Call a point **tight** when its degree is $n$, and let $T$ be the tight points. A generator below means a nonempty member that is not a union of two proper members.

**At least three distinct columns are tight.** The argument appears in the [repository’s trimming corollary](https://github.com/long-mathematics/frankl-union-closed-sets/blob/62d5593e19d0b20367ea43753314adff1bd528ea/research/finite179/manuscript/main.tex#L1102-L1110). See also [Norton and Sarvate](https://www.cambridge.org/core/journals/journal-of-the-australian-mathematical-society/article/note-of-the-unionclosed-sets-conjecture/D79DD8337D8A99B148F6F79DD9B3DCA7) for the nonempty-members convention. The following refinements give tests for exactly three. They do not prove that four are necessary.

## 1. A covering obstruction

A member minimal among those containing a chosen point is a generator. Deleting a generator preserves closure. If $|T|\le2$, delete such a member for each still unhit tight point, then remove arbitrary minimal members until $2n-1$ remain. Degrees are now at most $n-1$. This contradicts the hypothesis. Here one may assume $n\ge2$ since three distinct sets with maximum degree one cannot be a failure. The remaining family has nonempty union.

More generally **no two generators cover $T$**, since deleting them would suffice. Each generator therefore misses at least two tight points, as any one remaining point could be hit by a second generator. For $1\le k<n$, a set of $2k$ generators cannot hit every point $i$ at least $k-(n-\deg i)$ times. Otherwise deleting them leaves $2(n-k)+1$ members with all degrees at most $n-k$. The same holds for a sequence of deletions in which each row is a generator when removed.

For example, choose a minimal cover of $T$ by generators lying inside a member that contains $T$. Such a cover exists by generation of a finite family. Each chosen generator has a private tight point, so all nonempty subunions are distinct. At least three generators are necessary. Thus the member contains a copy of the nonempty part of a Boolean cube of dimension at least three. If the minimum positive rank is $s$, each generator avoids the private points of the others, so the covering member has size at least $s+2$.

## 2. What equality forces

Suppose $T=\{x,y,z\}$. Every generator meets it in at most one point. In particular each of the three singletons occurs as a trace and unions give the three pairs and the triple. The empty trace also occurs. If the empty member is absent, replacing a minimal member by the empty member preserves closure, size and strict failure. Such a member must avoid $T$ or the three-point bound would fail after replacement.

Write $F_I$ for the family of exterior parts $B\setminus T$ of members with trace $B\cap T=I$. Then for every nonempty $I$,
$$
 F_I=\left\{\bigcup_{i\in I}B_i:B_i\in F_{\{i\}}\right\}.
$$
Decompose a member into generators and group them by their single tight point, assigning generators disjoint from $T$ to any group. Conversely take unions. The same reasoning works inside every present principal ideal. Thus if a row contains $j$ tight points, it contains witnesses for all $2^j-1$ nonempty subtraces. In particular, all higher trace layers are determined by the singleton layers.

If $a=|F_\varnothing|, b_i=|F_{\{i\}}|, c_{ij}=|F_{\{i,j\}}|$ and $d=|F_T|$, then
$$
 c_{ij}=b_k+a-d-1 \quad(\{i,j,k\}=T).
$$
Indeed the number of members containing neither $i$ nor $j$ exceeds the number containing both by exactly one. These are equalities, with the same offset for all three pairs.

## 3. Small ranks in the 201-set search

In the historical calculation for odd sizes 183 through 199 we use the [overlap result](https://github.com/long-mathematics/frankl-union-closed-sets/blob/62d5593e19d0b20367ea43753314adff1bd528ea/entropy/finite/fourteen/context/frankl_restrictions.md) under its stated inputs. Distinct triples must be disjoint. A singleton or two-set would already imply a frequent point by adjoining it to avoiding members. Every four-set is therefore a generator, since two distinct proper nonempty members inside it would be overlapping triples. Consequently each triple and four-set contains at most one tight point when $|T|=3$.

For each exterior three-set $E$ let $P_E$ consist of those $i\in T$ for which a member with trace $\{i\}$ has exterior contained in $E$. Put $k_E=|P_E|$. At most one distinct triple with a singleton trace can witness this condition inside $E$, since two two-subsets of $E$ intersect. All other witnesses must use the entire exterior $E$.

It follows that for $I\subseteq T$ of size at least two,
$$
 E\cup I\in\mathcal F\quad\Longleftrightarrow\quad I\subseteq P_E .
$$
Necessity is the generator decomposition. For sufficiency, at least one witness has exterior exactly $E$, so their union works. Write $N_{r,j}$ for the number of rank $r$ members containing exactly $j$ tight points. Then
$$
 N_{5,2}=\sum_E\binom{k_E}{2},\qquad N_{6,3}=\sum_E\binom{k_E}{3},
 \qquad 3N_{6,3}\le N_{5,2}\le\tfrac32 N_{4,1}.
$$
For the upper bound, the number of four-set witnesses above $E$ is at least $k_E-1$. For $k_E=2,3$ this suffices. Each four-set is charged only at its own exterior. No five-set contains all three tight points, since the required singleton witnesses would be overlapping triples on the same two exterior points.

## 4. A way to change the family

Let $J_x,J_y,J_z$ be any three generators with respective singleton traces. Remove them, leaving $\mathcal R$. If there were any $W\subseteq J_x\setminus T$ absent from $\mathcal R$ such that $W\cup B\in\mathcal R\cup\{W\}$ for every $B\in\mathcal R$, adjoining $W$ would give a smaller failure. Indeed the size is now $2n-1$, the three tight degrees dropped by one, and no other degree increased since $W\subseteq J_x$. Thus every such absent $W$ has a blocking union. It suffices to try generators of $\mathcal R$ as partners, since compatibility with each generator propagates by successive unions. This necessary condition leaves open whether a replacement must exist.

## 5. Moving a whole group of rows

We can work with the empty member, by the replacement argument above. Fix a tight point $x$ and write
$$
 B=\{R\in\mathcal F:x\notin R\},\qquad C=\{R\setminus\{x\}:R\in\mathcal F,\ x\in R\}.
$$
Then $|B|=n+1$, $|C|=n$. Both are union-closed and $b\cup c\in C$ for all $b\in B,c\in C$. Put $D=C\setminus B$ and $U=B\cup C$. The members of $D$ are exactly the projections of rows containing $x$ that have no partner without $x$.

**There are at least three such rows for each tight point.** First, any inclusion-minimal $W\in D$ lifts to a generator. Otherwise a representation by proper members would project to a representation by rows in $B$, by minimality of $W$. This would give $W\in B$. Hence $W$ avoids the other two tight points.

Write $u=|D|$. We have $|U|=n+1+u$ and $|B\setminus C|=u+1$. The latter family contains the empty row since a singleton is impossible. For any other point $i$,
$$
 2\deg_U(i)=\deg_{\mathcal F}(i)+\deg_{B\mathbin\triangle C}(i).
$$
When $u=0$ the right side is at most $n$, contradicting the conjecture on $U$. For $u>0$ the right side is at most $n+2u-1$. Nontight points lose one in the first term. The other two tight points miss both the empty row and $W$ in the second. This excludes $u=1$. For $u=2$, the right side is at most $n+3=|U|$. Equality requires the point to belong to both nonempty rows of $B\setminus C$. If $|U|$ is odd this is already a contradiction. If even, delete a minimal nonempty row of $B\setminus C$ from $U$. It is minimal among all nonempty rows in $U$ because $C$ is upward closed inside $U$. Every point at equality loses one, so the result is a smaller failure. All these applications have size at most $2n-1$ since $n\ge4$ by the elementary small cases or the existing small-family theorem.

**Every component needs a paired predecessor.** Join two distinct members of $D$ by an edge if one contains the other. Let $K$ be a connected component and put
$$
 E_K=\{A\in B\cap C:A\subseteq W\text{ for some }W\in K\}.
$$
Move all rows of $K$ to the lower layer by removing $x$, and discard the upper copies of $E_K$. The new layers are
$$
 B'=B\cup K,\qquad C'=C\setminus(K\cup E_K).
$$
Indeed $B'$ is union-closed. Joining a row of $K$ to another row of $B'$ gives a member of $C$ which either belongs to $B$ or lies above that row in $D$, hence belongs to $K$. Also $K\cup E_K$ is a lower ideal in $C$, because every unpaired predecessor is comparable to its witness in $K$. Thus $C'$ is an upper ideal in $C$, and $C$ is an upper ideal in $U$. This proves closure of the changed family.

If $E_K$ is empty, the size is unchanged and $x$ loses at least one occurrence. All other degrees stay unchanged. Only two tight points remain, which is impossible. If $E_K$ consists of just one row, that row must avoid both other tight points. Otherwise the family now has size $2n$ and at most one degree still equal to $n$. One minimal deletion hitting that point if needed gives a smaller failure. If $|E_K|=2$, its two rows cannot together cover both other tight points, since then the changed family itself would be a smaller failure. These conditions locate explicit obstructions to the move. They leave open whether all three directions can be blocked simultaneously under the exterior degree constraints.

## 6. Limits of the trace test

The accompanying `check.py` exercises all 88 local cases in Section 3, including possible exterior-only triples. It also constructs a 183-member union-closed family with three marked degrees 91 and all generators meeting the marks at most once. Its largest exterior degree is 182. **It is not a counterexample.** It shows why the three marked degrees and the generation rule alone do not give a contradiction. Any exclusion must also use further information such as the exterior degree budget or smaller-family hypotheses.

Run `python3 -IB check.py` in the extracted archive. The local verification does not enumerate candidate families.

The audit also checks the component move and its exact effect on degrees for every two-layer union-closed family on three exterior points with the empty member and no singleton in the marked direction. No counterexample assumption is needed for this part.
