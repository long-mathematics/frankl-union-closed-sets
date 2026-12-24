# Counting members inside twelve points

Call a set free if it contains no nonempty family member. Let $V$ be a twelve-set in the ground of a strict counterexample with the empty member. **If there is no free seven in $V$, at least 189 nonempty members are contained in $V$.** There is no size cutoff in this lemma.

Use the absence of singleton and pair members, the [free four on five and free five on eight](../finite551/README.md#finding-five-points), and the bound of $\lfloor n/2\rfloor$ triples on any $n\ge3$ points. For the last assertion apply [Pulaj, Corollary 11](https://arxiv.org/pdf/1903.02317#page=12) on the actual union of the triples if it has at least four points. These are restrictions inherited from the ambient counterexample.

## Deletions

Restrict to members contained in $V$ and adjoin $V$ if necessary. This preserves closure and all the small-set restrictions. We prove a lower bound strictly above 189 on the number of nonempty members in this enlarged family.

Write $\tau$ for the minimum number of points hitting every nonempty member. On $n$ points it is $n$ minus the largest free size, so initially $\tau\ge6$. Deleting a point and keeping only members avoiding it lowers $\tau$ by at most one, since one can put that point back into a hitting set. Discarding unused points has no effect.

Two consequences when $\tau\ge d>0$ are used throughout.

* The size of the union is at least $m_d$, where $(m_1,\ldots,m_6)=(3,6,7,9,10,11)$. Indeed, on zero through eleven points the respective free sizes are at least $0,1,2,2,3,4,4,4,5,5,5,5$.
* There are at least $2^d-1$ nonempty members. Every point of a minimum hitting set has a private member meeting the hitting set just there. Unions of such members realize every nonempty trace there.

At each step delete a uniformly chosen point in the current union and restrict the ground to the new union. Record the successive sizes as a path $p$ beginning with 12. At a path ending in $n$, take $t=7-|p|$, so $\tau\ge t$. Relabel the current union uniformly. For fixed sets of sizes $a,b$ with intersection size $h$, let $P_p(a,b,h)$ be the joint probability of this path and presence of both sets. The empty set and the whole current union are always present. Write $P_p$ for the path probability. The root probability is one.

The [checker](interior.py) uses variables in $[0,1]$. It identifies symmetric pairs, repeated sets and sure events in `pair`. When a child has size $n-1$, its event is exactly that the whole remaining set is present. Thus a single membership there is joint membership with that whole set in the parent. A pair covering all remaining points already forces that set by closure. These identifications use exchangeability under relabelling.

For a pair fitting in $n-1$ points, put $u=a+b-h$. The transition is
$$
 \binom{n-1}u P_p(a,b,h)
 =\sum_{j\ge u}\binom ju P_{(p,j)}(a,b,h).
$$
Place the pair uniformly among the surviving $n-1$ positions. Both sets must lie inside the new union. Given its size $j$, the fraction of placements there is $\binom ju/\binom{n-1}u$, and the placement inside is uniform. This also gives the path mass equation at $u=0$.

At each tested node through $t=2$, impossible paths with $n<m_t$ have mass zero. Otherwise impose the triple bound and bound every pair probability above by the path mass, each single membership probability and the joint probability of either operand with their union. For a fixed $b$-set $B$ with $d=t-n+b>0$, the restriction inside $B$ has hitting number at least $d$. It has at least $2^d-1$ nonempty members and a maximum of size at least $m_d$. Multiply both counts by the indicator that a fixed $a$-set $A$ is present, allowing $A$ empty. When $|A\cap B|=h$, the multiplicity for size $i$ and intersection $k$ with $A$ is $\binom hk\binom{b-h}{i-k}$. This gives `restrictions`.

## Extensions above a member

Fix a present proper nonempty $a$-set $A$. On its $r=n-a$ outside points take all extensions $X$ with $A\cup X$ present. This is exactly the projection off $A$ by closure. Its hitting number is at least $l=t-a+f_a$, with $f_a$ the free size guaranteed above. Indeed, a hitting set for nonempty extensions can be supplemented by at most $a-f_a$ points inside $A$. Use this when $l>0$.

Write $N_i$ for the number of size-$i$ extensions. After multiplication by the path and membership indicators its expectation is $\binom ri P_p(a,a+i,a)$. Use the following constraints in `extensions`.

1. Each fixed set of $r-l+j$ outside points contains at least $2^j-1$ nonempty extensions for $1\le j\le l$.
2. In any $b$-set containing $A$ with $d=t-n+b>0$ and $m_d>a$, the maximum member inside contains $A$ and has size at least $m_d$.
3. Put $D=N_1$. Closure gives $N_j\ge\binom Dj$ for $j\ge2$. For $b=r-l+1\ge2$ we also have
$$
 \sum_{i=2}^b\binom{r-i}{b-i}N_i\ge\binom Db+\binom{r-D}b .
$$
Every $b$-set made entirely of singleton extensions is itself an extension. Every $b$-set avoiding them contains a nonempty extension of size at least two. These two classes are disjoint. Both right sides in item 3 are discrete convex functions of $D$, so use the lower lines through consecutive integers.
4. For $(r,l)=(5,3),(6,4)$ the checker verifies three further [weighted sums](prices.json). Relabel the singleton extensions as the first $D$ points. Enumerate all layers of pairs containing every pair of singleton extensions. Every triple without a smaller nonempty extension is forced because $r-l+1=3$. Close these sets under unions. A set belongs to that closure exactly when the union of generators contained in it equals it. The resulting 150 and 698 distinct count vectors suffice since additional members only increase the nonnegative weighted sums.

## Certificate

The objective is $\sum_{j=3}^{12}\binom{12}j P_{(12)}(0,j,0)$. Scale by $10^{15}$ and add [152 nonnegative integer multiples](weights.json) of inequalities written with left side at most zero, using both signs for equalities. This can only decrease the objective. Bound the resulting expression below by its constant plus every negative variable coefficient. The [exact result](interior.txt) after dividing by the scale is
$$
 189714019588686001/10^{15}>189.
$$
Integrality gives at least 190 nonempty members after adjoining the top. Removing a possible added member leaves at least 189. The replay uses only Python integer arithmetic. The optimization that found the multipliers is unnecessary for verification.
