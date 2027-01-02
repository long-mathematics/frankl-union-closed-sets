# A twelve-step recurrence for the Frankl-complete threshold for ten-sets

Christopher D. Long · 2 January 2027 · [PDF](main.pdf) · [LaTeX](main.tex) · [Submitted ZIP](source.zip) · [Verification log](replay.txt)

Hexagon received the submission on 2 January 2027 at 12:03:06 UTC and assigned [2701.01644v1](https://hexagonmath.org/abs/2701.01644v1). This directory preserves the published ten-set paper. The [general revision](../fc-general/) extends it to every fixed uniformity at least ten. The submission uses [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [submission register](../hexagon-submissions.json) for the source hashes and declarations.

Write $F_{10}(n)$ for one more than the maximum number of distinct ten-sets on $n$ labels that admit a finite union-closed extension in which every label of their union has frequency strictly below half. Extra labels in the extension and unused ambient labels are allowed.

For every sufficiently large $t$, the computer-assisted result is

$$
F_{10}(t+12)-F_{10}(t)=1+L(t)+L(t+4)+L(t+8),\qquad L(t)=2\binom{t}{7}+\binom{t}{6}.
$$

The ordered four-point blocks account for the three $L$ terms. An extra ten-set takes the first two anchors and the next two complete blocks. The upper bound rules out all other exceptions and excludes two such extra sets starting one or two blocks apart. If a polynomial gave the four-step increment, subtracting $L$ would give a polynomial whose three consecutive values at spacing four sum to one. It would have to be the constant $1/3$, incompatible with integrality. The least possible step is twelve.

The proof gives eventual stabilization without a numerical starting order or the twelve residue constants. It concerns abundance on the prescribed union. Frankl's unrestricted conjecture remains open.

## Reproduction

Run these commands from this directory or from a clean extraction of the submitted ZIP. The verification programs require only Python 3.10 or later and its standard library, with assertions enabled. The build uses pdfLaTeX and latexmk.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
cd anc
for f in lift.py check.py crosscheck.py component/check.py component/crosscheck.py split.py pools.py lift_audit.py
do
    echo "=== $f"
    python3 -IB "$f" || exit 1
done
```

The output of the loop is in [replay.txt](replay.txt). All eight checks passed on a clean extraction. The final local build had no missing glyphs, unresolved references or box warnings. Hexagon's private preview matched the local output in extracted text and all fifteen pages rendered at a common scale.

## Internal audit

* The receiver and the full difference specify the source including its outside trace. The mass in equation (6) is evaluated on that source. [The direct check](anc/check.py) uses 205,624 inequalities. [The local check](anc/split.py) separates the three local coordinates from the tail. For the trace $acd$ the worst tail coefficient is 8, below the available $14595/1651$.
* A pooled receiver is billed once per center and slice. All its recorded differences count toward the shared group. [Source-first enumeration](anc/pools.py) reproduces 30,865 nonempty pairs on four coordinates with three tight pairs per price list. The two overlap distances are also checked by hand in Section 4.2.
* [The component computation](anc/component/check.py) checks pattern coverage. [A second program](anc/component/crosscheck.py) replays 10,374 allocations by subset transforms. The two lift counts give balance $-1152$ at each point.
* The programs verify finite statements. The payment proof, localization, extraction and strict-record argument require mathematical review. The checks are internal and the manuscript has no formal proof certificate for these reductions.

## Related work

The manuscript cites the primary versions used, including [Faviel's exact four-set theorem](https://hexagonmath.org/pdf/2701.00259v1), [Liu's uniform estimates](https://hexagonmath.org/pdf/2612.04284v2), [the sharp leading constants](https://hexagonmath.org/pdf/2612.04927v3) and [the triple classification](https://hexagonmath.org/pdf/2612.06648v2). A search of the Hexagon catalogue and indexed literature on Frankl-complete thresholds and uniform families on 2 January 2027 found no earlier ten-set recurrence. This search cannot establish priority conclusively.
