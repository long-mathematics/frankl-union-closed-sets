# Point frequencies at a prescribed density of successful unions

[Paper](main.pdf) · [LaTeX](main.tex) · [Bundle](source.zip) · [Checker](check.py) · [Output](checked.txt) · [Ongoing research](../../ongoing.md)

Research draft for independent review, 26 December 2026. The input can be any family of $m$ distinct sets on a finite ground. A union succeeds if it belongs to a designated target family of size at most $m$. The target may be the input family itself. Draw independently and uniformly with replacement.

## Results

Let $p$ be the maximum point frequency and $s$ the success probability. For **two inputs** we obtain

$$
 p\ge\frac{3-\sqrt5}{2}\,s-O\big(1/\sqrt{\ln m}\big).
$$

The paper gives an explicit error depending on $s$. At positive limiting success density, equality in the limit is possible **exactly at $1/r$ for integers $r\ge1$**. In such a sequence, the successful pairs differ in $o(m^2)$ places from the pairs within classes of a balanced partition into $r$ classes. Disjoint copies of [Chase and Lovett’s example](https://arxiv.org/pdf/2211.11689v1#page=1) attain these limits.

For fixed $k\ge2$ let $q^k=1-q$ with $0<q<1$. For a union of **$k$ inputs** the corresponding guarantee is

$$
 1-(1-p)^{k-1}\ge (1-q^{k-1})s-o(1).
$$

When $k\ge3$ the inequality has a strict asymptotic gap at every fixed density strictly between zero and one. We leave the size of the gap open.

The proof conditions on the union belonging to the target. It uses the entropy inequality of [Ho](https://arxiv.org/pdf/2601.19327v1#page=1) and bounds the effect of replacing the independent bit law at each step. This extends the study of [Chase and Lovett](https://arxiv.org/abs/2211.11689v1) and [Yuster](https://arxiv.org/abs/2302.12276v1) to prescribed success densities. For exact union closure it gives the familiar golden-ratio bound. The unrestricted Frankl conjecture remains open.

## Verification

Run from this directory or a clean extraction of the source bundle with Python 3.10 or later and a standard TeX installation.

```sh
python3 -IBS check.py | diff -u checked.txt -
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The standard-library checker tests the local estimates on 7,000 tables and seven equality cases. It computes the conditional chain of probabilities for every family with at least two members on three points for two, three and four inputs. For each it tests the family itself and a target of the same size maximizing success, with ties allowed. For pairs it tests the explicit error for both target choices through four points. Target and layer example counts are integer computations. The entropy checks use floating point. The analytical proofs, including the stability argument for the equality cases, do not depend on these tests.

The clean build and replay passed. The proof and software were prepared with AI assistance.
