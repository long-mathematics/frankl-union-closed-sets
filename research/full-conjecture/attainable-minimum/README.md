# Attainable unions over two coordinates

26 December 2026 · [Paper](main.pdf) · [LaTeX](main.tex) · [Adversarial audit and priority](audit.md)

**Frankl's conjecture remains open.** This note gives a proportional contraction for a smallest counterexample. The proof uses the exact size constraint that comes with minimality.

Mark two points and call their fibres $U,A,B,C$ in order $00,10,01,11$. Assume the family contains the empty row. Write $E\vee F$ for the set of distinct unions of one row from each family. Draw a fibre $H$ by sampling a uniform row, put $L=\mathbb E\log |H|$, and use independent draws to define

$$
J_s=L-\mathbb E\log|H_1\vee\cdots\vee H_s|,\qquad J_*=\inf_{s\ge2}J_s.
$$

## What the result gives

For a pair of nonpositive covariance with both frequencies at most half and all four fibres present, set $R=A\vee B$ and $T=R\vee C$. Then

$$
J_*=\min\{J_2,L-\log|T|\}.
$$

In a strict counterexample of minimum size among those containing the empty row, take a most frequent point, then an abundant point in its avoiding family. If the maximum frequency is at most $1/2-\delta$ with $\delta>0$, this pair satisfies

$$
\frac{J_*}{L}\ge
\max\left\{
\frac18\left(1-\frac{\log|T|}{L}\right),
\frac{5\delta}{2\log(1/(2\delta))}
\right\}.
$$

The constants $1/8$ and $5/2$ are sharp using only the local conditions specified in the paper. Each sharpness example has an abundant exterior point.

## Where the argument stops

Minimizing the size of a strict counterexample forces maximum frequency $p=(m-1)/(2m)$. This bounds $m$ for a fixed gap from half. Minimizing size under a prescribed cap $q<1/2$ gives a different problem.

Let $\gamma$ be the infimum of the maximum frequency over all finite union-closed families with nonempty union. For families with $p\le1/2$ and a pair as in the first display of results, the [order comparison](../../../tensor/amplification/descent/orders/) gives

$$
(p/\gamma-1)L\ge(99/104)J_2.
$$

In particular if $\gamma<1/2$, take minimum-size families under caps $q\downarrow\gamma$ and mark a most frequent point and a point above $q$ on its avoiding side. Every such pair must satisfy $|R|=m^{1-o(1)}$. A power saving on this two-draw count along those minima would give a contradiction. We have no proof of that saving.

The [previous note](../fibre-contraction/) explains why enlarging the target fibre can defeat an estimate that counts all its members. Here the second example in Section 7 shows why even the actual two-draw product can be misleading about larger orders.

## Reproduction

Run the following in this directory with Python 3.10 or newer, a C++20 compiler and LaTeX.

```sh
python3 -IBS check.py | diff -u checked.txt -
g++ -std=c++20 -O2 -Wall -Wextra -pedantic enumerate.cpp -o /tmp/attainable-five
/tmp/attainable-five | python3 -BS five.py | diff -u five.txt -
pdflatex -halt-on-error main.tex
pdflatex -halt-on-error main.tex
```
