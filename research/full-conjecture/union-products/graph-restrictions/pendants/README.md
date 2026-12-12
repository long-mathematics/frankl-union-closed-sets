# Large restrictions with at most two generators per point

[Ongoing research](../../../../ongoing.md) · [Graph setup](../README.md) · [Random order argument](../forced/) · [Exact check](check.py) · [Certificates](bases.txt) · [Output](checked.txt)

Research draft for independent review · 12 December 2026

**Theorem.** Include the empty set in a finite union-closed family with nonempty union. Keep exactly the rows contained in a fixed set of points. If this keeps at least half the rows and every retained point is in at most two nonempty union-irreducible generators of the restriction, some point occurs in at least half the **whole** family.

Generators may be comparable. There is no lower bound on the fraction of generator selections giving distinct unions. All discarded rows are unrestricted subject to union closure.

**Consequence for a counterexample.** Write $M_x$ for the indices of the generators containing $x$ in the full family. For **every** $x$ there is a $y$ with $|M_y\setminus M_x|\ge3$. Indeed the rows missing $x$ comprise more than half, and their irreducible generators are exactly the original ones missing $x$. Any decomposition of a retained generator would use only retained members. The same reasoning applies to the simultaneous omission of any list of points if at least half the rows remain.

## 1. Grouping comparable generators

Use [Section 1 of the graph setup](../README.md#1-what-to-prove-for-one-component). A strict counterexample gives a connected component with at least two vertices (generators $G_v$), joined for shared points and marked for private points. Let $H$ consist of the $l$ distinct unions of the component, including the empty union. A uniform row is represented by the uniform set $S$ of generators **not** contained in it. The allowed states $S$ are those in which every unmarked vertex in $S$ has a neighbor in $S$. See [the correspondence](../README.md#2-counting-on-the-graph). Write $s_v=\Pr(v\in S)$ and $q_{vw}=\Pr(v,w\in S)$. These are the probabilities of missing a private point and a shared point, respectively, whenever such points exist.

There is a random stable family $W$ with uniform row $Z$ given $W$ as in the graph setup. At every point the probability of membership in $Z$ is strictly below the probability of omission in $H$. The conditional entropies $H_v$ of $Z$ on $G_v$ given $W$ and the exterior satisfy
$$
 \sum_v\gamma_v H_v\le\mathbb E\log_2|W|\le\log_2 l
 \quad(0\le\gamma_v\le1,\quad \gamma_v+\gamma_w\le1\text{ on edges}). \tag{1}
$$
The single-generator fibre bound applies at every vertex. We use the joint estimate (3) of the graph setup only where both differences of the generators are nonempty.

Call the unmarked degree-one vertices **pendants**. Each pendant generator is contained in its neighbor. Conversely every proper containment is of this form, since no point belongs to three generators. Two pendants cannot be adjacent, as their generators would be identical. Group all pendants with their respective neighbors. Call the remaining vertices the **core**. A core vertex may itself have only one core neighbor.

For a core vertex $v$ let $d$ count core neighbors and $h$ count its pendants. Put $T=2^h$. In a state, if $v$ is absent, all its pendants are absent. If $v$ is present it allows all $T$ pendant patterns, except that an unmarked $v$ with no present core neighbor requires a nonempty pattern. Such a vertex cannot have $d=0$ in the graph, since then its generator would be the union of its pendant generators. In particular every unmarked core vertex has $d\ge1$, and has $d\ge2$ when $h=0$.

Suppress the index $v$ and put
$$
 s=s_v,\quad D=\Pr(v\text{ absent, unmarked, with no present core neighbor}),\qquad
 \epsilon=1-s-D.
$$
Inserting $v$ into a state counted by $D$ allows $T-1$ patterns. Each state counted by $\epsilon$ allows $T$. If $h>0$, any given pendant is present with probability $(1-\epsilon)/2$. Indeed among states with $v$ present, the two values of that pendant pair off except for one excess present state per state counted by $D$. Thus twice the probability is $s+D$. This also gives the omission probability of every point of the pendant.

## 2. Counting leaves and blocked groups

A **leaf** at $v$ in a state means that $v$ is present, unmarked, has no present pendant and has exactly one present core neighbor. It points to that neighbor. Write $L$ for its probability. Let $Y_v$ be the event that some core leaf points to $v$, precisely the obstruction to deleting the whole group at $v$. Set $b=\Pr(Y_v)/T$. Counting all insertions into states missing $v$ gives
$$
 s=T b+(T-1)D+T\epsilon,\qquad
 T b=1-TD-(T+1)\epsilon. \tag{2}
$$
At a core edge $vw$ put $u=s_w$, $q=q_{vw}$. Then
$$
 q\ge1/4,\quad T(u-q)\le q,\quad
 \epsilon\ge u-q,\quad b\ge(1+1/T)q-u. \tag{3}
$$
Inserting both vertices without changing any other bits has at most four preimages. In states containing $w$ but missing $v$, inserting $v$ allows all $T$ patterns. The resulting states are exactly the deletable ones containing both.

For an unmarked core vertex put $z=s-(T-1)D=1-\epsilon-TD$. This is the probability of being present with at least one present core neighbor. We have
$$
 q\le z\le 2q,\qquad dD\le L,\qquad TL\le\frac{d}{2^d-1}z . \tag{4}
$$
The first bound uses insertion of $w$. For the second, fix a neighbor $w$. In states where $v$ points to $w$, no other leaf points to $w$ and $w$ has no present pendant, delete $v,w$. The result is counted by $D$. Conversely insert $v,w$ without pendants into a state counted by $D$. The operations are inverse, since no other present vertex requires either of them for support. Sum over $w$.

For the last bound in (4), the total probability of singleton traces on the core neighbors with $v$ present is $TL$, counting all pendant patterns. For every nonempty neighbor trace its count is at least the mean of the singleton counts indexed by that trace, by inserting the other neighbors. Summing these means gives $(2^d-1)TL/d$ by symmetry.

On $Y_v$ let $v$ send a total of $\rho_v/T_v$ divided equally among the leaves pointing to it, where $\rho_v=(T_v+1)/2$. Let $a_v$ be the expected amount received. Then
$$
 \sum_v a_v=\sum_v \rho_v b_v,\qquad
 a\le L,\qquad 2a\le L+dD. \tag{5}
$$
A leaf sharing with others receives at most $1/2$. A sole leaf pointing to $w$ receives $1/2+1/(2T_w)$. The event of being the sole leaf does not depend on which of the $T_w$ pendant patterns is used at $w$. Thus the extra term averages to half the probability of the sole-leaf event with no pendant present at $w$. The deletion count above proves (5).

## 3. Entropy of the groups

Use bits. Put
$$
 \eta=\log_2(3/2),\quad k=3/2,\quad \lambda=\log_2(1+1/T),\quad R=T\lambda,
 \qquad C=h(1+3\eta\epsilon).
$$
Give each core vertex the score
$$
 F=\lambda-3h\eta\epsilon
 +\left(k-\frac1{d+1}\right)a
 -\left(k\rho-\frac{(\rho-R)_+}{2}\right)b
 -\frac{R}{d+1}D . \tag{6}
$$
We claim
$$
 \log_2 l\le\sum_{\rm core}(C+F). \tag{7}
$$

Read the groups in a uniformly random order independent of $S$. The chain rule costs at most $\log_2(T+1)=h+\lambda$ per group. If $v$ is unmarked and all its core neighbors have already been read and are absent, there are only $T$ options. This saves $\lambda$. The event has probability $TD/(d+1)$, including the $T-1$ nonempty patterns when $v$ is present.

If a leaf $i$ points to $v$ and $i$ and all its other core neighbors precede $v$, the previously read groups force $v$ to be present. Again this saves $\lambda_v$. The two savings cannot overlap. Given the state on $Y_v$, average the witness indicators over the leaves pointing to $v$. This average is at most the indicator of a forced presence, and its expectation over orders is the mean of $1/(d_i+1)$ over those leaves. Each term is at most $1/2$. Replacing $\lambda_v$ by $\rho_v/T_v$ in this lower bound on savings therefore costs at most $(\rho_v-R_v)_+ b_v/2$ in expectation. With this replacement the total is $\sum_i a_i/(d_i+1)$. Adding the cancelling transfers $k(a_v-\rho_v b_v)$ gives exactly (7).

### Two or more pendants

For $h\ge2$ we have $F\le0$. To see this write
$$
 P=T\epsilon,\qquad U=TD,\qquad B=Tb=1-U-(1+1/T)P,\qquad g=\rho+R/2.
$$
By (4), $U\le(1-P/T)/2^d$ for unmarked vertices. For marked vertices $U=a=0$. As $R<\rho$,
$$
 TF=R-3h\eta P-gB+\left(k-\frac1{d+1}\right)Ta-\frac{R}{d+1}U .
$$
The two subtracted terms $3h\eta P+gB$ are at least $c(1-U)$ with $c=\min(g,3h\eta/(1+1/T))$. Use $.584<\eta<.585$ and $R<1/\ln 2<1.45$.

* For $h\ge3$, $c\ge4.5$. If $d\ge2$, $U\le1/4$ and $Ta\le1$, which suffice. If $d=1$, (4) and (5) give $Ta\le(z+U)/2\le1/2$ and $U\le1/2$, which also suffice.
* For $h=2$, $R<1.29$ and $c>2.8$. For $d=2$ use $Ta\le2/3$, $U\le1/4$, and $1.29+7/9<2.8(3/4)$. For $d\ge3$ use $Ta\le3/7$ and $U\le1/8$.
* In either range marked vertices are immediate from $c>R$. For $h=2,d=1$ unmarked, use $Ta\le(1-P/4)/2$ and substitute $U=1-B-5P/4$ to get
$$
 TF\le R/2+1/2-\tfrac52 B-(6\eta+1/8-5R/8)P
 <1.145-\tfrac52(B+9P/8)<0 .
$$
Indeed $U\le(1-P/4)/2$ yields $B+9P/8\ge1/2$.

### Exactly one pendant

Here $T=2$, $\lambda=\eta$, and (2) gives
$$
 F=-(3/2-\eta)b+\frac{2\eta d}{d+1}D+
 \left(k-\frac1{d+1}\right)a .
$$
This is nonpositive at marked vertices. Otherwise $z=s-D=2(\epsilon+b)$ and $3z+4D=2(1+b)$. We use two cases, for any core neighbor $w$.

* If $d=1$, $z=q$, $\epsilon=u-q$ and $L=q/2$. Thus $q\ge2D$ and
$$
 F\le q/4+1.085D-.915b . \tag{8}
$$
* If $d\ge2$, $z\ge6D$ by (4), and $z-q\ge2D$ by inserting $v$ and a neighbor other than $w$ into states counted by $D$, with either pendant choice at $v$. We have
$$
 F\le z/3+9D/8-.915b . \tag{9}
$$

For (8) use $2a\le L+D$. At $d=2$, $L\le z/3$ and $2a\le L+2D$ give
$F+.915b\le7z/36+1.947D$, which implies (9) since $D\le z/6$. At $d\ge3$ use $D\le L/d$ and $a\le L$. Then
$$
 F+.915b\le\left(k+\frac{2\eta-1}{d+1}\right)L\le1.543L,\qquad
 L\le3z/14 .
$$
This also gives (9).

For use when **both** endpoints have a pendant, we record
$$
 F<.6(1-q). \tag{10}
$$
Indeed at $d=1$ the bound on $F+.6q+.915b$ is $.85z+1.085D$, and at $d=2$ it is $(7/36+.6)z+.747D$ using $q\le z-2D$. Both are less than $.6(1+b)$ by $3z+4D=2(1+b)$. At $d\ge3$ the mass of singleton traces at $w$ including both choices of the pendant at $v$ is at most $q/2^{d-1}$ by inserting any subset of the other neighbors. Hence $2L\le z-q+q/4$. Even $F+.915b\le(7/4)L$ gives $F+.6q+.915b\le7z/8<.6(1+b)$.

## 4. Entropy left after accounting for pendants

For each pendant $i$ of $v$,
$$
 H_i>1+3\eta\epsilon .
$$
In fact for every integer $K\ge1$,
$$
 \log_2 K\ge 1+6\eta(1/2-1/K). \tag{11}
$$
Use the line joining the values of $-\log_2 x$ at $1/3,1/2$ and convexity outside that interval. Apply this to the number of possible traces on $G_i$ given $W$ and the exterior. There is a unique full trace by stability, so the mean of $1/K$ is strictly less than $(1-\epsilon)/2$. The pendant generators are disjoint subsets of $G_v$, hence the chain rule gives $H_v\ge\sum_{i\text{ pendant at }v}H_i$. Write $H_v^*=H_v-C_v$, which is strictly positive also for $h=0$ by the single-generator bound.

For $h=1$ we need the stronger bound at a core edge $vw$
$$
 H_v^*\ge(6/5)(1-q). \tag{12}
$$
Fix a point in the intersection. In a fibre on $G_v$ given $W$ and the exterior, let $K$ be its size, $f$ the number of traces full on the pendant and $j$ the number missing the fixed point. There is a full trace, so $f\ge1$ and $j\le K-1$. If $j>0$, adjoining the pendant to a trace missing the point gives a second trace full on the pendant, distinct from the full trace of $G_v$. Thus $f\ge2$ in this case. We claim
$$
 \log_2 K\ge1+6\eta(1/2-f/K)+(6/5)j/K .
$$
For $j=0$ use (11). Otherwise substitute $f=2,j=K-1$ on the right and multiply through by $K$. The difference
$K\log_2 K-(11/5+3\eta)K+12\eta+6/5$
is convex, zero at six and positive at five and seven. These signs and the decimal log bounds in Section 3 are checked by integer powers in [check.py](check.py). This proves the inequality for integer $K$. Now $\mathbb E(f/K)<(1-\epsilon)/2$ and $\mathbb E(j/K)>1-q$, proving (12).

## 5. Packing

Give every core vertex weight $\gamma_v=\max(F_v,0)/H_v^*$ and every pendant at $v$ weight $1-\gamma_v$. We show that the core weights are strictly below one and their sums on core edges are strictly below one. It suffices to check vertices with $F>0$ and edges with both scores positive.

**No pendants at a vertex.** Here (6) reduces to the score in the [random order proof](../forced/README.md#2-forced-bits). Both types of local bound in [its Section 3](../forced/README.md#3-two-kinds-of-vertex) still apply. The leaf count is (5), the blocking identities follow from (2)–(3), and inserting a core neighbor with no pendants selected still gives all the leaf injections used there. In particular the multiplicity count for degree three and the weighted sum over neighbor traces in [the graph setup](../README.md#2-counting-on-the-graph) are unchanged. An unmarked vertex of core degree two has type 2. Every other vertex without pendants has type 3. The [single and edge comparisons](../forced/README.md#4-allocating-entropy) therefore prove the desired strict bounds for such a vertex and for any edge between two such vertices.

**One pendant at a vertex.** By (10) and (12) the weight is strictly below $1/2$. This also settles edges with a pendant at each end. Vertices with two or more pendants have weight zero.

**Mixed edge.** Let $v$ have one pendant, $w$ none. Use $H=H_v^*$ in this calculation, $K=H_w$, $F=F_v$, $G=F_w$, $E=D_w$, and let $t$ be the minimum omission probability on $G_w\setminus G_v$. Then $u/2\le t\le u$. At $w$ use type 2 or 3 with $s_w=u$, opposite mass $s_v=z+D$, and exterior minimum $t$. In type 2 we can strengthen $t\ge2(u-q)$ to $t\ge3(u-q)$ and $u-t\ge E$ to $u-t\ge2E$. Indeed, in the first insertion of $v$ at a present $w$ we get two choices of the pendant in addition to the original state. In the second, simultaneous insertion of $w,v$ from the states counted by $E$ gives both choices.

Put $V=H+1+1.755\epsilon\ge H_v$ and $P=(1-\epsilon)/2$. The omission minimum on $G_v\setminus G_w$ is at most $P$ by the pendant. The [single and joint bounds](../README.md#1-what-to-prove-for-one-component) give, with $\phi(a)=-a\log_2 a$,
$$
 \begin{aligned}
 V&\ge-\log_2 q,\qquad K\ge-\log_2\min(q,t),\\
 pV+(1-p)K&\ge-\log_2 q+\phi(p)(1-t)+\phi(1-p)(1-P)\qquad(0<p<1).
 \end{aligned}
$$

We prove by rational combinations that for $x\in[0,1]$
$$
 \left(\sqrt{xF}+\sqrt{(1-x)G}\right)^2<xH+(1-x)K . \tag{13}
$$
As in the random order proof, setting $x:(1-x)=F/H^2:G/K^2$ proves the weight sum is strictly below one.

The [certificate](bases.txt) gives the case at $v$ (1 for $d=1$, 2 for $d\ge2$), type at $w$, interval endpoints and Young parameter $\tau$ in hundredths, followed by two lists of row indices. On that interval use the affine upper bound $x(1+\tau)F+(1-x)(1+1/\tau)G$. At each endpoint [check.py](check.py) expresses the difference between $J=xH+(1-x)K$ and this affine upper bound as a nonnegative combination of the indicated rows plus a positive constant. The rows are (2)–(4), (8) or (9) and the accompanying relations, (12), the stated type bounds, $J\ge xH+(1-x)K$ and the single and joint bounds above. Use tangents at $.25,.30,\ldots,.70$ and $p$ among $.18,.25,.32,.40,.50,.60,.70$. The log bounds use the [same rational series](../forced/README.md#5-rational-proof-of-4) as before. The smallest of the 22 endpoint constants exceeds $.018$. Affine interpolation gives (13).

**Conclusion.** The total weighted entropy in (1) is at least
$$
 \sum_{\rm core}\big(\gamma_v H_v+(1-\gamma_v)C_v\big)
 =\sum_{\rm core}\big(C_v+\max(F_v,0)\big)\ge\log_2 l .
$$
If there is any pendant the first inequality is strict, by (11) and $\gamma_v<1$. Otherwise the strictly feasible core weights may be increased by a common factor greater than one, and $\log_2 l>0$. Either way (1) fails. This proves the theorem.

## Replay

From this directory use Python 3.10 or later with the standard library. The first command replays the 46 earlier comparisons for edges without pendants. The second checks the 22 mixed comparisons.

~~~sh
python3 -IB ../forced/check.py | diff -u ../forced/checked.txt -
python3 -IB check.py | diff -u checked.txt -
~~~
