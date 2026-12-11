# Counting supersets and the cost of many columns

Research draft for review · 11 December 2026 · [Height cutoff](cutoff.md) · [Independent additions](extensions.md)

These estimates apply in every dimension. They count supersets directly and estimate the length of chains. They do not require bounds on the number of independent additions.

## A projection bound

Let $X$ have any distribution on a finite union-closed family $\mathcal F$ with $m$ members and nonempty union. Let $H$ be its entropy in nats. Put $f(A)=|\{B\in\mathcal F:A\subseteq B\}|$. In a fixed order of the points write $e_i$ for the conditional entropy of bit $i$ of $X$ given all preceding bits. For every member $A$,
$$
\ln f(A)\ge H(X\setminus A)\ge\sum_{i\notin A}e_i .
$$
Indeed the projection off $A$ is in bijection with the upper interval of $A$ by adjoining $A$, and knowing only the earlier retained bits cannot reduce the entropy of a retained bit below $e_i$. Consequently for **any** random member $Y$ with largest marginal $p_Y$,
$$
\mathbb E\ln f(Y)\ \ge\ (1-p_Y)H.
$$
This requires no joint law of $X,Y$. Use the uniform law on the whole family for $X$. In particular, for a strict counterexample the geometric mean of $f$ is greater than $\sqrt m$. Thus there are more than $m^{3/2}$ ordered pairs $(A,B)$ with $A\subseteq B$, counting equalities. The exponent here improves the counting consequence of the [cube theorem](extensions.md) without giving a cube in each interval.

## An estimate with the number of columns

Identify equal columns and discard unused points. Write $n$ for the number of remaining points. In a strict counterexample every point is absent somewhere. The top and the $n$ unions $M_i$ of members omitting point $i$ are distinct. In fact $j$ is absent from $M_i$ exactly when the incidence support of $j$ lies inside that of $i$. Each point with maximal support consequently occurs in exactly $n$ of these $n+1$ members. Every other point is dominated in incidence by some such point.

On the remaining $N=m-n-1$ rows the uniform law $Y$ has
$$
N\ge n,\qquad p_Y\le\frac{N-n}{2N}.
$$
The first inequality follows from the degree of a maximal point and the cap $(m-1)/2$, and the second from subtracting $n$ occurrences at each maximal point. These residual rows need not be union-closed. By the projection bound and the arithmetic-geometric mean inequality, the number of comparable ordered pairs starting **on residual rows** is at least
$$
\boxed{\quad N\,m^{(1+n/N)/2}.\quad}
$$
For $m\le6n+1$ this is at least $Nm^{3/5}$, hence at least $m^{8/5}/3$ since $N\ge m/3$.

## Chain length

Write $\bar r_Y$ for the mean maximum number of strict steps above a residual row in the **original** family. Apply the [one-class inequality](cutoff.md#2-two-independent-inputs) to $Y$ with $H=\ln N$. It gives
$$
(1+n/N)(\ln N-\bar r_Y/2)\le \ln m,
\qquad
\boxed{\quad\bar r_Y\ge \frac{2n}{m-1}\ln m-2\ln(m/N).\quad}
$$
If the left factor's parenthesis is negative the first inequality holds automatically. For $m\le6n+1$, for example, the lower bound is at least $(\ln m)/3-2\ln3$.

More generally suppose $\bar r$ is the mean over **all** starting members and $\bar r=o(\ln m)$ along a sequence of strict failures. Then $\bar r_Y\le m\bar r/N\le3\bar r$, so $n/m\to0$ and $N/m\to1$. Since $\ln(m/N)\le(n+1)/N$, the correction is $o((n/m)\ln m)$. It follows that
$$
\liminf\frac{m\bar r}{n\ln m}\ge2.
$$
The same conclusion holds with height in place of $\bar r$ if height is $o(\ln m)$. The separate [cutoff theorem](cutoff.md) rules out bounded mean chain length in any such growing sequence.

[Small exact check](check_supersets.py) · [Output](superset_checks.txt). The proof and checks were prepared with AI assistance and require independent review.
