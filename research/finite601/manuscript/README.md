# A computer-assisted lower bound of 601 sets for a counterexample to Frankl's conjecture

Christopher D. Long · Revised 23 December 2026 · CC BY 4.0

[Hexagon v9](https://hexagonmath.org/2612.01184v9) · [Paper](frankl601.pdf) · [LaTeX source](main.tex) · [Proof and verification files](https://github.com/long-mathematics/frankl-union-closed-sets/tree/5bacb24ef68849495be2122952ee679bb4f17bf5/research/finite601) · [Previous version on Hexagon](https://hexagonmath.org/2612.01184v8)

This revision raises the lower bound from 521 to 601 distinct members, counting the empty set when present. Every counterexample has at least three distinct nonzero incidence columns of degree at least 300. The proof is computer-assisted and awaits independent review. See the [separate fifteen-point calculation](../../fifteen/README.md) for subsequent work.

## Changes since version 8

Sections 2–8 retain the argument through 520 members. Sections 9–10 extend the entropy estimates to longer blocks of coordinates and use the boundaries of families of sets in a cube to count unpaired omissions. Section 11 proves that a twelve-set containing no free seven-set contains at least 189 nonempty members. Section 12 uses this count when seven suitable final coordinates cannot be found. Section 13 gives the coverage table and replay order. The last calculation treats all five odd sizes from 591 through 599 on fifteen points together.

## Build and verification

Run the following command in this directory to build the 26-page paper.

~~~sh
latexmk -pdf -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
~~~

The manuscript is self-contained as a LaTeX source bundle. For the numerical evidence, follow Sections 8.1 and 13.1 and the [verification instructions](../README.md#verification), including the prerequisite checks. The fourteen-point result is a separate input.

The text was primarily AI-generated using OpenAI Codex. The disclosure appears before the references.

## Hexagon submission

Hexagon received version 9 of [2612.01184](https://hexagonmath.org/2612.01184) on 24 December 2026 at 03:02:39 UTC. The submitted source consists of the single file listed below. The PDF in this directory is the local build. Its extracted text, links and 26 rendered pages matched the Hexagon preview.

| Item | SHA-256 |
| --- | --- |
| main.tex | `f329e92d970704b91eb8dc1dbf8b6422663d4b95623cfd8a6e13e43c6c838e9f` |
| frankl601.pdf | `0a7e64b10ff53c1a5d3f663f869cc9d116a32274207c08b41c7727e87d0ecafe` |
| Hexagon source tree from receipt | `218b81ba886a2b4a1aa21f9db7ca06db439151d0ca82013154d0d8afb289e363` |

### Author comments

26 pages. This revision raises the lower bound from 521 to 601 sets. It also raises the lower bound on the third-largest degree among distinct nonzero incidence columns from 260 to 300. Proof and verification files are available at [the pinned proof directory](https://github.com/long-mathematics/frankl-union-closed-sets/tree/5bacb24ef68849495be2122952ee679bb4f17bf5/research/finite601).
