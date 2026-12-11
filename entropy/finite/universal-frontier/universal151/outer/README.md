# The 17- and 20-point antichains at 149 members

**The triple-free antichain order is excluded on both grounds.** Six conic inputs per ground cover all four-set counts. In the earlier 149-member search the only remaining order on either ground was the antichain. Taken together, the computations exclude every normalized triple-free order on 17 and 20 points at this member count. The conic decisions are numerical. Both MOSEK 12.0.1 and COPT 8.0.7 read every archived input using one thread. They independently reported infeasibility on ten of the twelve inputs. [Earlier integer packing and non-antichain exclusions](../../universal147/higher/README.md#triple-free-orders-at-147-and-149-members) · [Solver records](runs.json.gz) · [Coverage and input checker](check.py)

Write $Q$ for the number of four-sets and $d$ for the minimum residual point degree. In the antichain the empty set, top and all $n$ one-point omissions are removed. The remaining $L=147-n$ members contain any given point at most $k=74-n$ times. Two residual edges in every direction give $d\ge2$. Every four-set is residual. On intervals starting at a positive $Q$ the anchored model may designate one actual four-set. All placements of that set are equivalent before imposing further restrictions. [Degree and residual-edge proofs](../../../rank-entropy/rank.tex) · [Four-set anchor](../../universal147/higher/anti17/README.md)

| Ground | Condition on $Q$ | Additional condition | Decisive engine |
| ---: | ---: | --- | --- |
| 17 | 0–15 | All degrees | Both |
| 17 | 22–130 | All degrees | Both |
| 17 | 16–21 | $2\le d\le54$ | Both |
| 17 | 16–21 | $55\le d\le57$, every pair score below 225 | Both |
| 17 | 16–18 | $55\le d\le57$, some pair score at least 225 | Both |
| 17 | 19–21 | $55\le d\le57$, some pair score at least 225 | Both |
| 20 | 0–10 | All degrees | Both |
| 20 | 18–127 | All degrees | Both |
| 20 | 11–17 | $2\le d\le52$ | Both |
| 20 | 11–17 | $53\le d\le54$, every pair score below 225 | Both |
| 20 | 11–14 | $53\le d\le54$, some pair score at least 225 | MOSEK |
| 20 | 15–17 | $53\le d\le54$, some pair score at least 225 | MOSEK |

The archive includes 60 additional single-threaded attempts on the five inputs that initially had one decisive engine. The CBF digest was checked before each group of retries. MOSEK reported primal infeasibility for the 17-point high-score branch at $Q=19$–21 with dual form, presolve enabled and scaling disabled. COPT confirmed the other 17-point case with `BarOrder=1`. On the 20-point low-degree case MOSEK reported primal infeasibility with dual form, presolve enabled, automatic scaling and infeasibility tolerance $10^{-10}$ (default $10^{-12}$). The two remaining inputs both cover 20-point families with a pair score at least 225. On these inputs COPT reported numerical difficulty or reached its time limit. Setting `SDPMethod=1` and extending the limit from six seconds to sixty seconds on each input also returned a timeout. Each retry records its chosen parameters and returned status. The checker counts COPT’s explicit infeasible status or MOSEK’s primal-infeasibility certificate status together with its primal-infeasible problem status. No archived input has an optimal status.

## Why the score split is exhaustive

For two point columns of residual degrees $a,b$ let $c$ count the residual rows containing both. Their four joint pattern counts are $(L-a-b+c,a-c,b-c,c)$. These determine the output pattern counts for the union of two independent uniform residual rows. They also satisfy $a+b-2c\ge3$. In the full family the first point has at least five directional edges. Each such edge has a different endpoint on which the two bits disagree. Among the discarded sets only the two corresponding one-point omissions have disagreeing bits. Reserving the two columns as the first entropy reveals gives a lower bound for each integer triple $(a,b,c)$, evaluated with directed bounds on logarithms. The score is the additional gain in units of $L^2H(X\cup X')$ after the common degree correction and the cost of reserving the two coordinates. [One-coordinate proof](../../universal147/ground18/leaf-entropy.md) · [Two-coordinate formulas and seven moment identities](../../universal147/higher/anti19/README.md#revealing-two-coordinates)

If any pair has score at least 225, that pair gives the corresponding extra entropy bound. Otherwise, seven moment identities link the counts of every permitted pair type to the residual rank and intersection counts. The average score over all point pairs supplies an extra bound in this branch. The whole split applies to the unknown integral family even though the model permits fractional rank and profile counts. [Shared two-point exporter](../../universal147/higher/two_points.py)

Run `python3 -B check.py` to check the solver receipts and exhaustive coverage of all four-set counts, minimum degrees and score intervals on each ground. With MOSEK Fusion installed, `python -B check.py --rebuild` also reconstructs all twelve CBFs and checks their dimensions and SHA-256 digests.
