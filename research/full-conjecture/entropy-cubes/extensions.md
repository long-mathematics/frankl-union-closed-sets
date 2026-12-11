# Independent additions above a typical member

Research draft for review · 11 December 2026 · [Finite entropy inequality](README.md) · [Height and sparsity](asymptotic.md)

**Update.** The [chain and partition proof](cutoff.md) gives a finite size cutoff at every fixed height. A [projection argument](supersets.md) strengthens the count of comparable pairs.

The cube argument actually controls an **average over starting rows**. A small number of long chains cannot by themselves account for the entropy lower bound.

Let $\mathcal F$ be finite and union-closed, with nonempty union and $m$ members. Fix any generating list $\mathcal G$ of members. At a member $A$ let $d(A)$ be the largest number of distinct points $i_1,\ldots,i_d$ outside $A$ admitting generators $G_1,\ldots,G_d$ such that
$$
G_j\cap\{i_1,\ldots,i_d\}=\{i_j\}.
$$
Equivalently this is the largest induced matching in the incidence graph between generators and points outside $A$. The generators need not be disjoint. Let $r(A)$ count strict steps in a longest chain starting at $A$ and $f(A)$ count all members containing $A$.

This parameter is intrinsic. It equals the maximum size of a set of points outside $A$ on which the members containing $A$ realize every trace. Indeed, using any subset of the displayed generators together with $A$ realizes its prescribed trace. In the reverse direction, express a member giving a singleton trace as a union of generators. One of those generators must supply the point, and that generator misses all other selected points. The same construction gives an embedded Boolean cube with bottom **exactly** $A$. Thus
$$
d(A)\le r(A),\qquad f(A)\ge2^{d(A)} .
$$

## An average bound

Let $X$ have any law on $\mathcal F$ with element marginals at most $p<1/2$. With the [parameters of the finite cube inequality](README.md#proof) one has
$$
\boxed{\displaystyle
\mathbb E\,d(X)\ \ge\ \frac{a(gH-\Delta)}{(g+b)h(p)}.}
$$
Here $H$ is the entropy in nats, $\Delta=\ln m-H$, and $0<p<1/2$.

In that proof the surviving projection $V$ has $v$ points. For each realized input $A$, mark every $i\in V\setminus A$ for which the projection of $A$ with just $i$ added also occurs in the projected input support. For each such $i$, choose a member lifting the new projection. It contains $i$ and misses all the other marked points. Extract a generator covering $i$ from its representation. Thus the number of marks is at most $d(A)$, even if the input law is nonuniform and has zeros. Its expectation is $\sum_{i\in V}a_i\ge av$. Inequality (1) of the finite proof now gives the claim, including when $V$ is empty.

Write $c(p)=ag/((g+b)h(p))$. Under the uniform law $\mathbb E\,d(X)\ge c(p)\ln m$. Two consequences are
$$
|\{(A,B)\in\mathcal F^2:A\subseteq B\}|
  \ge m^{1+c(p)\ln 2},\qquad
\Pr\left(d(X)\ge\tfrac12 c(p)\ln m\right)
  \ge\frac{c(p)\ln 2}{2-c(p)\ln 2}.
$$
The first follows by Jensen applied to $2^{d(X)}$. The second follows by bounding $d(X)$ by $\log_2m$ on the indicated event and by the threshold elsewhere.

For example, along any sequence of separating counterexamples with $m\le6n+1$ the [residual-law calculation](README.md#numerical-choices) gives $\mathbb E\,d(X)\ge .0195\ln m-O(1)$ for $X$ uniform outside the top and the $n$ maximal omission members. There are $\Omega(m)$ such starts. Jensen gives $\Omega(m^{1+.0195\ln 2})$ comparable ordered pairs in the original family, even if its maximum frequency approaches half.

## Strengthening the height restriction

Let $\bar d=m^{-1}\sum_{A\in\mathcal F}d(A)$, and put $R_d=\ln m/(1+\bar d)$. Because $d(A)\le r(A)\le h$ for nonempty height $h$, we have $R_d\ge \ln m/(1+h)$. For sequences with $R_d\to\infty$ the following bounds hold, writing $p$ for the maximum uniform frequency and $n$ for the number of distinct nonzero columns.
$$
\limsup(1-2p)\log_2 R_d\le1,\qquad
\liminf\frac{m}{n\log_2 R_d}\ge1
\quad\text{in the second inequality for strict counterexamples.}
$$

For the first statement repeat the [asymptotic proof](asymptotic.md#proof) with $\mathbb E d(X)$ in place of height, using the boxed bound. This also works for a law of entropy $\ln m-O(1)$ if $\bar d$ in the definition of $R_d$ is taken under that law. For the second statement, identifying twin columns preserves $d(A)$, since a shattered set can contain at most one point of each twin class and those points can be replaced by representatives. The residual law there has $\mathbb E d(X)\le(m/N)\bar d\le3\bar d$ and entropy $\ln m-O(1)$. Its corresponding ratio is at least $R_d/3$. Applying the first statement to that law and using $1-2p_E\ge n/N$ proves the second. These conclusions allow large maximum height if the mean number of independent additions remains small.

The bounds do not rule out many available independent additions. A remaining question is whether their interactions with projected multiplicities force a smaller counterexample or a point of frequency at least half. This note uses only the finite cube proof and its elementary asymptotic estimates. It is independent of the conditional frequency calculation.

## Finite check

Run `python3 -IB check_extensions.py` in this directory. The [checker](check_extensions.py) compares the two definitions at every starting row of every union-closed family with full union on one to four labelled points, allowing the empty member to be present or absent. It also checks all projections at each start. The [log](extension_checks.txt) records 563,390 such tests. These are checks of the combinatorial correspondence. They do not certify the entropy estimates or asymptotic deductions.
