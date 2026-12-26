# Entrywise powers of meet matrices and roots of uniform unions

[Paper](main.pdf) · [Source](main.tex) · [Source bundle](source.zip) · [Exact checks](check.py) · [Output](checked.txt) · [Ongoing research](../../ongoing.md)

Research draft for independent review, 26 December 2026. The results concern a structural hypothesis on a family or one of its large restrictions. Frankl’s conjecture remains open.

## Main results

Include the empty set. Suppose the nonempty union-irreducible generators are pairwise incomparable. If three independent draws from the same law on the family have a uniform union, then every generator has a private point. The family is Boolean in its inclusion order. This holds with any fixed number of draws at least three. Two draws allow non-Boolean examples with six and seven members.

More generally, for a finite atomistic lattice, let $K(x,y)$ count common lower bounds. Positive semidefiniteness after raising every entry to a single power $0<t<\tau$ forces Boolean structure. The sharp endpoint $\tau$ is the unique positive solution of

$$2\cdot4^\tau-2^\tau=7^\tau,\qquad 1/3<\tau<7/20.$$

For the entrywise square root, every minimal non-Boolean principal ideal has six or seven elements. For $t=\tau$ only the seven-element possibility remains.

If the restriction to some ground retains at least half the members and has the three-draw property with incomparable generators, the original family has an abundant point whenever its union is nonempty. A second criterion allows arbitrary generators, provided uniform unions are possible for unbounded numbers of independent identically distributed inputs. The proof uses the [stable-family entropy bound](../union-products/transfer.md) and [weights for restrictions](../union-products/ideals.md).

## Verification

From this directory, with Python 3.10 or later and a standard TeX installation, run

```sh
python3 -IBS check.py | diff -u checked.txt -
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The checker uses rational enclosures for roots. It tests the numerical inequalities, enumerates all eligible downsets on three and four atoms, and inverts the cumulative probabilities for both examples. The proof for arbitrarily many atoms uses an edge count and a strict concavity estimate. The example calculations and a clean build from the bundle passed. The proof and software were prepared with AI assistance.
