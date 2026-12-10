## The ambiguous mass for a selected generator

Let the generators be a linear $k$-uniform hypergraph of point degree $d\ge2$. Thus two distinct generators meet in at most one point. Set $D=d-1$. Select each generator independently with probability $x\in(0,1)$ and order them independently and uniformly. Write $U$ for the selected union.

At a generator $e$, a bit is **ambiguous** if both values of its selection indicator can occur given the order, $U$ and all earlier indicators. For each point of $e$ the other $D$ incident generators form its star. The $k$ stars are disjoint. In each star record the pair $(l,r)$ of counts of future neighbors and earlier selected neighbors. Call the list of these counts $G$. Let $v=\sum r$.

**Lemma.** The function `a1(G,k,d,x)` bounds from above

$$
\Pr(e\text{ selected and ambiguous}\mid G).
$$

The argument permits any nonnegative integer cap on the number of mixed groups retained in the calculation. A cap of three suffices to retain them all at $k=4$.

**Proof.** We work conditional on $G$ and on $e$ being selected. We do not condition on the realized union or the complete earlier history in this calculation. Ambiguity itself is defined using that finer information.

A star with $(l,r)=(0,0)$ makes the selected bit unambiguous. Otherwise list the stars with $r=0$ in increasing order of $l$, breaking ties by a fixed ordering of the points independent of the neighbor identities. Write $s_1,\ldots,s_J$ for their future counts.

For $1\le j\le J$, consider the event on which

* every preceding listed star has at least one future selection,
* all $s_j$ candidates in the current star are unselected, and
* each such candidate has some point outside $e$ missing from $U$.

These events are disjoint. Each precludes ambiguity, since omitting $e$ would leave the current point uncovered unless a future candidate were added, and adding any candidate would enlarge the union.

### Exposing the preceding stars

Inspect the future positions of each preceding listed star in independent random order, stopping at the first selection. A star with $s$ future positions contributes probability $(1-x)^a x$ for $a$ failures followed by a selection, $0\le a<s$. The probabilities are used without normalization, so they include the requirement that the star succeed.

For the $`j`$ th term there are $m=v+j-1$ known positive indicators among the neighbors of $e$. Some stars contain a **mixed group** of known signs. An initially covered star contributes the pair $(p,z)=(r,D-l-r)$ if both entries are positive. Each successfully inspected star contributes $(1,D-s+a)$ when the second entry is positive.

Given the counts, the positions of the known signs are exchangeable within each star and independently permutable between stars. This follows from invariance of the random order and independent selection under separate relabelings of the stars. The extra inspection order is independent and has the same invariance. Consequently, conditional on the identities of the $p+z$ known positions in a mixed group, its positive positions are a uniform $p$-subset. These assignments are independent across groups. All unexposed selection bits remain independent Bernoulli variables. This counting argument averages over the orders and signs within each local state.

Choose a sublist $\mathcal B$ of mixed groups using only the counts. The code takes the first groups in lexicographic order up to the cap, breaking ties independently of sign identities. Expose the other known signs fully. At most $k-1$ stars can supply mixed groups when testing the current star.

### Bounding the mean coverage probability

Condition also on all current candidates being unselected. This costs $(1-x)^{s_j}$. For a fixed candidate $f$, let $c_f$ be the probability that all points of $f\setminus e$ are in $U$, after fixing the signs in the retained groups and before exposing the remaining independent selections. Put

$$
b=1-(1-x)^D,\qquad c=b^{\max(0,k-1-m)}.
$$

Each of the $m$ known positive neighbors meets $f$ in at most one point. Moreover, the other generators incident to distinct exterior points of $f$ are disjoint as collections of generators, by linearity. Each exterior point without a forced positive therefore has coverage probability at most $b$, independently over these points. This gives $c_f\le c$ for every assignment of the retained signs.

For a second bound, average over their assignments. The known positives outside the retained groups number $m-\sum_{(p,z)\in\mathcal B}p$. Choose

$$
h=\max\left(0,k-1-m+\sum_{(p,z)\in\mathcal B}p\right)
$$

exterior points free of those positives. This choice can be made before revealing signs in the retained groups. Covering these $h$ points is necessary for covering all the exterior points.

Label the groups by $i$, with counts $(p_i,z_i)$. For each chosen point $y$, let $T_y$ record which retained groups have a known position meeting $y$. Two members of the same group meet at their common point on $e$, so at most one can meet $y$. Each member meets $f$ at most once. Hence

```math
|T_y|\le D,\qquad \#\{y:i\in T_y\}\le p_i+z_i.
```

For an upper bound on coverage, replace unretained known zeros at these points by fresh independent Bernoulli variables. The $D-|T_y|$ remaining positions per point are now independent trials, disjoint across points. For any subset $S$ of the $h$ points write $`n_i(S)=\#\{y\in S:i\in T_y\}`$. The chance that $S$ is entirely uncovered in this enlarged model is

$$
(1-x)^{D|S|-\sum_i n_i(S)}
\prod_i \frac{\binom{p_i+z_i-n_i(S)}{p_i}}
                   {\binom{p_i+z_i}{p_i}} .
$$

By inclusion–exclusion, summing these expressions with signs $(-1)^{|S|}$ gives the probability that all $h$ points are covered. Maximize over all multisets of $h$ masks $T_y$ satisfying the two displayed restrictions. Their order is immaterial. The maximum is an upper bound on $\mathbb E c_f$ for every candidate, even if some enumerated patterns are unrealizable. Write $\bar c$ for the smaller of this maximum and $c$. For no retained groups we may use $\bar c=c$.

### Combining the candidates

Once the retained signs are fixed, the events that candidates have missing exterior points are decreasing events of the remaining independent trials. Harris’s inequality bounds their intersection probability from below by $\prod_f(1-c_f)$. For two decreasing functions this follows by conditioning on one bit at a time, since their conditional means are ordered the same way, and then by induction. Iterate for intersections. To average this bound we need no independence between the $c_f$. Since each $c_f\le c$, expand the product using $1-c_f=(1-c)+(c-c_f)$ and keep the constant and linear terms. For $s=s_j$ this yields

$$
\mathbb E\prod_f(1-c_f)
\ \ge\ (1-c)^s+s(1-c)^{s-1}(c-\bar c).
$$

We can also use the union bound $1-s\bar c$ for the same conditional probability. The implementation takes the larger of the two estimates.

Use $0^0=1$ in this polynomial expression. Multiply by $(1-x)^s$ and the preceding inspection probabilities and sum over inspection outcomes and over $j$. The result is a lower bound $L$ on the probability of the disjoint events conditional on $G$ and selection of $e$. The desired one-mass is at most $x(1-L)$. This is the value returned by `a1`. $\square$

In particular, at $d=3$ each mixed group consists of one positive and one negative. The enumeration uses at most three such pairs when $k=4$. Retaining the individual star counts in $G$ is important because the same total number of previous selections can give different numbers of mixed pairs.
