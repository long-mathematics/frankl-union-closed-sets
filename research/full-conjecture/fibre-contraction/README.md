# Stability of fibre contraction under additions

26 December 2026 · Research draft · [Paper](main.pdf) · [LaTeX](main.tex) · [Audit and priority](audit.md)

**Frankl's conjecture remains open.** The main result concerns a family with at least one point below half. The maximum frequency may be above half.

Reveal a set of coordinates of a uniform row. Compare the expected log size of its fibre with the expected log size of the fibre over the union of $s$ independent traces. Divide the drop by the original conditional entropy, take the infimum over $s\ge2$, then maximize over projections with positive conditional entropy. Call the result $\Gamma$.

For a fixed union-closed family $F$ having a point of frequency in $(0,1/2)$, take its $k$-fold Cartesian power. Allow at most $e^{-a}|F|^k$ extra sets on the same ground, preserving union closure. For sufficiently large $k$ and $a$ the smallest possible $\Gamma$ is

$$
\Theta_F\!\left(\min\{1,a/k\}\right).
$$

The lower bound tests copies of one point against arbitrary additions. The upper bound uses one product of upper Hamming balls. A chain rule allocation makes it work for all projections, including ones with small residual entropy.

If a family below a prescribed cap exists, extensions can remain below that cap while their best proportional drop tends to zero. The existence of such a starting family below half is precisely the open issue. These extensions do not preserve minimality.

## A distinction for the next proof attempt

The union of input fibres can produce only some members of the target fibre. Section 5 shows that the actual unions can still give a proportional drop even after the target-fibre guarantee tends to zero. Section 6 starts with the three-set chain and gives a finite separation on 8,192 points.

| Quantity | Verified bound |
| --- | --- |
| Full target fibres, best projection after taking the infimum over union orders | Below 0.04 |
| Attainable unions, one fixed projection at every order | Above 0.22 |

Section 7 gives a sufficient condition using bounded orders, based on the earlier [universal order law](../../../tensor/amplification/descent/orders/). The remaining task is to prove a bound for arbitrary near-extremal families. The examples make the distinction between the two counts relevant. They do not establish that the actual-join approach succeeds in general.

## Reproduction

Use Python 3.10 or later and a standard LaTeX installation. Run these commands here.

```sh
python3 -IBS check.py | diff -u checked.txt -
python3 -IBS chain.py | diff -u chain.txt -
pdflatex -halt-on-error main.tex
pdflatex -halt-on-error main.tex
```

[Small exact checks](check.py) · [Output](checked.txt) · [Chain certificate](chain.py) · [Output](chain.txt)

The checks use integers and rational arithmetic. They test the ingredients of the mathematical proof. Neither script exhausts the unbounded theorem. No external referee has reviewed the draft.
