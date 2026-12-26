# Adversarial checks and priority record

26 December 2026. This is a proof review and a computational cross-check by the producing assistant. There is no separate human or external referee report.

## Scope and quantifiers

1. Theorem 1 assumes **one** point strictly between zero and half. The example is unconditional. Applying the construction below a maximum-frequency cap needs a starting family strictly below that cap. It would be incorrect to announce either a proof or a disproof of Frankl from this implication.
2. A repeated projection in a power preserves its original ratio. The maximum over *all* projections might improve because different copies can use different projections. The upper proof counts arbitrary subsets of the entire power and avoids assuming invariance of the maximum.
3. The upper example retains a proper union-closed subfamily. No conclusion about the smallest counterexample follows from assuming that an enlarged family is minimal.
4. For fixed budget the lower bound is asymptotic in the power, with constants depending on the base. The result gives no dimension-free lower bound for general input families at frequency $0.45$.

## Attacks on the estimates

- **Projections with tiny denominators.** A uniform additive error in log size would be insufficient. Either the fibre over all visible ones already contains every hidden word or some block hides more than its zero allowance. In the latter case that block alone gives exponentially many completions. A positive drop forces the denominator above their log count. For finite orders the proof splits at half the allowance.
- **An exceptional family overlapping the original power.** The entropy label distinguishes the power from the genuinely new rows. Using the whole upper set as a disjoint component could give the wrong distribution. The check enumerates overlaps explicitly.
- **Constants, twins and small radii.** Restore universal points after the extension. Permutation averaging keeps every remaining rate positive even when two columns agree. The one-order allocation in the chain example has both rates positive. The integer checker also covers zero radii outside the asymptotic range.
- **Arbitrary additions that target a rare trace.** On the selected $j$ coordinates every unperturbed trace has probability at least $p^j$. The log likelihood penalty is bounded before taking any union order. The direct integer comparisons in the checker even allow additions that destroy closure, because this particular projection has full support.
- **Order of limits.** Sending $s$ to infinity at each fixed family provides an upper bound for an infimum. It provides no bound at order two. The separate finite-order estimate uses only an expected zero count and no independence across columns. The bounded-order criterion takes the family limit at fixed $K$ before varying $K$.
- **Full fibre versus reachable outputs.** For the sets numbered 0, 3, 5, 7 and 15 by binary masks, reveal mask 3. The traces 1 and 3 can produce only 7 and 15 together, although trace 3 also contains 3. A lower bound on the target size cannot replace a lower bound on the actual join. In Theorem 3, every input with a low visible count has exactly its old fibre. The first fixed number of such inputs forces bits in every subsequent output, regardless of later input types.
- **Quantitative reduction.** If the all-order drop is $D>0$ with mean log size $L$, the repository's earlier reduction already gives $p\ge c(1+D/L)$. Indeed, dilute by the empty singleton with probability $x$. At order $s$, the probability of at least two surviving inputs is at least $(1-x)(1-x^{s-1})$. The remaining margin is at least $(1-x^{s-1})[(1-x)D-xL]$. Take $x$ up to $D/(D+L)$ from below. The weaker factor with $2L$ in the denominator adds no priority claim.

## Independent calculations

The direct enumeration in [check.py](check.py) groups actual bit masks into fibres. It does not use the upper proof to generate the counts. It checks the entropy split using the exact label entropy by raising conditional-entropy identities to integer powers. The run covers all 77 union-closed families on one to three labelled points having full union and no universal coordinate, at powers two and three, plus six larger tests. See [checked.txt](checked.txt).

The separate [chain certificate](chain.py) computes the two thresholds by integer binomial sums and checks the actual binomial tail against the bound. There is also a shorter proof independent of the split at order six. If the first two traces are unchanged and low, each observed one in their union forces its paired hidden bit, regardless of the later inputs. The expected number of unforced bits is therefore at most $4k/9+2ke_k$, without conditioning, by assigning the full cost on the bad event. This yields the claimed bound at every order. See [chain.txt](chain.txt).

The numerical checks certify finite inequalities only. The arguments over arbitrary powers and union orders are analytic.

## Priority and limits of the search

Checked the project history at commit `598c42b37a356ab93b8fc1a8c4e6d7469e6ec9c6`, the papers below and web searches for union-closed fibre contraction, projection and entropy, Cartesian powers, Hamming layers, upper tails, and uniform covers. This is a targeted search, not a priority guarantee.

- [Long Mathematics, 13 December, Sections 1–3](../../../tensor/amplification/descent/) already contains quantitative descent, the multiple-trace test and the independent-coordinate example. [The order law](../../../tensor/amplification/descent/orders/) and [trace estimates](../../../tensor/amplification/descent/orders/traces.md) already give a common distribution over union orders. Section 7 of this draft is a consequence.
- [Long, Hexagon 2612.06645v1](https://hexagonmath.org/2612.06645v1) uses the permutation construction and proves strict frequency descent. [Long, Hexagon 2612.06955v1](https://hexagonmath.org/2612.06955v1) discusses Nistal's comparison and the conditional entropy threshold. [Long, Hexagon 2612.01607v1](https://hexagonmath.org/2612.01607v1) supplies the lower bound above two fifths used in the numerical sufficient criterion only.
- [Ganz, Hexagon 2612.07043v1](https://hexagonmath.org/2612.07043v1), especially Sections 2 and 7, uses integer lifts and Hamming balls for the residual entropy curve. The present construction enlarges a given power on its existing ground and controls completions for every projection.
- The projection argument belongs to the classical uniform-cover method. See [Bollobás and Thomason (1995)](https://doi.org/10.1112/blms/27.5.417). The short entropy proof is included.
- I found no earlier statement of the matching perturbation law or the explicit separation between attainable unions and target fibres in the material checked. The separate sparse-family ratios are outside this claim. The project's [research log](../../ongoing.md) already records stronger sparse bounds than the preliminary estimates in the conversation.
