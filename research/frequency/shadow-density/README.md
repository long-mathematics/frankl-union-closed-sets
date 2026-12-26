# Frankl's conjecture at cube density 3/50

[Manuscript](main.pdf) · [LaTeX](main.tex) · [Source bundle](source.zip) · [Exact checker](anc/check.py) · [Certificate](anc/certificate.json) · [Expected output](anc/checked.log)

Published on Hexagon, 26 December 2026. [Version 1](https://hexagonmath.org/2612.08301v1) · [Published PDF](https://hexagonmath.org/pdf/2612.08301v1) · [Archived sources](https://hexagonmath.org/src/2612.08301v1)

The five files in the public source archive match the submitted files byte for byte. The PDF has all eleven bibliography links. For the three Hexagon references, the direct links are [Aguilera, 5/48](https://hexagonmath.org/2612.08211v1), [Long, 17/48](https://hexagonmath.org/2612.01185v1) and [Long, the equality case](https://hexagonmath.org/2612.06645v1).

For a finite union-closed family $\mathcal F$ on its nonempty union of size $n$, suppose

$$
|\mathcal F\cup\{\varnothing\}| \ge (3/50)2^n.
$$

Some point occurs in **strictly more than half** the sets, except when the family consists of all unions of blocks of a partition. In that case every point occurs exactly half the time. The proof works for inclusion-increasing positive weights normalized to one on the union, with the same threshold on the sum of weights divided by $2^n$. In the weighted version the exceptions also require constant weights.

This improves the sufficient density [5/48 of Andres Aguilera](https://hexagonmath.org/2612.08211v1) and extends the strict-majority classification in our [8/25 paper](../cube-density/). The unrestricted conjecture remains open.

## Method

Aguilera orders coordinates by the shadows of the sections where the first zero occurs in the complemented family. In the new transfer inequality, truncating reciprocal generator counts at $1/\ell$ still charges a fraction $2-j/\ell$ of the omissions in every class of size $\ell<j<2\ell$. The next shadow constrains every remaining forcing event in the current section. Combining these two observations with cube edge isoperimetry gives six bounds on section contributions.

## Counterexample tests

Let $m=|\mathcal F\cup\{\varnothing\}|$. Theorem 2 includes finite-size and parity corrections. On 16 elements, a counterexample needs **$m\le3897$ if odd, $m\le3886$ if even**. On any number of elements, if the original family has $s$ sets and maximum degree $d$, Corollary 8 requires $2(s-d)<(5759/96000)2^n$. Both tests are necessary conditions.

## Verification

Unpack the source bundle and run the following commands in its directory.

```sh
python3 -IBS anc/check.py | diff -u anc/checked.log -
python3 -IBS anc/test_transfer.py
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The proof uses the first check. It needs Python 3.10 or newer with the standard library and the included certificate. The checker evaluates 2,573 leaves by rational arithmetic, bounds all larger generator counts analytically and checks 2,714 class-size lists on six bits. Section 8 describes the certificate and the search for its integer weights. A separate development calculation evaluated the cut coefficients directly with outward rounding and maximized in reverse order. It passed all six bounds.

The optional [transfer test](anc/test_transfer.py) separately checks 214,246 instances on all 5,096 nonempty labelled intersection-closed families in dimensions one through four. The checks support the accompanying mathematical argument. Independent review of that argument is welcome.
