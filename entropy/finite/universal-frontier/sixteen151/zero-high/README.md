# Triple-free orders 208 through 226 at 143, 145 and 147 members

On 16 points, the fixed-order conic model excludes normalized, triple-free minimum counterexamples of each of these three sizes for all 19 listed orders. Each of the 57 inputs covers the entire four-set range without distinguishing a particular four-set. MOSEK 12.0.1 returned a primal-infeasibility certificate status for all 57 inputs. COPT 8.0.7 independently reported infeasibility for 38 on the same input hashes. For the remaining 19, COPT reported numerical difficulty both with default settings and with presolve disabled and its primal-dual SDP method selected. The archive retains all floating-point statuses, including the eight MOSEK unknown results that preceded decisive primal-form reruns. [Numerical records](runs.json.gz) · [Coverage and reproduction checker](check.py)

| Members | Four-set counts in every model | Infeasible in both solvers | MOSEK infeasible, COPT numerical |
| ---: | ---: | ---: | ---: |
| 143 | 0–125 | 9 | 10 |
| 145 | 0–127 | 16 | 3 |
| 147 | 0–129 | 13 | 6 |

Each family has an empty set and 17 marked sets. At member count $m$ its residual size is $L=m-18$. In these orders every marked set has more than seven points, so all four-sets are residual. The model recomputes the rank constraints and entropy bound at $L$, uses $L$ in the Gram normalization, and applies the residual degree caps $(m-1)/2-16$ for centers and four fewer for leaves. The star orbits and the local four-set union inequalities depend only on the column order and the small output sets. Each model therefore represents its stated member count directly. [Fixed-order exporter](../../sixteen149/fixed-orders/model.py) · [Local four-set union inequalities](../../sixteen149/local.py) · [Derivation of the degree and entropy bounds](../../../rank-entropy/rank.tex)

Run the first command with standard Python. The second also requires MOSEK Fusion and regenerates every CBF to check its SHA-256. The final command exports the unrestricted one-dimer input at 147 members.

```sh
python3 -B check.py
python -B check.py --rebuild
python -B ../../sixteen149/fixed-orders/model.py one-dimer.cbf 225 0 129 --members 147
```
