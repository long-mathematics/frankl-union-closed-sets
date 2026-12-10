# A marked Gram model independent of the list of star orders

The triple-free exclusions on 18, 19 and 20 points at 141 members also hold in a smaller conic relaxation. It uses a variable for each unordered pair of marked ranks and has no variables indexed by a column order. COPT 8.0.7 reported infeasibility on all three inputs. MOSEK 12.0.1 independently reported primal infeasibility on the 18-point input. The model also excludes the 17-point, 143-member triple-free case using COPT. [Exporter](model.py) · [Four solver records](runs.json.gz)

| Points at 141 members | Count variables with order selectors | Count variables with marked moments | Linear rows with marked moments |
| ---: | ---: | ---: | ---: |
| 18 | 6,014 | 1,610 | 7,838 |
| 19 | 8,128 | 1,898 | 9,215 |
| 20 | 10,972 | 2,218 | 10,746 |

Write $s_b$ for the number of marked sets of rank $b$. The distribution of the union of two ordinary marked sets depends only on $s_b,s_c,s_bs_c$. Two distinct nontrivial omitted star blocks are disjoint. The only nondiagonal intersecting omissions consist of a star and one of its leaves. The integer histogram formula therefore gives every entry in the marked Gram block as a linear function of the counts and their product moments $Q_{bc}$. A genuine family supplies $Q_{bc}=s_bs_c$. This permits the following restrictions without selecting a star partition. [Histogram formula and conditional Gram theorem](../zero18/conditional-gram.md)

* The sum of $Q_{bc}$ over $b$ is $(n+1)s_c$. Multiplying the bound on space occupied by nontrivial stars by $s_c$ gives $\sum_{b\le n-2}(n-b)Q_{bc}\le ns_c$.
* For distinct nontrivial star sizes $n-b$ and $n-c$, the presence of one star of size $n-c$ leaves room for at most $\lfloor c/(n-b)\rfloor$ stars of size $n-b$. Thus $Q_{bc}\le\lfloor c/(n-b)\rfloor s_c$. For integer $s_c$ and integer $h$, $(s_c-h)(s_c-h-1)\ge0$ gives a linear lower bound on $Q_{cc}$.
* The same star-space constraint holds after multiplying by the number of residual rows of each rank. These products with marked counts are exactly the sums of residual–marked pair variables over union size. Occupancy, center degrees and leaf degrees give further bounds. For each harmonic degree the exporter imposes the joint residual–marked Gram condition using these variables and the histogram formula.

The number of additional marked moment variables grows quadratically in the ground size. The 18-point, 143-member relaxation admitted a fractional optimum in COPT. Further order and four-count information excluded that case. [18-point subdivision](../next-zero18/README.md)

Run `python3 -B check.py` to enumerate the physical marked-pair histograms on all eligible orders in the table, compare sample harmonic entries with direct vector products and check the solver records. Run `python -B check.py --rebuild` with MOSEK Fusion to regenerate all four inputs and verify their hashes. [Checker](check.py)
