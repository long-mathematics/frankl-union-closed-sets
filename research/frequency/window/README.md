# The cost of integer multiplicities near half frequency

[Six-page draft](main.pdf) · [TeX](main.tex) · [Source bundle](source.zip) · [Finite checks](check.py) · [Output](checked.txt)

For a uniformly chosen member of an $m$-row union-closed family, reveal every point of frequency at most $1/2-\delta$. Let $B_m$ be the least possible entropy left in nats and set $s=2\delta^2\ln(m)/\ln 2$.

Theorem 1 gives a partial answer to the exact-size question in [Ganz, §9](https://hexagonmath.org/pdf/2612.07043v1#page=12).

* **Assuming Frankl**, $B_m=s+\ln s+1+o(1)$ when $s\to\infty$ and $\delta s\to0$. A family attaining this estimate has $(1+o(1))m/s$ distinct revealed traces.
* With $s>0$ fixed, **assuming Frankl**, both limits inferior and superior exceed $s$. As $s$ grows, both have the same logarithmic correction as above. As $s\downarrow0$, both are asymptotic to $2(\ln 2)\sqrt{2s/\ln(1/s)}$. Their equality at an arbitrary fixed positive $s$ remains open.
* **If Frankl fails**, the minimum is eventually zero for every sequence of caps approaching half.

Theorem 2 applies with any universal frequency guarantee. It keeps track of one compulsory copy of each distinct trace in the marking argument. The upper constructions in Section 4 are unconditional. They allow every sufficiently large integer size by requiring at least one of several disjoint blocks in a cube to be full.

## Verification

The proofs are analytic. The following optional checks use the Python standard library.

```sh
python3 -IBS check.py | diff -u checked.txt -
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The program visits all 113 union-closed families with at least two rows on three labeled points and 211,952 assignments of weights from one through four. It checks the mixture bounds and the integral numerically for the 7,422 assignments below half. It also checks exact counts and boundary identities for three block constructions. Quadrature and floating-point tests are consistency checks. Independent mathematical review is pending.
