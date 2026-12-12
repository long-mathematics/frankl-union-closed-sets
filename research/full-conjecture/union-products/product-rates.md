# Exact rates for union products and projections

Research draft for independent review · 11 December 2026 · [Equivalent inequalities](rate-equivalence.md) · [Conditional entropy obstruction](conditional-obstruction.md) · [Checks](rate_checks.txt)

Which projection sizes are unavoidable if we can discard some rows of a large Cartesian power, preserving union closure? The following theorem answers this even for products of several different families. The **same** construction minimizes all the rates. The lower bound also allows arbitrary deletions with subexponential cost, without symmetry under permutations of the blocks.

Use natural logarithms throughout. All sets and alphabets are finite. For context, [Peng's Theorem 9.1](https://hexagonmath.org/pdf/2612.00255v1#page=14) uses the upward closure of a prescribed type in a Cartesian power to realize increasing weights in the union-closed sets problem. We use that construction, study its projected products, and prove a converse for all admissible subfamilies.

## 1. A finite optimization

On a common ground $V$ let $A_1,\ldots,A_d$ be nonempty union-closed families, and let $\mu_i$ be probability laws of full support on $A_i$. No monotonicity assumption is needed in the rate theorem. Fix $S\subseteq V$ and write $\pi_S x=x\cap S$. The output alphabet is
$$
 B=\left\{\pi_S(x_1\cup\cdots\cup x_d):x_i\in A_i\right\}.
$$
Define
$$
 \boxed{\quad
 T_S(\mu_1,\ldots,\mu_d)=
 \max H(Z),\qquad X_i\sim\mu_i,\quad Z\in B,\quad
 \pi_S(X_1\cup\cdots\cup X_d)\subseteq Z .
 \quad} \tag{1}
$$
Maximize over all joint laws satisfying these restrictions almost surely. In particular the inputs in (1) can be correlated. The feasible polytope of probability vectors is compact, and a maximum exists. Only the input marginals are fixed. The inclusion permits an output larger than the direct union, within the stated alphabet.

For $d=1$ this maximizes entropy after moving probability mass from projected rows to larger projected rows. For example, if the projection law already has weakly increasing probabilities with respect to inclusion, the maximum is its entropy. Indeed for any increasing positive probability vector $v$ on $B$,
$$
 H(Z)\le\mathbb E[-\ln v(Z)]\le\mathbb E[-\ln v(\pi_S X_1)] ,
$$
and one can take $v$ to be the projection law itself. In general the maximum is between its entropy and the log number of projected rows.

## 2. The rate theorem

For each $N$, form a nonempty union-closed family $F_{i,N}\subseteq A_i^N$, interpreting coordinates as disjoint copies of $V$. Require
$$
 -\ln \mu_i^{\otimes N}(F_{i,N})=o(N). \tag{2}
$$
For uniform input laws this means retaining a fraction $\exp(-o(N))$ of the original family. Write $B_N$ for the set of output words obtained by taking coordinatewise unions of one word from each $F_{i,N}$ and projecting every coordinate to $S$.

**Theorem.** Every such choice satisfies
$$
 \liminf_{N\to\infty}\frac{\ln|B_N|}N\ \ge\ T_S(\mu_1,\ldots,\mu_d).
$$
There exist choices satisfying (2) for which the limit exists and equals this bound. The choice of each $F_{i,N}$ depends only on its own alphabet and law. In particular each choice works simultaneously for all projections, all lists of partners and repeated appearances of the same family.

### 2.1. Achieving the rate

A type is the vector of letter proportions in a word. For each input choose an $N$-letter type $\mu_{i,N}$ converging to $\mu_i$, for example by rounding counts with sum preserved. Take the upward closure **inside $A_i^N$** of all words of this type. It is union-closed by construction. It satisfies (2) since the probability of the type is at least
$$
 (N+1)^{-|A_i|}\exp\big(-N D(\mu_{i,N}\Vert\mu_i)\big),
$$
where $D$ denotes relative entropy. Indeed under its own product law a type is a mode of the count vector, as is seen by moving one count from an overfull to an underfull position. There are at most $(N+1)^{|A_i|}$ types. Changing the input law on that type gives the displayed exponential factor, with $D\to0$.

For any output word, choose a witnessing input of the prescribed type below each contributing word. A uniformly random coordinate gives a joint law as in (1) with marginals $\mu_{i,N}$ and with output law the type of the output word. Thus its entropy is bounded by the corresponding maximum in (1). The limsup of these maxima is at most the required maximum by compactness and continuity of entropy. There are polynomially many output types, each with at most $\exp(NH(\text{type}))$ words. This gives the upper bound on the limit.

### 2.2. Realizing an enlarged output by several draws

Take an optimizing joint law in (1). Mix in a proportion $\gamma>0$ of the law of independent inputs with output their direct projected union. This preserves all input marginals. Every possible output $z\in B$ now has positive probability, and conditional on it there is positive probability of a tuple whose direct projected union equals $z$.

For some fixed integer $k$ we can choose $k$ input tuples conditional on that $z$, all with the prescribed conditional law, so their **combined** projected union always equals $z$. In detail, use $k$ so large that the conditional probability of direct equality is at least $1/k$ for every $z$. Sample the conditional law using intervals on a unit circle, grouping the direct-equality tuples into one interval. Evaluate this sampler at a random uniform starting position and its $k-1$ successive shifts by $1/k$. At least one hits that interval, and all other projected unions are contained in $z$.

Unconditionally each of the $k$ draws of input $i$ has marginal $\mu_i$. Independently repeat the whole experiment in $N$ coordinates. We have obtained $kd$ random words, each of the appropriate product law, whose combined projected union is a word with independent letters of the perturbed output law $\nu_\gamma$. The words need not be independent of each other.

### 2.3. Arbitrary large subfamilies

A product-law word can be changed into a word of $F_{i,N}$ at expected Hamming cost $o(N)$. Here is a proof. Put $\lambda=\mu_i^{\otimes N}$ and $\tau=\lambda(\cdot\mid F_{i,N})$. Couple one letter at a time, using the original marginal and the next conditional marginal of $\tau$ given the already generated new prefix. Use a coupling with mismatch probability equal to their total variation distance (first match the common mass). This procedure can also be used as a conditional kernel given the entire original word.

For probability vectors $u,v$ the total variation distance is at most $\sqrt{D(u\Vert v)/2}$. Indeed aggregate onto the event $u>v$ and its complement by the log-sum inequality. Binary relative entropy as a function of its first parameter has second derivative at least four and vanishes with zero derivative at the second parameter. Boundary cases follow by limits. Thus Cauchy-Schwarz and the relative entropy chain rule bound the expected number of mismatches by
$$
 \sqrt{N D(\tau\Vert\lambda)/2}
 =\sqrt{N\ln(1/\lambda(F_{i,N}))/2}=o(N).
$$

Apply the kernels separately to all $kd$ words of Section 2.2, keeping $\gamma$ and $k$ fixed. By union closure, combining the $k$ new words for input $i$ produces a single word in $F_{i,N}$. Therefore the new combined output belongs to $B_N$. Its expected Hamming distance from the original output is $o(N)$ by summing the input costs.

Given this new output, the old one has conditional entropy $o(N)$. If the expected fraction of disagreements is $\alpha$, specify the disagreement bits and the old letters in those positions at entropy cost at most $Nh(\alpha)+N\alpha\ln |B|$, where $h$ is binary entropy. Hence
$$
 \ln |B_N|\ge NH(\nu_\gamma)-o(N).
$$
First take the liminf in $N$, then let $\gamma$ decrease to zero. This proves the theorem.

## 3. Uniform counting for increasing input laws

Suppose $\mu_i$ is weakly increasing on its support under inclusion. In the achieving construction of Section 2.1 the normalized log size of the input family tends to $H(\mu_i)$. This follows from the one-input identity of Section 1 with $S=V$. Under **uniform counting** in this family the letter law at each position tends to $\mu_i$.

To see this, every limiting empirical law $\nu$ of its words is attainable by moving mass upward from $\mu_i$, by passing to the limit in the joint types of the witnessing and actual words. Then
$$
 H(\nu)=\mathbb E_\nu[-\ln\mu_i]-D(\nu\Vert\mu_i)
 \le H(\mu_i)-D(\nu\Vert\mu_i).
$$
Away from $\mu_i$ there is a strict entropy loss, uniform on closed sets by compactness. Such words have vanishing proportion by the type bound. Symmetry in the positions identifies their mean empirical law with the law in each coordinate. This argument also covers irrational input probabilities.

The [next note](rate-equivalence.md) applies this to Frankl. The rates do not by themselves establish the required inequality. Proofs and software were prepared with AI assistance for independent review.
