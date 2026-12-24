# A free seven among any fourteen points

Research lemma for independent review, 23 December 2026.

Let $\mathcal F$ be a union-closed family of at most 642 distinct sets in which every point occurs in strictly fewer than half the members. **Every fourteen points contain a seven-set with no nonempty member of $\mathcal F$ inside it.** This lemma is separate from the [17-column calculation](README.md), which uses only a free six.

Fix fourteen points $V$ and let $n_j$ count the $j$-sets of $\mathcal F$ contained in $V$. Every absent nine-set contains a free six by the [eight-point free-five result](../README.md#finding-five-points). Indeed, some point is missing from all members inside the nine-set, by union closure. Adjoin it to a free five in the remaining eight points.

Suppose $V$ has no free seven. For any absent subset $U$ of $V$ with at least ten points, choose $x\in U$ missing from all members inside $U$. Every nine-set in $U\setminus\{x\}$ is present. Otherwise take a free six within it and adjoin $x$ to obtain a free seven. By closure all larger subsets of $U\setminus\{x\}$ are present too.

Each absent eleven-set therefore contains at least ten present nine-sets and at least one present ten-set. A given nine-set lies in ten eleven-sets, and a given ten-set in four. Similarly each absent twelve-set contains at least 55 present nine-sets, each of which lies in ten twelve-sets. Hence
$$
 n_9\ge364-n_{11},\qquad 4n_{10}\ge364-n_{11},\qquad
 10n_9\ge55(91-n_{12}).
$$
The incidence count on $V$ is at least
$$
\begin{aligned}
 9n_9+10n_{10}+11n_{11}+12n_{12}
 &\ge (9-24/11)n_9 +10n_{10}+11n_{11}+1092\\
 &\ge (9-24/11+5/2)(364-n_{11})+11n_{11}+1092\\
 &\ge 49322/11 > 4480.
\end{aligned}
$$
Yet each point occurs at most 320 times, giving at most $14\cdot320=4480$ incidences.
