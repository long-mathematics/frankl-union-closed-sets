# Frequency changes under amplification and projection

Let $X$ be a uniformly chosen member of a finite union-closed family $\mathcal F$ with nonempty union, $m=|\mathcal F|$, $p_i=\Pr(i\in X)$ and $b=\max_i p_i$. Count distinct sets. All assertions concerning counterexamples assume $b<1/2$. They do not establish the existence of a counterexample.

**Update of 13 December 2026.** [Descent by union products](descent/) proves strict decrease of the maximum whenever a used point has frequency below half, regardless of the covariance signs. The [prescribed sizes theorem](descent/sizes.md) treats exact common frequencies and row counts. The earlier constructions below provide different controls on particular points.

## Making an element rare

In a Cartesian power on $k$ disjoint blocks all old frequencies are preserved. Write $L=m^k$ and $T$ for the top of this power. Adjoin the single member $T\cup\{z\}$ with a fresh point $z$. Union closure is immediate. The new frequencies are $1/(L+1)$ at $z$ and $(Lp_i+1)/(L+1)$ at each copy of $i$. Since $m(1-2b)$ is a positive integer, $k\ge2$ gives strict failure again. The minimum tends to zero and the maximum tends to $b$ from above.

For a rare point incomparable with every old point, let $\mathcal P=\mathcal F^{\otimes k}$. Keep $\mathcal P^2$ and add a tagged copy with $z$ of every member of $(\{T\}\times\mathcal P)\cup(\mathcal P\times\{T\})$. This upper ideal is closed under union with every member. The family has $L^2+2L-1$ members. The new point has frequency $(2L-1)/(L^2+2L-1)$ and an old point has frequency
$$
p_i+\frac{(L-1)(1-p_i)}{L^2+2L-1}.
$$
Each old point occurs in an untagged member and is absent from some tagged member. For large $k$ the maximum is below half and $z$ is the least frequent point. If the original counterexample is separating, the old columns remain separated by the untagged rows. In distinct blocks the choices are independent.

Start with a separating counterexample minimizing $(m,n)$ lexicographically, where $n$ counts points. Its directional edge counts $r_i$ are positive by the [five-pair argument](../../entropy/deletion/frankl_general.md). The second construction gives $r'_z=2L-1$ and $r'_i\ge m^{2k-1}r_i$ from untagged rows. Deleting the top and the maximal avoiding members removes at most $2kn+2$ edges in each direction since directional edges are disjoint. For large $k$ at least half of the edges survive in every direction. Deleting $z$ recovers the product, so this construction does not preserve minimality.

## Substitution and fiber products

Assume $\varnothing\in\mathcal F$. Replace a chosen $x$ in every member containing it by any nonempty member of a disjoint copy of $\mathcal F$. Leave members omitting $x$ unchanged. The gadget block recovers whether $x$ was present, so there are $m[1+(m-2)p_x]$ distinct members. Unions are taken blockwise. For a gadget point $j$ and an untouched point $y$ respectively, counting copies gives
$$
p'_j=\frac{mp_xp_j}{1+(m-2)p_x},\qquad
p'_y=p_y+\frac{(m-2)\operatorname{Cov}(1_{x\in X},1_{y\in X})}{1+(m-2)p_x}.
$$
All gadget frequencies fall below $b$ when $p_x<1/2$.

Alternatively take $k\ge2$ copies constrained to agree on membership of $x$, sharing that coordinate. This union-closed fiber product has size $m^k[p_x^k+(1-p_x)^k]$. Its shared frequency is $q=p_x^k/[p_x^k+(1-p_x)^k]$. Conditioning on the shared bit gives
$$
p'_y=p_y-\frac{p_x-q}{p_x(1-p_x)}\operatorname{Cov}(1_{x\in X},1_{y\in X}).
$$
In a regular counterexample (all frequencies equal), a point strictly positively correlated with every other point therefore yields strict maximum-frequency descent by the fiber product. A point strictly negatively correlated with all others gives descent by substitution. Both constructions enlarge the family. The [union product argument](descent/) also handles mixed signs.

For simultaneous substitution on $S$, use a gadget on each replaced point with $w$ nonempty members, the empty set, and maximum frequency $b_g$. The outside member $A$ gives $w^{|A\cap S|}$ rows. Write $q_i$ for the marginals under these normalized weights. Untouched points have frequencies $q_i$, and the largest gadget frequency within block $i$ is $q_i b_g(w+1)/w$. A Cartesian power gives $b_g=b$, $w=m^k-1$. Replacing all points fails to lower the maximum for all sufficiently large $w$ when $\mathcal F$ is a proper subfamily of the cube. Indeed, with $t=1/w$ put $P(t)=\sum_{A\in\mathcal F} t^{|U\setminus A|}$. The first missing complementary set size $h\ge1$ gives $P(t)/(1+t)^n=1-a t^h+O(t^{h+1})$ for some $a>0$. Logarithmic differentiation yields $tP'(t)/P(t)<nt/(1+t)$ for small $t>0$. Some coordinate therefore has $q_i>w/(w+1)$.

## Projecting rare coordinates and tilting weights

Deleting coordinate $i$ merges $r_i$ pairs. If $j_i(y)$ merged pairs contain $y$, its new frequency is $(mp_y-j_i(y))/(m-r_i)$. Since $r_i\le mp_i$, deleting $i$ preserves strict failure if $p_i<1-2b$, provided the projected union is nonempty. If every single deletion produces an abundant point, $2b+\min_i p_i\ge1$. For each $i$ some $y\ne i$ then satisfies
$$
m(1-2p_y)\le r_i-2j_i(y)\le m\Pr(i\in X,\ y\notin X).
$$
The second inequality counts the upper endpoints missing $y$. For a proper subset $S$ of the support, projection retains at least $m\Pr(X\cap S=\varnothing)$ rows because it is injective on those avoiding $S$. Thus $\Pr(X\cap S\ne\varnothing)<1-2b$ suffices for simultaneous deletion.

Let $C$ be the incidence covariance matrix and let $\lambda$ minimize $\lambda^TC\lambda=v$ on the probability simplex. With the empty set and the top present, $v>0$ by compactness since the weighted score takes both 0 and 1. Differentiating towards each simplex vertex gives $(C\lambda)_i\ge v$. Tilting the original uniform law by $\exp(-t\sum_{i\in X}\lambda_i)$ decreases every marginal at derivative at most $-v$ at zero. Realizing that tilt by uniform counting of a larger union-closed family remains open.

### Finite rational descent

The covariance argument admits a quantitative, exactly rational form. For any simplex vector $\lambda$, let $S=\sum_i\lambda_i1_{i\in X}$ and $\mu=E[S]$. Since the empty and full sets each have mass $1/m$,

$
\operatorname{Var}(S)\ge\frac{\mu^2+(1-\mu)^2}{m}\ge\frac1{2m}.
$

At a minimizing simplex vector the first-order inequalities therefore give $C\lambda\ge (1/(2m))\mathbf1$. This system together with $\lambda\ge0$ and $\sum_i\lambda_i=1$ is a nonempty rational polytope, so a rational feasible vector exists. It need not be a variance minimizer.

Use the positive rational weights $w(A)=1-S(A)/2$, normalized to a probability law. Every weight lies in $[1/2,1]$. For each coordinate the new marginal $\widehat p_i$ satisfies the exact identity

$
p_i-\widehat p_i=\frac{(C\lambda)_i}{2-\mu}\ge\frac1{4m}.
$

Thus every finite union-closed family containing the empty set and with nonempty union admits a rational reweighting lowering **every** marginal by at least $1/(4m)$. This statement concerns a nonuniform law on the same family, not uniform counting of distinct sets. Replicating rows according to integer weights is not itself a set-family construction.

One sufficient realization target is a larger union-closed family whose retained-coordinate marginals approximate these weighted marginals within $1/(8m)$ and whose auxiliary marginals are at most $b-1/(8m)$. This would yield strict uniform frequency descent. Even that size-dependent decrement alone would not imply Frankl, since a sequence of family sizes can grow too quickly for the decrements to have divergent sum.

The [strict decrease](descent/) for each counterexample is equivalent to nonattainment of the infimum of $b$ below half, since any strictly smaller example can be enlarged by taking Cartesian powers. A strict decrease alone gives no uniform decrement. For regularization and the closure of attainable regular frequencies see [Peng](https://hexagonmath.org/2612.00255v1).

## Reproduction

Run `python3 -B tensor/amplification/check.py` from the repository root. The checker tests the counting identities, union closure of the tagged, substituted and shared-coordinate families, and exact rational descent on every labelled three-point union-closed family containing both endpoints. These finite tests supplement the general proofs; they do not establish uniform realization.
