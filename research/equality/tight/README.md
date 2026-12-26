# Tight union-closed families and odd counterexamples

[Manuscript (PDF)](main.pdf) · [LaTeX](main.tex) · [Local checks](check.py) · [Output](checked.txt) · [Equality theorem](../) · [Research log](../../ongoing.md)

Under review at Hexagon. [Submitted source ZIP](source.zip)

The new quantitative argument awaits independent review.

## The question and answer

[Van der Hout and Roos, pp. 16–17](https://pure.tudelft.nl/ws/portalfiles/portal/282508754/JANO2026-1-2.pdf#page=6) asked after Proposition 6.2 whether their Conjectures 6.1–6.3 are each equivalent to Frankl's conjecture. **Yes.** They consider finite union-closed families containing the empty set with nonempty union, distinct nonzero incidence columns and all point frequencies at most half. In order, the assertions say that every such family is a power set, is closed under complements, or has all frequencies exactly half.

They proved the implications in that order and on to even cardinality, which they proved equivalent to Frankl. [Theorem 1 of the equality paper](https://hexagonmath.org/pdf/2612.06645v1) closes the chain because Frankl on all finite grounds implies the power-set conclusion. This settles the equivalence question. All three underlying conjectures remain open along with Frankl.

## The quantitative result

Theorem 2 gives a direct reduction. A separating tight family other than a power set with $m$ rows and $n$ used points would yield an odd strict counterexample on $O(nm\log^2 m)$ points. The construction also works when the original family omits the empty set. Corollary 5 constructs a compact description in deterministic quasipolynomial time, allowing one extra point. The expanded family can be very large.

The construction pairs rows and columns in an array of fibres, then uses independent orientations of alternating squares. The main counting step groups unions by their traces. Near half, unions of many rows miss each bit in very few positions. For a rare point, the small size of its fibre offsets the number of possible traces of a given weight.

## A second equivalence

[Section 6](main.pdf#page=6) reverses the first implication of [Kabela, Polák and Teska, Proposition 7](https://arxiv.org/abs/2212.09279v2) for assertions over all finite grounds. Here the empty set is absent and exactly one point has frequency **strictly above** half. Their Conjecture 2 makes that point universal and implies Frankl. In a separating instance, removing it preserves every other frequency. The equality theorem makes the residual family a power set, giving their Conjecture 3. This proves equivalence only. The bounded-ground reverse in Proposition 10 and the truth of either conjecture are outside the argument.

The repetition count in this revision uses a base-two ceiling, so bit lengths suffice in the construction. The extra factor only strengthens the estimates on the number of added rows. The quantitative argument still awaits independent review.

## Verification

Run the following from this directory with Python 3.10 or newer and a standard TeX installation.

~~~sh
python3 check.py | diff -u checked.txt -
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The checker enumerates the local orientation probabilities, compares exact products for every nonempty subset of rows in eight small arrays and tests sufficient integer inequalities for sampled parameters. The small arrays use one empty square per row pair instead of seven. They test identities, without requiring the concentration bounds to hold at small sizes. The general probability estimates, counting argument and algorithm require mathematical review. The checker does not implement the full construction or formally verify the theorem.
