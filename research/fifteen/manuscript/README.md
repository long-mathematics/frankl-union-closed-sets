# Any counterexample to Frankl's conjecture has at least 601 sets and 16 elements

Christopher D. Long · Revised 26 December 2026 · CC BY 4.0

[Paper](frankl601-16.pdf) · [LaTeX source](main.tex) · [Fifteen-point proof and replay](https://github.com/long-mathematics/frankl-union-closed-sets/tree/7ceeb46451867e7c180c6c7b59b35041cdd374cb/research/fifteen) · [601-set proof and replay](https://github.com/long-mathematics/frankl-union-closed-sets/tree/5bacb24ef68849495be2122952ee679bb4f17bf5/research/finite601) · [Previous version on Hexagon](https://hexagonmath.org/2612.01184v9)

Every counterexample to Frankl's conjecture has at least 601 members and at least 16 distinct nonzero incidence columns. The latter counts elements after identifying any that occur in exactly the same members. The proofs are computer-assisted and await independent mathematical review.

## Reading the revision

Both theorems appear on page 1. Sections 2–13 give the 601-set argument from version 9. Readers familiar with that proof can turn to Section 14 on page 26.

Sections 14–15 consider a smallest counterexample among families on at most fifteen points. The 601-set theorem gives the lower endpoint. Recursive deletion gives the upper endpoint of 1,415 for this restricted minimum. Sections 16–20 use counts of ordered pairs to bound the entropy of their union. Section 21 combines seven integer certificates to rule out all 408 possible odd sizes. The coverage table is on page 41 and replay instructions are on page 42.

## Building and checking the paper

Run this command in this directory to build the 43-page manuscript from its single source file.

~~~sh
latexmk -pdf -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
~~~

The [verification guide](https://github.com/long-mathematics/frankl-union-closed-sets/tree/7ceeb46451867e7c180c6c7b59b35041cdd374cb/research/fifteen#reproducing-the-calculation) lists the inputs to the new calculation, including the fourteen-point theorem and the 601-set bound. Sections 8.1 and 13.1 give the earlier checks. The [combined replay](https://github.com/long-mathematics/frankl-union-closed-sets/blob/7ceeb46451867e7c180c6c7b59b35041cdd374cb/research/fifteen/replay.txt) records the remaining odd sizes after each step.

The text was primarily AI-generated using OpenAI Codex. The disclosure appears before the references.

## Hexagon submission

Hexagon received version 10 of [2612.01184](https://hexagonmath.org/2612.01184) on 26 December 2026 at 07:22:35 UTC. This directory contains the submitted source and a local PDF. Its extracted text, links and all 43 rendered pages matched the Hexagon preview.

| Item | SHA-256 |
| --- | --- |
| main.tex | `b24e5c79101bbbc7839b9459f996c524f00024145f8a17e64b2559b5a81845c6` |
| frankl601-16.pdf | `77f866d7bf47123204ca6e4f52157380ee98c94c670249c89d52ad6cbd63cfcf` |
| Hexagon source tree from receipt | `17a1232b0b731541dfc7fdaeac150ab35d21eb2522c24d3ad41d923f2b1c61e5` |

### Author comments

43 pages. This revision proves Frankl's conjecture on at most 15 points. Every counterexample must have at least 16 distinct nonzero incidence columns. The 601-set bound from version 9 is unchanged. Sections 14 through 21 give the new proof. Verification files are available at [https://github.com/long-mathematics/frankl-union-closed-sets/tree/7ceeb46451867e7c180c6c7b59b35041cdd374cb/research/fifteen](https://github.com/long-mathematics/frankl-union-closed-sets/tree/7ceeb46451867e7c180c6c7b59b35041cdd374cb/research/fifteen)
