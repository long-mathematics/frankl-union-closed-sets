# Exact search with at most n − 1 projection prices

Research draft for independent review · 11 December 2026 · [Rate equivalence](rate-equivalence.md) · [Solver](rate_search.py) · [Replay](search_checks.txt)

Let $\mu$ be a probability law on a nonempty union-closed support $A$ on $n\ge1$ labelled points. Assume $\mu$ is weakly increasing under inclusion on $A$. Write $X\sim\mu$, $p_i=\Pr(i\in X)$, $H=H(X)$. We use the [upward projection capacities](rate-equivalence.md#3-computing-a-one-input-capacity) $c_\mu(S)$, in nats.

## 1. A finite certificate

**Theorem.** Frankl is false if and only if for some $n$ there are such a **rational** law, a rational number $z$, and at most $n-1$ tests as follows.

* Each test has a nonempty proper subset $S$ of the ground, a positive rational price $a_S$ and a strictly positive rational probability vector $v_S$ on the projection of $A$ to $S$. This vector must be weakly increasing under inclusion.
* The prices and offset satisfy
$$
 z+\sum_{S\ni i}a_S\ \ge\ p_i \quad\text{for each }i . \tag{1}
$$
* They pass the strict comparison
$$
 \boxed{\quad
 \sum_S a_S\,\mathbb E[-\ln v_S(X\cap S)] < (1/2-z)H .
 \quad} \tag{2}
$$

For a given rational input law the test is exact for failure of its projection inequality. A certificate would disprove Frankl by the [product rate theorem](product-rates.md) and the [permutation argument](equivalence.md). The law in a hypothetical certificate need not itself have all marginals below half. We have **no** strict certificate.

**Proof.** Maximize $\sum_i p_iw_i$ with $w_i\ge0$, $w(V)=H$ and $w(S)\le c_\mu(S)$. The program is feasible by the conditional entropy contributions of any reading order. Its dual minimizes
$$
 zH+\sum_S a_S c_\mu(S)
$$
subject to (1) and nonnegative prices, with $z$ free. Costs for the empty set are unnecessary and the whole ground is handled by $z$. By the [cross entropy formula](rate-equivalence.md#3-computing-a-one-input-capacity), every allowed $v_S$ gives an upper bound on its capacity and there is a rational vector giving equality for rational $\mu$. Therefore (2) is sufficient, and linear programming duality gives necessity for a fixed rational law with strict failure.

To see the sparsity, introduce nonnegative surplus variables in (1), converting the $n$ inequalities to equalities. There is a basic optimum with the all-ones column of the free variable and at most $n-1$ positive remaining variables. Indeed if the free column and columns of the positive variables are dependent, move in a dependence. Both signs are feasible locally, so the objective is constant along the dependence by optimality. In one direction a positive variable reaches zero. Iterate, then solve the independent system. The right sides are rational, so the resulting prices and offset are rational even when the objective coefficients are logarithms. Finally if Frankl fails anywhere the uniform law on the counterexample fails the projection inequality and is already rational.

## 2. Searching over row probabilities

There is a second way to use these certificates. Any strict violation has $H>0$ and $t=1/2-z>0$. Put $\lambda_S=a_S/t$, $b_i=\sum_{S\ni i}\lambda_S$ and
$$
 R(x)=\prod_S v_S(x\cap S)^{\lambda_S}.
$$
Fix the support, projected probability vectors and normalized prices. The remaining search over increasing input probabilities and $t>0$ asks for
$$
 \Pr(i\in X)\le 1/2+t(b_i-1)\quad\text{for every }i,
 \qquad H(\mu)+\mathbb E_\mu\ln R(X)>0 .
$$
These are linear constraints and a strict superlevel inequality for a concave objective. This gives a convex optimization problem for this part of the search. If the fixed data are rational and the resulting strict inequality is possible with full support, it is possible with rational $\mu,t$, by density of rational points in a rational polyhedron, working in the face containing the given solution. The unrestricted choice of prices, support and projected laws remains open.

## 3. Arithmetic used by the solver

Represent a rational input by positive integer masses $c_x$ with $M=\sum c_x$. For every projected law $v$ all cross entropies are handled through
$$
 \exp\big(M\,\mathbb E[-\ln v(X\cap S)]\big)
 =\prod_x v(x\cap S)^{-c_x},
$$
a rational number. Clearing the price denominators turns (2) into a comparison of integers.

**Computing the capacities.** Start with the counts on a projected support. Partition it by the following procedure, applied recursively inside each current piece $D$. Let $P_y$ be the original counts, $\bar P$ their mean on $D$. Find an upper set $U$ in this piece maximizing $\sum_{y\in U}(P_y-\bar P)$. This uses a minimum cut with positive excesses as source capacities, deficits as sink capacities, and large forward capacities on inclusions. Multiply all excesses by $|D|$ for integral arithmetic.

If no upper set has positive excess, assign the common mean. There is an upward transport to this target inside the piece. Indeed the excesses can be sent to deficits, since the cut condition says each upper set contains at least as much deficit as excess. If the maximum is positive, split into $U$ and its complement. Every upper set of the complement has nonpositive excess relative to $\bar P$ by maximality of $U$. Every lower set of $U$ has nonnegative excess by the same argument, removing it from $U$. Consequently the final values inside $U$ are at least $\bar P$ and those outside at most $\bar P$. To see this last step induct on the piece size. The recursive fits are increasing inside their pieces and conserve the total mass on each final constant part. A minimum level set in $U$ is a lower set, and a maximum level set in its complement is an upper set. Thus the combined fit is increasing. Normalization now gives an optimal $v$, with a transport entirely within equal-value groups.

**Optimization.** The [solver](rate_search.py) starts with $w=0$ and all projection slacks basic. It includes the whole-ground inequality $w(V)\le H$. It first maximizes total weight and then the frequency score by lexicographic reduced costs. The largest total is $H$. The right sides throughout are rational multiples of logs of rationals, compared by integer powers. Entering and leaving ties use Bland's rule.

At termination, let $(u_j,v_j)$ be the nonbasic reduced costs, lexicographically nonpositive. For the secondary objective minus $z$ times the first choose the smallest ratio $v_j/u_j$ with $u_j<0$. At least one such index exists, as the nonzero first objective cannot have identically zero reduced costs in the presence of identity slack columns. All new reduced costs $v_j-zu_j$ are nonpositive, at least one zero. The negatives on nonbasic slacks give prices. Fold any whole-ground price into $z$. Only $n$ variables were nonbasic, so at most $n-1$ prices remain. The program checks all primal constraints and equality with the dual objective. A separate certificate checker needs neither the fitted capacities nor the simplex computation.

## 4. Run and verify

From this directory, with Python 3.10 or later and assertions enabled, try the [example](rate_example.json).

```bash
python3 -IB rate_search.py solve rate_example.json > prices.json
python3 -IB rate_search.py check prices.json
python3 -IB check_search.py --jobs 8 | diff -u search_checks.txt -
```

The JSON field `n` gives the ground size. The `counts` entries are pairs of decimal subset masks and positive integer masses. Bit zero represents the first point. The solver writes an upper certificate to standard output and reports the optimum comparison on standard error. In the certificate, `offset` and each `price` are rational strings. Each `mask` specifies a tested projection and its own `counts` give masses to normalize to a probability vector on that projection.

The stand-alone check certifies only an **upper** bound. If it reports an inconclusive upper bound, this alone says nothing about a lower bound. The solver additionally checks a feasible primal vector with the same objective. The sample optimum is above half, so its upper certificate alone is inconclusive. A strict violation would need independent replay. Both the subset enumeration and exact power comparisons can be expensive, so the program is intended for small inputs.

The [replay](check_search.py) first compares the flow calculation with exhaustive upper-set searches on 11,014 distinct four-point projected count tables. It gives these [finite results](search_checks.txt).

| Input | Labelled laws | Optimum above half the entropy | Equality |
| --- | ---: | ---: | ---: |
| Nonuniform, three points, total mass at most 16 | 23,531 | 23,531 | 0 |
| Nonuniform, four points, total mass at most 7 | 7,484 | 7,484 | 0 |
| Uniform, five points | 2,771,103 | 2,770,429 | 674 |

Nonuniform laws use positive integer masses with greatest common divisor one and include every union-closed support in the stated ranges. Uniform laws use 29,327 representatives with orbit weights. The equality cases in the uniform run are exactly cubes after removing constant and repeated columns. These are finite tests. They do not settle arbitrary rational masses on the same grounds or the full conjecture. Proofs and software were prepared with AI assistance for independent review.
