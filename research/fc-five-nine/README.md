# Four-step recurrences for Frankl-complete thresholds in uniformities five through nine

Christopher D. Long · 2 January 2027 · [PDF](main.pdf) · [TeX](main.tex) · [Submitted source](source.zip) · [Verification output](replay.txt)

Hexagon received [2701.01649](https://hexagonmath.org/abs/2701.01649) on 2 January 2027 at 12:15:34 UTC. The paper is published as [2701.01649v1](https://hexagonmath.org/pdf/2701.01649v1). See also the [general recurrence from uniformity ten onward](../fc-general/). The license is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [submission register](../hexagon-submissions.json) for the hashes and declarations.

## Main results

Let $F_k(n)$ be one more than the maximum size of a family of distinct $k$-sets on $n$ points for which some finite union-closed extension makes every point of the prescribed union occur in fewer than half its members. Extra extension points and unused ambient points are allowed. For each $5\le k\le9$ and all sufficiently large $t$ the computer-assisted proof gives

$$
F_k(t+4)-F_k(t)=2\binom{t}{k-3}+\binom{t}{k-4}.
$$

The residual after subtracting $Q_k(n)=[z^k]z^2((1+z)^n-1)/(2+2z+z^2)$ has **least eventual period four**. An eventual polynomial step $b$ has to give integer binomial-basis coefficients $b/2$ and $b(b-3)/4$, forcing $4\mid b$. The proof does not supply starting orders or residue constants.

Theorem 2 gives a unique first block for families of deficit at most $(1-\epsilon)\binom n{k-4}$ for every fixed $0<\epsilon<1$ and sufficiently large $n$. On that block, every incident member contains both anchors and at least one tip. For maxima all such sets occur, and deletion gives another maximum. The paper gives counting recurrences for maxima and for families in the stability range.

The [ten-set paper](../fc-ten/) explains how two anchors and the next two full blocks first fit into a single exceptional member at ten. Its least step is twelve. The present paper uses only fixed masses and pooled slices. It gives the full reduction and includes its own copy of the common component data restricted to the cases it needs.

## Verification

Extract the ZIP and run the following commands from its root, or use this directory. Python 3.10 or later with assertions enabled suffices. The proof uses exact arithmetic and the standard library. The manuscript builds with pdfLaTeX and latexmk.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
cd anc
for f in lift.py check.py crosscheck.py pools.py component/check.py component/crosscheck.py
do
    echo "=== $f"
    python3 -IB "$f" || exit 1
done
```

All six programs passed in a clean extraction. The two first-block enumerations agree that every rank passes. The three enumerations of the pooled slice test recover 30,865 nonempty four-coordinate pairs and three tight pairs per price list. The component programs cover 10,238 certificates and 2,429,478 nonempty inequalities.

[Supplementary checks](stability.py) outside the submission test the coefficient calculation in 1,925 instances and enumerate the 419 distinct alternatives to a fixed block on eight points. Run `python3 -IB stability.py` in this directory. These checks supplement the general rounding and uniqueness arguments in Sections 4 and 5. All verification is internal. The programs do not formally verify the witness argument or the large-order reduction.

The references include [Faviel's four-set classification](https://hexagonmath.org/pdf/2701.00259v1), [Liu's asymptotic theorem](https://hexagonmath.org/pdf/2612.04284v2) and [the sharp uniform leading constants](https://hexagonmath.org/pdf/2612.04927v3). A search of the Hexagon catalogue and indexed literature on Frankl-complete thresholds, uniform families and five-sets on 2 January 2027 did not locate earlier proofs of these recurrences. The search does not establish priority conclusively.
