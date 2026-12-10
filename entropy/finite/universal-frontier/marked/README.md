# Compressed incidence columns and marked rows

A counterexample of least size, with the fewest distinct nonzero columns at that size, can be compressed upwards without changing its size or losing strict failure. Each point then has at most one strict successor in the inclusion order of its incidence column. Thus each component consists of a center with its leaves, or a single isolated point. A row containing a leaf necessarily contains the center. If a selected row contains a center and omits a leaf of that center, adjoining that leaf also gives a selected row, by stability of the compression. [Normalization and residual-degree bounds](../../rank-entropy/rank.tex) · [Audit of the compression](../../fourteen/context/frankl_restrictions.md)

The component sizes form an integer partition of the ground size $n$. If $M_i$ is the union of the rows omitting $i$, it is a member and omits exactly those points whose columns are contained in the column of $i$. A center of a component of size $s$ has marked row of size $n-s$. A leaf has marked row of size $n-1$. The remaining mark is the top. This determines all marked sets in any labelled representative of the partition. A part above $n-3$ would give a mark of size below three, which cannot contain the more than $m/2$ rows omitting its associated point at the sizes considered here.

## The LP for an order

Start with the ordered rank-pair model and the archived entropy and Gram inequalities. Fix the number of marks at each rank to the counts prescribed by the partition. If this LP survives, use one variable $v_o$ for the number of selected residual sets in each orbit $o$ of upper sets under the symmetries of the order. Its bounds are zero and the size of the orbit. An upper set on a component of size $s$ either misses the center, in which case it is empty, or contains the center and some number of the $s-1$ leaves. For a given number of such leaves, choose their labels with a binomial coefficient. Permuting components of equal size gives the multinomial factor in the orbit size.

The marked rows, empty row and residual rows are disjoint. The $v_o$ sum to the appropriate residual count $F_a$ in each rank $a$. If $R_o$ represents its orbit, the ordered residual-to-marked pair count satisfies

$$
W_{abu}=\sum_{o:\,|R_o|=a}v_o\,\big|\{M:\ |M|=b,\ |R_o\cup M|=u\}\big|.
$$

The coefficient is constant on the orbit. This uses the actual marked sets in the partition. A relaxation that knows only their sizes loses this incidence information.

Finally, average over automorphisms of the order. The mean indicator on orbit $o$ is $v_o/|o|$. Union with a marked set, or adjoining a missing leaf to a selected set containing its center, forces its output set. The mean on the target is therefore at least the mean on the source. Orbit equivalence is used for the means only. It imposes no symmetry on the putative family. For $m=2t+1$, the residual degree of any point is at most $t-n$, and a leaf has the stronger bound $t-n-4$. Sum these inequalities over interchangeable points. [Residual bounds](../../rank-entropy/rank.tex) · [LP builder](profiles.py)

## Runs and scope

The fifteen-point calculation at size 151 uses the independently established bounds of 23 through 32 four-sets in the normalized triple-free branch. The marked-row LP excludes 169 of the 172 partitions. The remaining three are $(3,2,1^{10})$, $(2,2,1^{11})$ and $(2,1^{13})$. The conic-assisted calculation excludes the two endpoint four-set counts across all partitions and excludes the three surviving partitions throughout the remaining interval. The one-triple case was eliminated by five Gurobi checks on the size of its maximal avoiding set, and higher triple counts have exact rank certificates. Together these exclusions give the **computer-verified lower bound of 153 members on fifteen points**. [Four-set bounds](../../fifteen/anchor-cases/README.md) · [Five conic-assisted certificates](../../fifteen/solver/conic.md) · [Triple-count cases](../../fifteen/integer-ranks/README.md)

The saved runs record Gurobi 14.0.0 statuses for each successive LP. Status 2 means the projected counts are feasible, and status 3 means infeasible. The runner uses one solver thread. The inventory checker tests that every partition is present once and that every case has a verdict. The numerical leaves can be solved again with the LP builder. [Saved statuses](runs.json.gz) · [Coverage checker](check.py)

```sh
python3 -B check.py
python -B profiles.py 15 151 0
python -B profiles.py 17 137 0
python -B profiles.py 18 137 1 --seconds 30
```
