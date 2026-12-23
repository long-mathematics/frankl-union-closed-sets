# A one-power error bound for Frankl-complete uniform families

[Earlier paper](../fc-leading/) · [Transfer checks](check.py) · [Replay](checked.txt) · [Research log](../ongoing.md)

**Research draft for independent review, 23 December 2026.** For fixed $k\ge4$ the proposed bound is
$$
 \boxed{\displaystyle \mathrm{FC}(k,n)
     =\tfrac12\binom{n}{k-2}+O_k(n^{k-3}).}                            \tag{1}
$$
In particular $\mathrm{FC}(5,n)=n^3/12+O(n^2)$. The error in the [Hexagon paper, v1](https://hexagonmath.org/pdf/2612.04927v1) is $O(n^{59/20})$ at $k=5$. The result for $k=4$ already has the order in (1). This argument leaves the next coefficient open.

Here a configuration is Frankl-complete (FC) if every finite union-closed extension, with arbitrary additional points, has an element of the original support in at least half its rows. The threshold is the least number of distinct $k$-sets on an $n$-point ground that forces this property. It concerns the prescribed support. The general union-closed sets conjecture remains open.

The change is in the count of common extensions of a fixed pattern. We prove that the family of extensions loses a full power in size. In fact, apart from a bounded number of points, it loses two powers. The proof uses only the margin of the base pattern. It never increases the number of marked points in the margin inequality.

## 1. Common extensions

Fix a nonempty pattern $\mathcal P$ of nonempty subsets of $U=\bigcup\mathcal P$, $|U|=u$. Use positive weights $w$ of sum $W\ge1$. Write
$$
 s(B)=\sum_{X\in B}(2w(X)-W).
$$
Assume the following **margin** from [the earlier paper, equation labelled margin in the source](../fc-leading/main.tex). For every union-closed $B\subseteq 2^U$ and $R\supseteq B$ on $U$ with
$$
 X\cup Z\in B\quad (X\in R,\ Z\in\mathcal P\cup B),
 \qquad s(B)\ge |R\setminus B|                                      \tag{2}
$$
where the assertion is that the union condition implies the inequality. It includes empty slices.

**Common-extension theorem.** Let $V$ be disjoint from $U$ and let $\mathcal H\subseteq\binom Vd$, $d\ge1$. Suppose that
$$
           \{T\cup S:T\in\mathcal P,\ S\in\mathcal H\}
$$
is non-FC. Then $|\mathcal H|=O_{u,W,d}(|V|^{d-1})$. For $d\ge2$ there is a set of $O_{u,W,d}(1)$ points of $V$ meeting all but $O_{u,W,d}(|V|^{d-2})$ members. At $d=2$ a matching has strictly fewer than $5W-1$ edges.

Take a counterexample to FC on the original support and slice it by any exterior points. Equivalently, for the proof just use one witnessing family, absorbing any exterior points into the labels of the slices below. We can drop unused points of $V$ before doing this. Every marked and used tail point has strictly negative balance, meaning its number of occurrences minus its number of omissions. Assume $\mathcal H$ is nonempty.

## 2. Count failed destinations

Write the family as rows $(X,I)$ with $X\subseteq U$ and $I$ a label consisting of all other points of that row. Write $B_I$ for the set of possible $X$ at label $I$, allowing empty slices. Set
$$
 A=\sum_I s(B_I)_+ .
$$
For $S\subseteq V$ call a destination label $J\supseteq S$ bad for $S$ if for some $I$ with $I\cup S=J$, some $X\in B_I$ and some $T\in\mathcal P$ one has $X\cup T\notin B_J$. Let $D(S)$ count these labels, **once each**, irrespective of how many witnesses they admit. In particular
$$
 D(S)=0\quad(S\in\mathcal H),\qquad
 A< W 2^u D(\varnothing).                                             \tag{3}
$$
The first claim holds by adjoining the prescribed rows. For the second, a label good for the empty set has $s(B_I)\ge0$ by (2) with $R=B_I$. Any slice loses at most $W2^u$, and the sum of the scores is strictly negative.

Let $L(S)$ count rows disjoint from $S$ missing their extension by $S$, and $H(S)$ count rows containing $S$ missing their deletion of $S$. In particular $H(\varnothing)=0$. For disjoint $S,P$,
$$
 H(S\cup P)\le H(S)+H(P),\qquad H(P)<L(P)\quad(1\le|P|\le2).     \tag{4}
$$
Delete $S$ then $P$, recording the first failure. In the second case restoring $S$ recovers the original row. For a pair, twice $H-L$ equals the sum of the two point balances. For a singleton it is $H-L$ itself that equals the balance.

## 3. Two transfer inequalities

Fix $S$, $a=|S|$, and $m$ pairwise disjoint nonempty petals $P$ of size one or two outside $S$ in $V$. Write $E=\sum_P D(S\cup P)$. We claim
$$
 mD(S)\le\sum_P\big[(2^{|P|}-1)H(P)+2^{|P|}D(S\cup P)\big],       \tag{5}
$$
$$
 \sum_P L(P)\le 2^a\big[H(S)+A+2^u E\big].                       \tag{6}
$$

**Upward step (5).** Fix one petal. For each bad $J$ choose a witness $I,X,T$ and put $Z=X\cup T$. The new destination $J\cup P$ is either bad for $S\cup P$ or contains $Z$ in its slice. In the second case $(Z,J\setminus P)$ must be absent. Its union with $(X,I)$ would give the missing $(Z,J)$, since $I$ agrees with $J$ on $P$. Thus $(Z,J\cup P)$ is counted by $H(P)$. A new label has at most $2^{|P|}$ old labels above the same exterior. For an upper endpoint the old label cannot already include all of $P$, leaving $2^{|P|}-1$ possibilities. For example with one marked point and a petal of size two, take the four subsets of the petal and the full three-set. All three proper petal labels are bad for the empty set, with just one upper endpoint and no bad full label.

**Downward step (6).** For each source $(X,I)$ counted by $L(P)$, put $J=I\cup S\cup P$. Record
$$
                           (J,X,I\cap S).
$$
This record is injective even across the different petals. For one petal it recovers $I$ because $I$ misses $P$. For two different petals with the same record, the union of the two sources has mark $X$ and label $(J\setminus S)\cup(I\cap S)=I\cup P$, contradicting the missing extension. This is where disjointness is used.

* If $X\in B_J$, then $(X,J\setminus S)$ is absent, as its union with the source would give $(X,I\cup P)$. This costs at most $2^a H(S)$ records.
* If $X\notin B_J$ and $J$ is bad for $S\cup P$, allow all $2^{a+u}$ choices per failed destination and petal.
* Otherwise, collect at each $J$ the distinct missing marks $X$ from these remaining records, possibly from different petals. For each such $X$, goodness for its own $S\cup P$ gives $X\cup T\in B_J$ for all $T\in\mathcal P$. Also $X\cup Z\in B_J$ for all $Z\in B_J$ by union with the source. Goodness for even one of these petals makes $B_J$ stable under the pattern by taking the source label to be $J$ itself. Hence adjoining all collected marks to $B_J$ gives a valid $R$ in (2). They number at most $s(B_J)$ and cost at most $2^a A$ records in total.

This proves both bounds. No union condition between two collected marks is needed.

## 4. Descent and counting

Normalize the error at $S$ by $H(S)+A$, keeping the inequality in multiplied form to allow zero. Put
$$
 c=2^{u+d},\quad C=32(c+1),\quad
 \eta_a=\frac{1}{2^uW C^a},\qquad
 t=\left\lceil\frac{6\cdot2^d}{\eta_d}\right\rceil .
$$
Start by selecting the members of $\mathcal H$. For $a=d-1,\ldots,0$ select an $a$-set $S$ whenever there are $t$ disjoint petals as above with all $S\cup P$ already selected. Every selected set satisfies
$$
                        D(S)\le\eta_a(H(S)+A).                         \tag{7}
$$
Indeed the claim holds at level $d$. Write $R_*=H(S)+A$, $e=\eta_{a+1}$ and use exactly $t$ petals. By induction and (4), then (6),
$$
 E\le e\left(tR_*+\sum_P H(P)\right)
   \le e\big[(t+2^a)R_*+c E\big].
$$
As $ec\le1/2$ and $t\ge 2^a$, we get $E\le4etR_*$. Now (5), (4) and (6) give
$$
 D(S)\le\left(3\cdot2^a/t+4(3c+4)e\right)R_*\le\eta_a R_* .
$$
The two terms are each at most $\eta_a/2$. Thus the empty set cannot be selected by (3).

There are fewer than $t$ selected singletons. For $2\le r\le d$ consider the inclusion-minimal selected $r$-sets containing a fixed $(r-2)$-set $Z$. Their two-point remainders form a graph of maximum degree and matching number both below $t$. A large star would select $Z$ together with its center. A large matching would select $Z$. Each contradicts minimality. The endpoints of a maximal matching therefore cover at most $2(t-1)^2$ edges in all. Summing over $Z$ gives $O_{u,W,d}(|V|^{r-2})$ such minimal sets. Each has at most $|V|^{d-r}$ completions. Every member of $\mathcal H$ contains a minimal selected set. This proves both counting conclusions.

For the first conclusion alone the proof can use just singletons as petals. Peel all edges through any $(d-1)$-set of positive degree below $t$ until none remains. A nonempty remainder would select every subset of every remaining edge, descending by size, since each such proper subset extends to a $(d-1)$-set of degree at least $t$. Hence $|\mathcal H|\le(t-1)\binom{|V|}{d-1}$ independently of the pair argument.

## 5. An explicit matching bound for pairs

Let $d=2$ and keep only a matching of $m>0$ tails. Slice by their $2m$ points, placing all other unmarked points in the unchanged part of each label. Call a label active if it contains a whole pair. Every active slice is stable under the pattern. Write $S_+$ for the sum of scores over active labels, all nonnegative.

For each active label $J$ and each matched pair $P\subseteq J$, collect the marks in $B_{J\setminus P}\setminus B_J$. These collections for one $J$ are disjoint by union closure. Together with $B_J$ they satisfy (2), by adjoining $T\cup P$ or taking union with a row of $B_J$. Thus
$$
                        \sum_P H(P)<\sum_P L(P)\le S_+.              \tag{8}
$$

For a fixed pair, freeze all other label points with no other pair complete. Let $O,B_1,B_2,D$ be the four slices in the order empty, either singleton, full on that pair. The three lower slices consist of inactive labels. All their marks outside $D$ are eligible extras in (2) for $D$. A given extra cannot occur in both $B_1$ and $B_2$. Therefore
$$
 |O\setminus D|+|B_1\setminus D|+|B_2\setminus D|\le2s(D).
$$
Put $h=|D\setminus O|$. Then $s(O)\ge s(D)-W(h+|O\setminus D|)$. For either middle slice $B_i$, take the upper closure of $B_i\cap D$ inside $D$. It is union-closed and stable under the pattern because $D$ is. Each added mark is outside $O$, since otherwise union with the witnessing middle row would put it in $B_i$. The upper closure has nonnegative score by (2), so
$$
 s(B_i)\ge -W(h+|B_i\setminus D|),\qquad
 s(O)+s(B_1)+s(B_2)\ge(1-2W)s(D)-3Wh.
$$
Summing over pairs and frozen labels counts every inactive slice $m$ times, each full slice with just one complete pair once, and at most $\sum_P H(P)$ upper endpoints. By (8) and $W\ge1$,
$$
                 m\sum_{I\text{ inactive}}s(B_I)>-(5W-1)S_+.
$$
The overall sum is negative. Consequently $m<5W-1$. For the six type C patterns of the earlier paper, $W\le25/4$, so at most 30 disjoint pairs can occur. The endpoints of a maximal matching give a cover of size at most 60.

## 6. Application to uniform families

We spell out the inputs from [Long, *Sharp leading constants for Frankl-complete uniform families*, v1](https://hexagonmath.org/pdf/2612.04927v1). The [source](../fc-leading/main.tex) names the relevant results by their LaTeX labels. None of the following inputs uses the old multipartite tail estimate.

1. For a non-FC family of $k$-sets, the ordered-triple lemma (label `order`) gives a point order and a triple system $\mathcal K_3$ of bounded point degree, depending only on $k$. Apart from $O_k(n^{k-3})$ exceptions, each member starts with a triple in that system.
2. The table in the source's finite-pattern section (label `patterns`) divides the seventeen configurations into types B and C. The boundary inequality of the finite lemma and the approximate stability of each triple in $\mathcal K_3$ exclude all type B copies there. Indeed each pooled term $H(T)-L(T)-K M(T)$ is at least $(1-(1+K)\varepsilon_3)H(T)\ge0$, contradicting strictly negative weighted balance. Here the counts concern the triple $T$ on the original ground, $M$ counts missing tops and $\varepsilon_3=2^{-90}$.
3. The six type C patterns (IDs 10, 12, 13, 14, 15 and 16) are connected and satisfy exactly (2) with $1\le W\le25/4$. The intersection lemma (label `half`) gives at most half as many triples as support points in any triple system avoiding all seventeen patterns.
4. The ordered four-point block construction in the lower-bound proof gives $\tfrac12\binom n{k-2}-O_k(n^{k-3})$ as a lower bound, by expanding the leading term. The construction follows Morris and Liu.

Group the remaining sets by their last $d=k-3$ points $S$, and call the family of first triples $\mathcal A_S$. There are $O_k(n)$ copies of the connected type C patterns in $\mathcal K_3$, by growing from a first triple in bounded degree. Fix such a copy on $U$. Its common tails form a family $\mathcal H$ as above, since all the prescribed unions are in the non-FC family. Non-completeness passes to the subconfiguration by the same witnessing extension. Therefore only $O_k(n^{d-1})$ tails can realize that copy. Delete one triple per occurrence in the corresponding $\mathcal A_S$. Even counting repeated deletions this costs $O_k(n^d)$ members, as required.

The remaining triples for $S$ use only the $p_S$ points strictly preceding all of $S$. Their number is at most $p_S/2$ by input 3. Since every $(d+1)$-set has a unique first point,
$$
                \sum_{|S|=d}p_S=\binom n{d+1}.
$$
Adding the exceptions gives the upper bound on the size of a non-FC family. Passing to the threshold adds at most one for all sufficiently large $n$. Input 4 proves (1). The argument replaces the earlier common-extension lemma, without changing the published paper or its data.

A [second proof](../feedback/links/#5-the-uniform-threshold-with-smaller-certificates) applies the common-extension theorem to all seventeen patterns with larger constants. It also gives a shorter verification of the positive triple cases.

## 7. Verification and limitations

Run from this directory with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py | diff -u checked.txt -
(cd ../fc-leading && python3 -IB verify.py | diff -u replay.txt -)
(cd ../fc-leading && python3 -IB audit_checks.py | diff -u audit-log.txt -)
(cd ../four-sets && python3 -IB verify.py)
~~~

The [new checker](check.py) computes failed labels from their definition. It checks (5), (6), record injectivity, the three types of charges, the square argument and the example requiring a factor of three. First, three small patterns are used, a singleton, a pair, and two singletons. Their margins are checked by enumeration. For each pattern the [replay](checked.txt) uses all 4,960 union-closed families on four labelled points including the empty family, then 150 seeded samples on five label points plus the marked points. It also tests twelve generated extensions for each of the six type C patterns with their exact rational weights, using a single pair, a matching, three singleton tails and a star. No simultaneous negative-balance assumption is used in those checks.

The remaining commands replay the [existing finite inputs](https://github.com/long-mathematics/frankl-union-closed-sets/tree/deb94d253a058c93cd636d94bfb8d88125102ee9/research/fc-leading) and [associated certificate data](../four-sets/certificates.json). These checks do not certify the general induction by themselves. The proof, including the transition to the uniform threshold, is written mathematics and awaits independent review.
