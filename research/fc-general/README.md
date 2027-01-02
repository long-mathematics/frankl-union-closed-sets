# A twelve-step recurrence for Frankl-complete thresholds in uniformities ten and above

Christopher D. Long · 2 January 2027 · [Paper](main.pdf) · [TeX](main.tex) · [Submitted ZIP](source.zip) · [Exact checks](anc/) · [Replay](replay.txt)

Hexagon received [2701.01644v2](https://hexagonmath.org/abs/2701.01644v2) on 2 January 2027 at 12:56:38 UTC. The submitted files are available here during and after review. The [ten-set version](../fc-ten/) remains available as [v1](https://hexagonmath.org/pdf/2701.01644v1). The [companion paper](../fc-five-nine/) covers uniformities five through nine. The manuscript and verification files are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## What the revision proves

A family is Frankl-complete if every finite union-closed family containing it has a point of the prescribed union in at least half its members. Write $F_k(n)$ for one plus the largest size of a non-Frankl-complete family of distinct $k$-sets on $n$ points. For each fixed $k\ge10$ and all sufficiently large $t$, the computer-assisted theorem gives

$$
F_k(t+12)-F_k(t)=L_k(t)+L_k(t+4)+L_k(t+8)+\binom{t}{k-10},
\qquad L_k(t)=2\binom{t}{k-3}+\binom{t}{k-4}.
$$

The additional term counts ways of completing the two anchors of the first block and the next two full blocks using old points. The least eventual polynomial step is twelve. For $k\ge11$ every sufficiently large maximum non-FC family admits the twelve-point decomposition in Corollary 8. The proof gives no effective starting orders or residue constants.

## Reproduction

Use Python 3.10 or later with assertions enabled and the standard library. From this directory or a clean extraction of the ZIP run

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
cd anc
for script in lift blocks repeat pools pool_again component/check component/crosscheck receiver_audit coverage_audit lift_audit
do
    python3 -IB "$script.py" || exit 1
done
```

All ten programs passed from a clean extraction. The local build is 18 US Letter pages. The [component data](anc/component/) are shared with the companion paper. The programs check finite claims. The induction, extension argument and accounting at shared receivers are mathematical proofs and have not been formally verified.

- [Receiver checks](anc/receiver_audit.py) use 36 labeled starts, 3,275 early subsets and 4,096 transitions inside one repeated group. Its price multiplier $18747760/2197$ exceeds $2^{12}$.
- [Coverage checks](anc/coverage_audit.py) start from 44,493 labeled core-free fours and recover 1,045 overlap patterns. The two component programs verify 10,238 allocation records and 2,429,478 inequalities.
- [Lift checks](anc/lift_audit.py) count omitted rows by products, with balance $-1152$ at each label. The finite series tests supplement the algebraic coefficient extraction.

## Related work

[Morris](https://arxiv.org/abs/math/0702348v1) proposed the growth order. [Liu](https://hexagonmath.org/pdf/2612.04284v2) proved that order and gave the ordered-block lower bound. The [sharp leading term](https://hexagonmath.org/pdf/2612.04927v3) and [Faviel's exact four-set theorem](https://hexagonmath.org/pdf/2701.00259v1) are earlier steps toward these recurrences. Searches on 2 January 2027 of the Hexagon catalogue, arXiv, OpenAlex and the indexed web did not locate an earlier general twelve-step theorem. A search cannot establish priority conclusively.
