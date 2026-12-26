# How many principal ideals must fail union closure when every point is rare?

[Paper](main.pdf) · [Source](main.tex) · [Bundle](source.zip) · [Checks](check.py) · [Output](checked.txt) · [Ongoing research](../../ongoing.md)

Research draft for independent review, 26 December 2026. This studies a relaxation of union closure. The global frequency bound for union-closed families is unchanged.

## Results

Let each of the $m$ sets have a distinct witness, a set of points it avoids. Require each row to be the greatest row avoiding its witness and the witnesses to form a downset. Every union-closed family containing the empty set admits such witnesses. Call a row bad if the rows it contains fail to form a union-closed family.

* At point frequencies at most $p$, the smallest asymptotic exponent of the number of bad rows is $1-p+O(p^2)$ as $p$ tends to zero.
* If the ground size grows more slowly than every fixed positive power of $m$, the exponent is exactly $1-p$ for $0<p<(3-\sqrt5)/2$. The same result holds when the incidence columns carrying nearly all witness entropy have subpolynomial covering numbers at each fixed positive radius. The lower bound uses a sampled list of union partners and an information inequality for dependent random sets.
* For any fixed $0<\alpha<p<(3-\sqrt5)/2$ there are examples with equal frequencies below $p$, containing all complements of sets of size at most $c\log m$, with at most $m^{1-\alpha}$ bad rows. In the complementary poset at most a fraction $m^{-2\alpha}$ of ordered pairs lack a join. Missing row unions correspond to missing **meets** there.

The construction shows how almost every row can multiply correctly by every absence indicator and still leave every point rare. The improved lower bounds use a version of the [prescribed union density argument](../../frequency/union-density/) for a reading order chosen from a short description of one input. Lemma 6 gives a sharp coefficient for independent inputs and an error controlled by mutual information for dependent inputs.

## Verification

From this directory or a clean extraction of the source bundle, run

```sh
python3 -IBS check.py | diff -u checked.txt -
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The standard-library checker tests four small examples by enumeration, trees of conditioned prefixes by integer products, and three large examples by exact inclusion-exclusion. It also tests the information inequalities numerically on four-entry tables and joint distributions on three bits. The asymptotic bounds and information inequalities are proved analytically in the paper. The clean build and replay passed. The proof and software were prepared with AI assistance.
