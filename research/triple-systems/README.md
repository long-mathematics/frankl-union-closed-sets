# Frankl-complete triple systems and sharp marked frequencies

Christopher D. Long, 23 December 2026. Hexagon [2612.06648v1](https://hexagonmath.org/2612.06648v1) · [PDF](main.pdf) · [LaTeX](main.tex) · [Source ZIP](source.zip) · [Certificates and checkers](anc/)

Prescribe a nonempty collection of distinct triples and mark the points in their union. Among all finite union-closed families containing those triples, how small can the largest frequency on a marked point be? Exterior points are unrestricted.

The infimum is one half if the collection contains any of the 17 minimal systems in Table 2. Otherwise each connected component is one of the seven paths in Table 1. The infimum is the largest of the component values below. Every finite extension strictly exceeds it in this second case.

| Number of triples | Consecutive intersections of size one | One end intersection of size two, all others of size one |
| --- | --- | --- |
| 1 | 4/9 | — |
| 2 | 23/47 | 27/55 |
| 3 | 233/469 | 278/559 |
| 4 | 1093/2189 | 2171/4345 |

Nonconsecutive triples in a path are disjoint. The classification also proves that Morris's restricted weight test suffices for the existence of weights when the generators are triples. [Pulaj, Question 2 and Corollary 6](https://arxiv.org/pdf/1702.05947v2#page=17) deals with the general question and its counterexample. [Pulaj, Corollary 12](https://arxiv.org/pdf/1903.02317#page=12) already establishes the numerical triple threshold.

## Provenance and verification

This paper draws on the [10 December draft and computations](https://github.com/long-mathematics/frankl-union-closed-sets/tree/7381face934821bdc91e30b02c3438340f2e8a03/entropy/finite/fifteen/triples). Section 1 credits prior work on one and two triples and related classifications. In particular, [Project Zeta](https://github.com/ZetaAstra/frankl-strict-abundance/blob/65ada481c3351872d7a559f8f915c4f0e7156082/sections/overlap.tex) gives both two-triple values. The paper includes an AI disclosure.

Build with `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`. Run the following here or inside the extracted ZIP with Python 3.10 or later, standard library only, with assertions enabled.

```sh
cd anc
python3 -B verify.py
python3 -B check_expanded.py
python3 -B verify_sharp.py
python3 -B check_sharp_expanded.py
python3 -B sharp_upper.py
```

All five passed on the extracted bundle. They check the integer certificates, 471 one-triple extensions, minimality, strict lower bounds and matching limiting constructions. The reduction to these finite checks and the product argument are written proofs.
