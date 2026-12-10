# Counterexample size from rank counts and triple avoidance

Let $m$ be the number of distinct members of a finite union-closed counterexample, including the empty set if present. Identify points with identical incidence columns and let $n$ be the number of remaining points in its union. Using the fourteen-point theorem, the following bounds hold.

| Scope | Necessary size |
| --- | ---: |
| Any $n$ | $m\ge137$ |
| $n\le16$ | $m\ge139$ |
| $n=15$ | $m\ge147$ |

For each row minimize $m$ and then $n$ among counterexamples in its scope. For the last row one may minimize over $n\le15$ because the fourteen-point theorem excludes every smaller ground. The rank paper shows that such a minimum has odd size and admits the compression, projection and residual-edge estimates used in the model. Every projection relevant to that argument remains within the chosen ground-size upper bound. The minimum in each class therefore bounds the size of **every** counterexample in that class. The extra partial results in the table below apply to the normalized minimum with the stated triple count. A family minimizing size among those with a prescribed triple count need not satisfy the same minimality assumptions. [Normalization and earlier member bounds](../rank-entropy/README.md) · [Fourteen-point proof replay and dependencies](../fourteen/README.md)

## Which new cases are excluded

| Reduced ground $n$ | Size $m$ | Triple counts at the normalized minimum | Certificates |
| ---: | ---: | --- | ---: |
| 15 | 143 | All, from 0 through 5 | 6 |
| 15 | 145 | All, from 0 through 5 | 24 |
| 16 | 137 | All, from 0 through 5 | 6 |
| 17 | 135 | All, from 0 through 5 | 6 |
| 18 | 135 | All, from 0 through 6 | 7 |
| 15 | 147 | 4 and 5 | 2 |
| 15 | 149, 151, 153, 155 | 5 only | 1 per size |

The earlier rank bounds are $m\ge143$ on fifteen points, $m\ge137$ for $n\le16$ and $m\ge135$ in general. At $m=135$ it remains to handle $n\ge19$ after treating 17 and 18. At a normalized minimum $m\ge2n+1$, hence $n\le67$. The prefix search at precisely $m=135$ covers every $19\le n\le67$. The five complete rows and this prefix check suffice for all three size bounds. The fifteen-point theorem is still open. [Earlier rank replay](../rank-entropy/README.md#reproduction) · [Prefix proof and program bounds](../rank-entropy/large/replay.md) · [New prefix output](prefix135.log)

## Additional inequalities

The model starts with the ordered rank counts of the rank paper. The marked members are the top and the largest member $M_i$ omitting each point. The $L=m-n-2$ residual members remain after removing the marked members and the empty set. The counts distinguish residual and marked partners. All sizes in the table are at most 155, so the overlap theorem for $n\ge15$ forces the triples to be pairwise disjoint. For $J$ triples the $i$-fold unions thus give $\binom Ji$ distinct members of size $3i$. More than $m/2$ family members are subsets of each $M_i$, since every member missing $i$ lies inside $M_i$. A three-set has at most two admissible subsets including the empty set once singletons and pairs are excluded. Consequently all $J$ triples are residual anchors. [Rank variables and inequalities](../rank-entropy/rank.tex) · [Overlap proof](../fourteen/context/frankl_restrictions.md)

For an $r$-point set let $c_b(r)$ cap the number of $b$-element members contained in it. For triples use $\min(J,\lfloor r/3\rfloor)$. For ranks four, five and six the checker uses the known Frankl-complete thresholds on small supports and elementary binomial bounds. The recurrence $c_b(r)\le\lfloor r c_b(r-1)/(r-b)\rfloor$ follows by summing over one-point deletions. It bounds the number of partners inside a fixed anchor and the capacity of any proposed $M_i$. For a union of size $u$ of a residual $a$-set and a residual $b$-set, let $j=a+b-u$. Choose the $b$-set and then its $j$ points shared with the $a$-set. This bounds the number of ordered pairs with the same union by $c_b(u)\binom bj$. If a cap is available for rank $a$ too, choosing the $a$-set first gives the additional bound $c_a(u)\min(c_b(u),\binom aj)$. [Input bounds and references](../fourteen/context/frankl_restrictions.md) · [Pulaj–Wood](https://arxiv.org/abs/2301.01331)

For a triple $T$, write $H_T$ for the nonempty members disjoint from $T$ and $B_T$ for their union. The avoidance result for $n\ge15$ gives at least 14 members of $H_T$ omitting each exterior point and $|H_T|\ge29$. Double counting gives $\sum_{A\in H_T}(n-3-|A|)\ge14(n-3)$. The full cube over $B_T$ is contributed by the triple-fibre lemma. To see that its base has size at least eight in every dimension used here, suppose instead that $B_T$ fits inside an exterior seven-set $W$. Counting omissions over $W$ yields $\sum_{A\in H_T}(7-|A|)\ge98$. The caps of 3 triples, 9 four-sets, 13 five-sets and at most 7 six-sets in $W$ give a sum of at most $4\cdot3+3\cdot9+2\cdot13+7=72$. [Avoidance proof and transfer beyond fourteen](../fourteen/context/frankl_restrictions.md)

At $n=15$, $m=145$, the checker splits $J=1$ and $J=2$ according to the multiset of sizes $r_T=|B_T|\in\{8,9,10,11,12\}$. These give five and fifteen profiles respectively. Every avoiding member lies inside its own $B_T$, so one can bound each rank by summing the corresponding inside capacities. Restricting the omission count to points of $B_T$ gives $\sum_{A\in H_T}(r_T-|A|)\ge14r_T$. Replacing $r_T$ on the left by the largest base size gives a valid inequality for the aggregate counts. All other complete cases use one certificate per triple count. The verifier requires all the profiles whenever the whole-count certificate is absent.

## Minimum nonempty size five on fifteen points

Every such counterexample has **at least 245 members**. Choose one of least size among fifteen-point counterexamples with all nonempty members of size at least five. Replace a minimal nonempty member by the empty set if necessary. This preserves closure, cardinality and strict failure. At even size one may delete a minimal nonempty member and still have strict failure, so the minimum is odd. The rank paper's compression only moves nonempty sets upwards. Any identification that reduces the ground and all the projections used to prove the residual-edge estimate are handled by the fourteen-point theorem. Thus the rank model applies throughout this restricted minimization. These observations also transfer a lower bound to families of either parity that initially lack the empty set. [Rank paper, pp. 2–4](../rank-entropy/frankl_rank_entropy.pdf)

Using the unrestricted lower bound of 147, it suffices to check the 49 odd sizes from 147 through 243. At each size take $J=0$ and impose $F_4+S_4\le0$ on the residual and marked four-set counts. Any charged term involving 32 times the number of residual triples is zero in this branch. The [integer certificates](minimum-five.json.gz) close every size. They use neither the 55-small-member inequality nor a new lower bound on the number of five-sets. In the 245-member pilot Gurobi found a feasible rank relaxation, including when all 1,043 archived fifteen-point entropy and Gram directions used for the optional discovery run were supplied. A separate pilot added the newly proved floor of 53 five-sets and still returned a feasible relaxation at size 245. The interval certificates bound every original family in this branch by 5,816 members. [Minimum-five intervals](../fifteen/minimum-five-intervals/README.md) [Fifteen-point case inventory](../fifteen/README.md)

## Verification

Run the following from this directory with Python 3.10 or later, assertions enabled, and a C++17 compiler supporting signed 128-bit integers. The first command reconstructs all weighted rank, entropy, Gram and avoidance rows, sums them with positive integer multipliers, and checks the contradiction and coverage. The last two commands repeat the prefix enumeration and compare all output. The earlier rank replay also checks the trace-profile tables shared with these certificates.

```bash
set -euo pipefail
python3 -B check.py
run_dir=$(mktemp -d)
trap 'rm -rf "$run_dir"' EXIT
g++ -O3 -std=c++17 ../rank-entropy/large/finite135.cpp -o "$run_dir/prefix135"
"$run_dir/prefix135" 19 67 135 135 5 0 1 | diff -u prefix135.log -
```

The prefix output also matched a fresh GCC run with `-fsanitize=undefined,bounds -fno-sanitize-recover=all`. For optional certificate discovery, run `python3 -B discover.py 15 143 0` in a Python environment with Gurobi. The program uses the archived entropy weights and Gram directions for the chosen dimension, solves the full relaxation for fresh multipliers and verifies them with the integer checker. On the workstation this case produced a 268-row proof. Use `--bases 8 9` for a two-triple profile on fifteen points and `--output FILE` to save a successful proof. [Discovery program](discover.py)

To search the minimum-five case separately, use `python3 discover.py 15 243 0 --minimum-five` with Gurobi. The resulting multipliers were checked independently of the solver.
