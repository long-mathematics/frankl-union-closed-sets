# Collective deletion, global union transport, and structural reductions

Research note for independent review, 11 December 2026. Frankl's conjecture remains open. The following assessment records exact identities, obstruction examples, and two proposed theorem targets. It does not claim a new universal frequency or size bound.

## Priorities

| Direction | Role | Principal difficulty |
| --- | --- | --- |
| Collective deletion | Structural starting point | Fractional infeasibility can occur even before integer rounding |
| Global entropy transport | Main probabilistic route | Convert failed transport into a structural reduction |
| Semilattice quotients | Possible inductive reduction | Preserve coordinate identity and account for unequal fibers |
| Exact higher-order consistency | Certificate discovery | Obtain uniform, not merely fixed-size, certificates |
| Multivariate degree caps | Concrete finite progress | Retain simultaneous loss vectors and find a uniform descent |
| Bipartite switching | Independent combinatorial route | Control multiplicity and preserve maximality |
| Random union chains | Reliability and antichain constraints | Need closure-specific lower bounds beyond disjoint pairs |
| Spectral union walks | Same process as union chains | Eigenvalues alone do not exploit uniform distinct atoms |

The first two directions are complementary. The third and fifth provide candidate reduction operations; the fourth supplies a framework for finding and checking the necessary inequalities. The last two are best treated together. This is a research prioritization, not an estimate of the probability of proving the conjecture.

## 1. Collective deletion and its dual obstruction

Use the minimum-counterexample normalization of the [existing restrictions note](../../../entropy/finite/fourteen/context/frankl_restrictions.md#a-smallest-counterexample): there are $m=2D+1$ distinct members, the empty set is present, and every coordinate has degree $d_i\le D$. Write $s_i=D-d_i$. Let $J$ be the nonempty union-irreducible members. Deleting any subset $S$ of $J$ preserves closure and leaves the top in this normalized minimum (the top is not irreducible). More generally, require the remaining union to be nonempty.

The existing deletion inequality is equivalent to forbidding any nonempty selection of size $t$ with $s_i+|\{A\in S:i\in A\}|\ge\lceil t/2\rceil$ simultaneously for every $i$. Only slack levels below $\lceil t/2\rceil$ need be recorded. In particular the first two deletion sizes require just tight columns; the next two require degrees $D,D-1$; and so on. Grouping irreducibles with identical traces on these columns preserves the exact integer problem if their multiplicities are retained.

For $1\le t\le |J|$, define the fractional margin

$$
\eta_t=\max_{\substack{0\le x_A\le1\\\sum_{A\in J}x_A=t}}
\min_i\left(s_i+\sum_{A\ni i}x_A-\lceil t/2\rceil\right).
$$

For nonnegative weights $w$ with $\sum_i w_i=1$, write $w(A)=\sum_{i\in A}w_i$ and let $W_t(w)$ denote the sum of the $t$ largest scores among members of $J$, counting multiplicities. The exact dual is

$$
\eta_t=\min_{w\ge0,\ \sum_iw_i=1}
\left(\sum_i w_i s_i+W_t(w)-\lceil t/2\rceil\right).
$$

Indeed the minimum over coordinates equals a minimum over the weight simplex. Bilinearity and compact convex domains permit the minimax interchange. The maximization over the capped selection simplex selects the $t$ largest scores. A negative dual value obstructs even fractional deletion; a nonnegative value leaves an integer feasibility problem. This gives specific coordinate prices to feed back into a trace or capacity model.

**Rounding obstruction.** Use five generator variables and eight incidence rows indexed by $\{1,j\}$ and their complements in $[5]$, for $j=2,3,4,5$. The vector $(2/3,1/3,1/3,1/3,1/3)$ has mass two and gives each row mass one. No nonzero binary vector gives each row at least half its total mass: complementary constraints force equality, so all four remaining variables equal $b$ and the first equals $2b$. This is impossible for a nonzero binary vector. The five column masks, interpreted as generators on the eight row indices, generate 21 distinct unions including the empty set, with degrees $13,17$ repeated four times. This example is not a counterexample; generic rounding loses the information supplied by the full closure.

**Exact-three branch.** The [existing trace-product result](../projection/README.md#exactly-three-tight-columns-of-a-minimum) shows that in a minimum with exactly three tight coordinates, every irreducible meets them in at most one point. Uniform weights on those coordinates give $\eta_t\le t/3-\lceil t/2\rceil<0$. Thus fractional deletion cannot resolve this branch.

**Open target A (three-coordinate transfer).** Let $a,b,c$ be distinct coordinates of degree $D$ in a finite union-closed family of size $m>2D$, and suppose every nonempty union-irreducible member contains at most one of them. Must some exterior coordinate have degree greater than $D$? An affirmative answer eliminates the exact-three-tight branch of a minimum. The [product and lifting argument](tight.md) corrects our initial assessment. The question as stated is equivalent to the full conjecture, even with exactly three points at the maximum and $m=2D+1$. The eight marked trace classes have an exact union-product structure already described in the projection note. The next step is to use their multiplicities and exterior degrees together.

## 2. Global union transport

The [coupling obstruction note](../entropy/obstruction.md) already gives the sharp uniform nonclosure test: the maximum entropy gain over self-couplings is zero exactly for closed support, and is at least $(2/m)\log(3/2)$ otherwise. The point here is to find structured, globally marginal-preserving couplings and to use failed transport as new structural information, rather than restate that characterization.

### Rare-pair benchmark

Let $k=\lfloor0.4n\rfloor$, $b=\lceil0.62n\rceil$, $r=\lfloor n/2\rfloor$, and, for sufficiently large $n$, take

$$
\mathcal A_n=\{\varnothing\}\cup\binom{[n]}k\cup
\{A\subseteq[n]:|A|\ge b\}.
$$

This is a variant of the layer-plus-tail construction in [Chase and Lovett](https://arxiv.org/abs/2211.11689). It is not union-closed. Since $h_2(0.62)<h_2(0.4)$, the uniform law concentrates on the $k$-layer. Its common degree fraction tends to $0.4$. Two independent uniform layer members have intersection concentrated near $0.16n$ (hypergeometric concentration), so their union is usually in the upper tail. Every fixed number of independent parents has all its nonempty sub-unions in the support with probability tending to one: with high probability each pair of distinct sampled layer atoms has union in the upper tail, and any larger union containing such a pair stays there. Empty sets and tail atoms cause no missing unions.

Writing $L=\binom nk$ and $m=|\mathcal A_n|$, the exact independent missing-union probability is

$$
\frac{L}{m^2}\sum_{j=2k-b+1}^{k-1}\binom kj\binom{n-k}{k-j},
$$

with impossible intersection terms interpreted as zero. At $n=10000$, exact integer arithmetic places this between $3.67\cdot10^{-17}$ and $3.68\cdot10^{-17}$.

There is nevertheless a global self-coupling with large entropy gain. Conditional on sampling the layer component, choose a uniform $r$-set $B$, then a uniform ordered pair of $k$-subsets of $B$ whose union is $B$. Both parent marginals are uniform on the $k$-layer by permutation symmetry; the union is uniform on the $r$-layer. On all other atoms use the diagonal. Thus the full parent marginals are uniform on $\mathcal A_n$. The output replaces the layer component by the disjoint $r$-layer, with all mixture weights unchanged. The gain is exactly

$$
\frac Lm\log\frac{\binom nr}{L}
$$

and is asymptotic in bits to $n(1-h_2(0.4))\approx0.02905n$. The checker verifies the uniform marginals and output counts at $n=10$ for $k=4,r=5$.

This is a benchmark for any structured coupling procedure. Typical sampled closure can be almost perfect at a fixed deficit below half, while a coupling concentrated on rare pairs can have extensive entropy gain. This is not an impossibility result for a fixed level of an exact algebraic hierarchy.

### Transport dual

Let the parent support have size $m$. Fix an output probability law $\nu$ and a symmetric set of allowed ordered pairs, each with its union in the output domain. Maximize total nonnegative transported mass subject to each parent-row and parent-column capacity $1/m$, and total mass of pairs with union $C$ at most $\nu(C)$. Mass one is equivalent to a coupling realizing $\nu$ with all three marginals exact: all capacity sums are one.

Linear programming duality, averaging the two parent potentials by symmetry, gives the exact optimum

$$
\min_{a,c\ge0}\left(\frac2m\sum_A a_A+\sum_C\nu(C)c_C\right),
\qquad a_A+a_B+c_{A\cup B}\ge1
$$

on allowed pairs. The feasible zero transport and finite upper bound ensure strong duality. Parent level sets with $a_A\le s$, $a_B\le t$ have their allowed joins in the region $c_{A\cup B}\ge1-s-t$. Thus failed transport exposes a join-capacity obstruction expressed in terms of actual atom labels. The restricted allowed-pair relation is essential to this conclusion.

**Open target B (transport obstruction to reduction).** Specify useful block couplings and output laws. In a normalized hypothetical counterexample, turn their dual obstructions into a valid collective deletion, a frequency-preserving smaller quotient or compression, or a more frequent exterior coordinate. A tautological characterization of all possible couplings is not enough: a proof needs such a uniform structural conversion and a well-founded descent, or a universal sequence of frequency bounds tending to half.

Independent-union scalar entropy has slack even on the full Boolean cube at half frequency, where the output entropy is $nh_2(3/4)<n$ bits. Stability refinements should therefore support a change of coupling or a structural reduction, rather than assume the scalar inequality is sharp at half. The [existing exact local transport theory](../entropy/README.md) and [coupling profile criterion](../../../entropy/face-compression/other-routes.md) are useful inputs.

## 3. Quotient and multivariate degree losses

A coordinate projection onto a retained ground gives a quotient $Q$ with positive fiber sizes $w(B)$. Let $q_i$ be the uniform quotient frequency and $p_i$ the original one. Directly from weighted counting,

$$
p_i-q_i=\frac{\operatorname{Cov}_{U(Q)}(w(B),1_{\{i\in B\}})}{\mathbb E_{U(Q)}w(B)}.
$$

For $\mathcal F_k=2^{[k]}\cup\{[k]\cup\{a\}\}$, projection onto $a$ gives a two-member quotient with $q_a=1/2$ but $p_a=1/(2^k+1)$. The fibers have sizes $2^k,1$. The covariance can be negative even for closed support.

Abstract semilattice congruences have an additional coordinate-lifting issue. Every nonconstant binary join homomorphism on a finite join semilattice of sets has a nonempty zero class which is a principal ideal, with maximum $B$. Its character is $1_{\{A\nsubseteq B\}}=\bigvee_{i\notin B}1_{\{i\in A\}}$. An abundant character need not be an abundant original coordinate. The meet-irreducible characters in the inclusion semilattice do correspond to original columns: if $B$ is meet-irreducible in the lattice with bottom, write $B$ as the meet of the maximal omissions for coordinates outside $B$; one must equal $B$. The same conclusion follows from its unique upper cover by choosing a coordinate in that cover but not in $B$. Thus quotient abundance needs control of both coordinate identity and the fiber covariance. The [lattice formulation](https://arxiv.org/abs/2503.00277) and [witness-mismatch examples](../projection/README.md#why-two-successful-subproblems-need-not-yield-one-witness) explain the obstruction.

For degree profiles, let $B_n(\mathbf D)$ be the maximum size of a closed family of subsets of $[n]$ whose coordinate degrees are at most the specified integers (unused coordinates and the empty-union case are allowed). If projecting out $i$ collapses $r_i$ double fibers and $j_{i,z}$ of those contain $z$, then the exact recurrence constraint is

$$
m-r_i\le B_{n-1}((d_z-j_{i,z})_{z\ne i}).
$$

The existing [cap-excess envelope](../../feedback/feedback/fiber_feedback.md) supplies $B_n(\mathbf D)\le B(c)+\sum_i(D_i-c)_+$ for every integer $c\ge1$. Do not conflate a feasible profile with an actual family, or use separate abundant witnesses as if they were a common witness. The useful state consists of near-critical slack layers, simultaneous degree losses, fiber multiplicities and dual coordinate prices. An actual uniform improvement requires a joint bound on these quantities. The [151-member saturation work](../../feedback/saturation151/README.md) already uses related tight-column constraints.

## 4. Exact consistency models

The [marked uniform algebra](../../../tensor/kernel_strengthening/tensor_consistency.md) already records associativity, incidence compatibility, exact atom multiplicity and common-law moment cuts. A direct finite Boolean polynomial implementation uses variables $x_{ai}$ for incidence and $T_{abc}$ for the union table: enforce one output for each pair, commutativity, idempotence, associativity, and

$$
T_{abc}(x_{ci}-x_{ai}-x_{bi}+x_{ai}x_{bi})=0,\qquad
2\sum_a x_{ai}\le m-1.
$$

Require pairwise distinct rows and nonempty union. This is an exact finite formulation, not a new uniform certificate. Boolean incidence compatibility plus distinctness and totality already force the operation identities, though adding them can strengthen relaxations. Polynomial optimization with commutative Boolean variables suffices. Compare [Amaral et al.](https://arxiv.org/abs/2004.05210), who study a linear relaxation of an earlier integer program. The desired advance is a symbolic certificate, a uniform structural reduction, or a bounded-complexity theorem for minimal counterexamples. A finite hierarchy's completeness at each size does not establish any of these.

## 5. Bipartite switching

The bipartite maximal-independent-set formulation and graph-class results are in [Bruhn, Charbit, Schaudt and Telle](https://arxiv.org/abs/1212.4175). Prioritize injections or transport between maximal independent sets over an unrestricted statistical-mechanics analogy. With partition function $Z_G=\sum_{I\in\operatorname{MIS}(G)}\prod_{v\in I}\lambda_v$, derivatives at unit activities give occupation probabilities. Several possible global assumptions fail:

- Unequal activities on a single edge bias its two maximal independent sets, so the unit-activity statement does not extend to all activities.
- The star $K_{1,N}$ has $Z(z)=z+z^N$ at common activity; for $N\ge2$ the zeros $e^{i\pi/(N-1)}$ approach one. There is no uniform zero-free disk about one for all such graphs.
- Same-side covariance may have either sign. A complete bipartite graph gives $1/4$ for two distinct vertices on one side when that side has size at least two. The incidence graph of $2^{[3]}\setminus\{\{3\}\}$ (coordinates against family members, incidence edges) gives $-2/49$ for coordinates 1 and 2. Indeed maximal independent sets are in bijection with distinct unions, and their selected coordinates on the coordinate side are complements of those unions. The two union indicators have means $4/7$ and joint mean $2/7$.

These examples leave specialized graph reductions and switching theorems open.

## 6. Random union chains and spectral walk

For a proper nonempty member $B$, set $a_B=|\mathcal F\cap2^B|$, $d_B=m-a_B$. The following formulas use a family containing the empty set when treating the starting state as a family member. Assign independent uniform arrival times to the members; the running union visits $B$ if the union of the contained members arriving before the first outside member is $B$. With $R_B(t)$ the probability that independently retaining the contained members at rate $t$ generates $B$, this gives

$$
h(B)=d_B\int_0^1(1-t)^{d_B-1}R_B(t)\,dt.
$$

For every antichain $\mathcal C$, $\sum_{B\in\mathcal C}h(B)\le1$. The antichain argument uses monotonicity alone, not closure. If $s_B$ pairwise disjoint pairs of proper contained members unite to $B$, then $R_B(t)\ge 1-(1-t)(1-t^2)^{s_B}$, by independence of the event selecting $B$ and the disjoint pair events.

This particular lower-bound certificate is insufficient in the sparse range. In a hypothetical regular family of size $2D+1$, all degrees $D$, with all co-singletons present, each co-singleton has $d_B=D$ and at most $D$ proper contained members, so $s_B\le D/2$. The proposed reliability lower bound is at most $t+s_Bt^2$. Its integral contribution is at most

$$
\frac1{D+1}+\frac{2s_B}{(D+1)(D+2)}\le\frac2{D+2}.
$$

The sum of these lower-bound certificates cannot exceed $4n/(m+3)$, and therefore cannot yield a contradiction for $m\ge4n-3$. This is not an upper bound on the actual hitting probabilities beyond the antichain inequality itself. Overlapping or higher-order union representations may improve the certificate.

For the independent union walk $K(A,B)=m^{-1}|\{C:A\cup C=B\}|$, the inclusion indicators $f_B(A)=1_{\{A\subseteq B\}}$ are eigenvectors with eigenvalues $q_B=a_B/m$. The inclusion zeta matrix is triangular with diagonal one in an inclusion-compatible order, so these form a basis. This is a special case of [Brown's semigroup walk theory](https://arxiv.org/abs/math/0006145). The trace of $K^r$ for positive integer $r$ is $\sum_B q_B^r$. For a co-singleton $q_B=1-p_i$. Repetitions do not change the running union, and first appearances in iid uniform sampling form a uniform random permutation. The two processes visit the same states under this coupling. The top is the unique absorbing state and eventual absorption is certain; the unique stationary law is concentrated there.

If $\mu$ is the inclusion-poset Möbius function, inversion of $\Pr(S_j\subseteq B)=q_B^j$ and summation of the geometric series give, for proper nonempty $B$,

$$
h(B)=d_B\sum_{C\subseteq B,\ C\in\mathcal F}\frac{\mu(C,B)}{m-a_C}.
$$

Here the expected number of visits including holding steps equals $h(B)/(1-q_B)$; it is finite for proper $B$. The checker compares this identity, the reliability integral, and recursion on strict upward jumps over all 2,321 labeled closed families on one through four points containing empty and full sets, totaling 14,230 proper nonempty members. The three-cube coatom hitting total is $5/7$.

The eigenvector identities hold for nonuniform sampling as well, whereas biased Bernoulli product measure on a cube can have all coordinate frequencies below half. Any successful spectral inequality needs uniform distinct-atom information, not just the existence of a closed support.

## 7. Research program and verification

For a near-term target, use minimality explicitly in the [missing-trace constraints](tight.md#a-gap-for-the-exact-three-case). Target B remains a broader direction. When a deletion or transport LP fails, return its exact dual prices to the joint trace/rank/degree-loss model. Use exact closure and the full multiplicity vector in any proposed descent. A uniform sequence $c_j\uparrow1/2$ of lower bounds valid for every eligible family would suffice for Frankl; showing that the iteration cannot stall below half is still open. For earlier implemented feedback loops see the [inventory](../../feedback/feedback_inventory.md) and [cap certificates](../../feedback/README.md).

Run from this directory with Python 3.10+ and assertions enabled:

    python3 -B check.py

The [checker](check.py) reproduces the finite examples and the chain census; the [recorded output](expected.txt) gives its results. The asymptotic arguments and LP duals are proved analytically above, not certified by those finite checks. This note was prepared with AI assistance; independent review and literature-priority checks remain appropriate.
