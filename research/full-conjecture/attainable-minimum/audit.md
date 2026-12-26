# Adversarial audit and priority record

26 December 2026 · [Paper](main.pdf) · [Reproduction](README.md#reproduction)

**Scope.** The mathematical argument was rechecked and challenged with separate exact computations. The same AI system prepared the proof and checks. There has been no independent external referee or proof-assistant verification. The conclusion is restricted to marked pairs. There is no claim of a resolution or of priority certification.

## Attempts to break the argument

1. **Is the product monotone as more factors enter?** No. A member of $A\vee B$ can serve as its own $C$ input. Thus $R\subseteq T$, and the inclusion can be strict. Conversely $T\subseteq K_A\cap K_B$, and a row in both products can be joined to itself, proving equality. The second construction in Section 7 has $|R|=1$ and $T=C$. Replacing $T$ by $R$ in the endpoint formula fails.
2. **Could an interior order do worse than both endpoints?** The proof needs two comparisons. The remainder $N_s$ is nonnegative and nonincreasing, and $N_s/W_s$ is nonincreasing. The second statement alone would not suffice. The proof counts the event of neither single-positive type separately from the two cases where just one occurs. The ratio comparison divides by $W_s>0$ only for $s\ge2$. If $N_s=0$, the drop is already at least its limit.
3. **Can the two marked frequencies just be multiplied to get $1/8$?** No. Consider the ordered table $(0.3,0.399,0.3,0.001)$ with product $0.1204$. Section 3 uses curvature and the positive value at independence to pay for a possibly negative initial derivative. The first construction checks the factor $1/8$ asymptotically.
4. **Is the average bound uniform over individual orders?** No. The only contribution that can disappear is the extra saving $\log(|T|/|R|)$ when both single-positive types occur without the double-positive type. The normalized coefficient is bounded below by its balanced value by convexity. The finite slope check uses exact fractions through order 15 and $1/(s-2)\le1/14$ thereafter. The universal order law gives an average with excess mean at most $5/8$. This is where the earlier lower bound $\gamma>2/5$ is used.
5. **Can one iterate the minimum-size argument at the infimum?** No. The descent construction can increase size. For minimum size among all strict counterexamples the avoiding side gives a point at half or above. For minimum size under cap $q$, the conclusion is only above $q$. The weaker numerical range in Section 3 is needed here. Claiming the original size bound for these latter families would assume the missing step.
6. **Sharpness against the full conjecture?** The examples test only the local trace hypotheses. Each has an abundant outside point. The last one has the exact odd-size degree of the marked points and a partner at conditional half. It prevents a larger order of magnitude using these local data alone.

## Independent counting routes

- [Direct joins](check.py) use bitwise union on actual rows. The state is the entire product family. No cardinality formula for intermediate orders is used. The run covers all 2,480 families on four labelled points with empty row and a fixed marked pair, including 130 eligible ones, up to order five. It also checks 4,563 eligible positive integer tables with cell counts at most 13, the slope, the constructions and curvature algebra. [Output](checked.txt)
- [Descending enumeration](enumerate.cpp) on five points branches on rows in decreasing binary order. When adding a row, every union with an earlier row has already been decided, so exclusion is exact. The empty row is added at the end. The program computes all four products by direct joins and checks their inclusion and intersection identities. [A different recursion](five.py) records the subset of nonzero types seen and counts ordered draws with integer weights. It tests the endpoint, slope and applicable eighth bound. [Output](five.txt)

| Five-point audit, fixed pair | Count |
| --- | ---: |
| Families containing the empty row | 1,385,552 |
| Eligible | 18,466 |
| Distinct count profiles | 183 |
| Strictly smaller drop at two | 13,684 |
| Strictly smaller drop in the limit | 2,900 |
| Tie | 1,882 |
| Proper two-draw product inside the joint fibre | 5,100 |
| Strict increase from $R$ to $T$ | 18 |

The five-point checks run through order 16. These are labelled ambient points, allowing unused exterior points. The computations use integer multiplicities and certified logarithm signs. After binary range reduction, $2\operatorname{atanh}(v)$ with $0\le v\le1/3$ has tail at most $2v^{61}/(61(1-v^2))$ after the term of degree 59. Even including the power-of-two contribution and truncating to units of $2^{-81}$, the error is below two such units here. Unresolved comparisons use exact products or prime cancellation. Finite tests cannot verify unbounded orders or minimality in a hypothetical counterexample.

## Priority search

Searched web indexes, Hexagon and arXiv-oriented literature results for Frankl, union-closed families, two-point negative covariance, minimal counterexamples, fibres, attainable union products, support sizes and higher orders. OpenAlex returned HTTP 429 on both available routes. The search is incomplete, particularly for unindexed work and alternative terminology.

- The earlier [two-coordinate trace note](../union-products/traces.md) already selects the partner by minimality, derives the full-fibre curvature estimate and gives a failure for three marks. Its two-draw gap is prior work.
- [Quantitative descent](../../../tensor/amplification/descent/) already treats actual products abstractly and gives the log-submodular insertion bound. The [universal order law](../../../tensor/amplification/descent/orders/) and its dilution estimates are prior work. The [transport refinement](../../../tensor/amplification/descent/orders/transport/simultaneous.md) addresses further restrictions on possible outputs.
- [Long, Hexagon 2612.06645v1](https://hexagonmath.org/2612.06645v1), especially Lemmas 2, 3 and 5 and Proposition 4, gives the permutation construction, descent and an application to negatively correlated equal-half points. [Long, Hexagon 2612.01607v1](https://hexagonmath.org/2612.01607v1) gives a stronger lower bound than $2/5$. Its separate computational certificate was not rerun here.
- [Ganz, Hexagon 2612.07043v1](https://hexagonmath.org/2612.07043v1) concerns optimal residual entropy after a frequency cutoff. The denominator is related. The present numerator uses distinct attainable unions. [The preceding stability note](../fibre-contraction/) already distinguishes these products from full target fibres.

No matching earlier statement was identified for the exact endpoint identity, the sharp local eighth comparison, or the slope estimate for the recoverable part of the two-draw drop. The $5/2$ leading coefficient combines an earlier two-bit estimate and integrality with an explicit matching local example. The qualitative obstruction for $R$ near the infimum also follows from the earlier order law with a weaker constant, since its diluted law has positive pair mass and all the drops here are nonnegative.
