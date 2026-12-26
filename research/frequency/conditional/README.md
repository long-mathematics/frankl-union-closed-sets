# The conditional entropy threshold for frequent elements in union-closed families

Christopher D. Long, 23 December 2026. [Manuscript](main.pdf) · [LaTeX](main.tex) · [Checks](check.py) · [Output](checked.txt) · [Research log](../../ongoing.md)

Under review at Hexagon. [Submitted source ZIP](source.zip)

Let $c$ be the infimum of maximum element frequencies over finite union-closed families with nonempty union. In a uniform member $X$ of an $m$-row family, let $J_u$ be the points of frequency **strictly above** $u$. After revealing all other coordinates, what proportion of the entropy must remain?

Write $R(u)$ for the infimum over families of $H(X\cap J_u\mid X\setminus J_u)/\ln m$. The paper proves

$$
 (c-u)^2\le R(u)\le 1-u/c\quad (0\le u\le c),\qquad R(u)=0\quad (u\ge c).
$$

The result holds also for separating families of arbitrarily large size. It leaves the value of $c$ open. The endpoint is a statement about an infimum. It need not be attained by an individual family.

## Attribution and scope

* [Nagel, Question 2.1](https://arxiv.org/abs/2208.03803v2) and [Das and Wu, Theorems 1.4 and 1.5, Conjecture 4.2](https://arxiv.org/abs/2412.03862v3) distinguish the sharp finite estimate from the asymptotic half-frequency question. We read the latter as a uniform lower bound.
* Jaime Nistal's 3 December notebooks already give [the equivalence with Frankl and growing ranks](https://github.com/n1stal/conjecture-lab/blob/f32a4dda355a50058b248ccbaf62f439712e0584/research/frankl-frequency-propagation-evidence/PROOF.md) and [the sharper trace-entropy comparison](https://github.com/n1stal/conjecture-lab/blob/85b9e8101aff78687fbf3d9c3c8e11686a157d3e/research/frankl-trace-entropy-20261203/PROOF.md). Indeed the latter gives $(k-1)\ln 2\ge(c-p_k)\ln m/(1-p_k)$ whenever $p_k<c$, exactly the finite rank estimate in Corollary 4. We claim no priority for either statement. The corollary includes a matching upper bound at each sufficiently large integer size via products and padding.
* [Ganz, Theorems 1.2 and 6.1 and Section 8.1](https://hexagonmath.org/2612.04713v1) gives the conditional question, a positive result above the golden-ratio bound, a transfer from equal-marginal estimates and a half-frequency result under a coheight hypothesis. The earlier question about improving the golden-ratio threshold was already answered.
* Here the input is the definition of $c$ itself. The key step uses the [arbitrary-law argument](../../../tensor/amplification/descent/weights/masks/), since the projection need not be uniform. The upper bound replaces an empty row with a chain on new points. Revealing the old coordinates leaves uncertainty only over that chain. This also treats $u=c$ without assuming Frankl.

## Proof audit

1. In the comparison proof the diluting label is the ambient top. Its occurrence fixes the entire block. The sample is without replacement. The product has a strict exponential gap, and the overlap error is uniform over the growing set of points.
2. For a strictly interior cap, strict feasibility makes the dual objective coercive. The derivatives give complementary slackness, so the entropy value and its supporting slope agree with the primal optimum. The last feasible cap follows by monotonicity.
3. Marking an absent coordinate cancels the exponential tilt on every unmarked coordinate. The conditional law is uniform on a union-closed subfamily. The binary information estimate uses concavity of the logarithm. The differential comparison works on compact interior intervals and never divides by zero at the final endpoint.
4. At the upper endpoint, the new chain may itself contain low coordinates. Revealing them can only lower the entropy, which is the needed direction. Old rows remain distinguishable and separated across products.

The 23 December literature check included arXiv and alphaXiv searches, the seven works returned by the OpenAlex citing-work query for Das–Wu, GitHub notebooks and full-text checks of 20 relevant Hexagon papers. It found no earlier proof of the stated two-sided conditional bound. Coverage of unindexed notes and later revisions is incomplete.

Run with Python 3.10 or later, assertions enabled.

~~~sh
python3 -IB check.py | diff -u checked.txt -
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The script enumerates 4,638 families on up to four used points. Integer powers test the entropy and rank inequalities with the stronger substitution $c=1/2$ on that finite domain. It also checks conditional mark masses exactly and 60 chain constructions. These checks do not prove the general theorem.
