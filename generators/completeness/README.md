# Frankl-completeness of linear set systems

[Published preprint (Hexagon 2612.01186v1)](https://hexagonmath.org/2612.01186v1) · [Repository PDF](linear-frankl-completeness.pdf) · [LaTeX](linear-frankl-completeness.tex) · [Mathematical and literature audit](publication-audit.md)

Frankl-completeness (FC) means that **every** union-closed extension of the specified sets, possibly on a larger ground set, has an element of their original support in at least half its members. This is stronger than the half-frequency conclusion for the family of distinct unions alone.

## Main results

Let $S$ be the union of a finite nonempty linear system $\mathcal G$ of nonempty generators (distinct generators meet in at most one point). A singleton immediately implies FC. Otherwise, the system is FC if and only if there are nonnegative point weights of sum one satisfying, for every $v\in S$,

$$
w_v\le T_v(w):=\sum_{e\ni v}\min_{\varnothing\ne A\subseteq e\setminus\{v\}}\frac{\sum_{j\in A}w_j}{2^{|A|}-1}.
$$

The test has a linear programming formulation with $O(\sum_e |e|^3)$ variables and constraints and polynomial bit complexity. The necessity proof constructs explicit union-closed extensions; the sufficiency proof balances blocked additions against nonremovable points.

For a linear $k$-uniform system, $k\ge2$, average point degree at least $(2^{k-1}-1)/(k-1)$ suffices. For regular systems this is exact. The fractional sufficient condition also covers non-linear systems: for generators of size at least two, if nonnegative edge weights $c_e$ satisfy $\sum_{e\supseteq\{i,j\}}c_e\le1$ for each distinct pair and

$$
\sum_e c_e\frac{|e|(|e|-1)}{2^{|e|-1}-1}\ge |S|,
$$

then the system is FC.

A linear triple system is non-FC exactly when each connected component of its intersection graph is a path on at most four vertices. Its sharp extremal count on at most $n\ge3$ points is $\lfloor4n/9\rfloor$. The [companion paper](../../entropy/finite/fifteen/triples/README.md) gives the classification for arbitrary triple intersections and sharp marked frequencies; the unrestricted extremal count is due to Pulaj.

### Distinct unions versus extensions

The vertex stars of $K_5$, viewed as five generators on its ten edges, form a linear 4-uniform system of degree two. Each point is in 19 of its 27 distinct unions, but the FC threshold is three. The explicit 7,371-member union-closed extension in the paper has only 3,663 occurrences of each original point. The new points are abundant, so this is not a counterexample to Frankl's conjecture.

## Reproduction

Build the manuscript by running the first command twice. Run the second command to check the three exhibited linear weights, the four-triple obstruction, the radical estimates and every ordered union in the 7,371-member example.

```sh
pdflatex -interaction=nonstopmode -halt-on-error linear-frankl-completeness.tex
python3 -B verify.py --all-pairs
```

The checker uses Python 3.10 or later and the standard library. Its [expected output](verification.txt) includes 54,331,641 ordered unions. For the four-triple obstruction it takes the specified whole-petal extensions in the listed integer multiplicities and obtains a strictly negative balance at each of the nine points. Section 1 explains how to combine these counts into a single union-closed extension. The general theorems are proved in the manuscript.

## Iterating the capacity map

The [feedback note](../../research/feedback/feedback/README.md) proves that normalized iteration of the local capacity map raises the minimum coordinate ratio and lowers the maximum ratio. Starting with uniform weights, exact rational iteration certifies non-completeness of the four-triple path after five updates and completeness of the five-triple path after six. For arbitrary generator intersections, local allocation programs give the same monotonicity and a sufficient completeness criterion. General convergence remains open.

Run the independent example verifier from the repository root.

```sh
python3 -B research/feedback/feedback/verify.py
```
