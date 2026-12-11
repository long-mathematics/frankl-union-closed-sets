# Universal lower bound of 149 members

**Every counterexample to Frankl’s conjecture has at least 149 distinct sets.** Start with the previous universal bound of 147 and a minimum counterexample. At 147 members, the sixteen-point and prefix bounds leave 17 through 20 points. The one-triple and multiple-triple certificates exclude all positive triple counts. The broad inputs and the three antichain subdivisions below exclude every remaining triple-free order. At 148 members all point degrees are at most 73 in a strict failure. Deleting an inclusion-minimal member would give a 147-member failure. The proof uses the reproduced fourteen-point theorem and numerical cone infeasibility decisions. [Previous universal bound](../README.md) · [Sixteen-point bound](../../sixteen151/README.md) · [Prefix verification](../../prefix/README.md) · [Positive triple counts](../../sixteen151/structure/disjoint-stars/README.md) · [Multiple triples](../../universal143/interval-multiple/README.md)

The subsequent 149-member exclusion raises the universal lower bound to 151. The case inventories below record the earlier stage of the calculation. [Universal 151 and replay](../../universal151/README.md)

Run `python3 -B check.py` here to replay the case inventory and the existing positive-triple certificates. The optional `--rebuild` regenerates the conic inputs in a MOSEK Fusion environment. [Combined checker](check.py)

At 149 and 150 members, at least **five distinct incidence columns must each occur in exactly 74 sets**. This also applies before compression. [Five-column proof, numerical records and transfer argument](runner-up/README.md)

## Triple-free orders at 147 and 149 members

The broad scan covers nine ground-size and member-count combinations. Each uses two conic inputs for the orders surviving exact packing. The antichain has only singleton stars. Every other order has a comparable leaf and center, whose first two bits increase the entropy lower bound. All inputs use the common degree-deficit bound and the exact small-output multiplicities. [Comparable-pair entropy](../ground19/README.md) · [Packing](../../sixteen151/structure/packing.md) · [Input generator](../ground19/ground19.py)

| Members | Points | Eligible orders | Exact packing exclusions | Non-antichains excluded by broad input | Antichain excluded by broad input |
|---:|---:|---:|---:|---:|:---|
| 147 | 17 | 252 | 130 | 121 of 121 | Open |
| 147 | 18 | 340 | 167 | 172 of 172 | Open |
| 147 | 19 | 445 | 210 | 234 of 234 | Open |
| 147 | 20 | 582 | 321 | 260 of 260 | Yes |
| 149 | 17 | 252 | 130 | 121 of 121 | Open |
| 149 | 18 | 340 | 167 | 0 of 172 | Open |
| 149 | 19 | 445 | 210 | 0 of 234 | Open |
| 149 | 20 | 582 | 321 | 260 of 260 | Open |
| 149 | 21 | 747 | 393 | 353 of 353 | Yes |

“Open” here means the particular broad relaxation returned optimal for its fractional variables. An optimal status for a group does not assert that each of its orders has a feasible individual relaxation. An exclusion requires a strict numerical infeasibility status from MOSEK 12.0.1 or COPT 8.0.7. All 18 solver inputs are reproduced by the checker, including the relaxed feasible controls. The table concerns normalized minimum counterexamples. [Broad receipts](broad.json.gz) · [Broad checker](broad.py)

**The 17-, 18- and 19-point antichains at 147 members are also excluded by subdivisions.** Six four-count intervals suffice at 17 points. At 18 points five inputs suffice, including a split by the entropy of a pair of coordinates. At 19 points six inputs divide by the four-set count, the minimum residual degree, and a lower bound on the entropy of a union projected to two points. The 20-point result needs only the broad inputs. [17-point antichain](anti17/README.md) · [18-point antichain](anti18/README.md) · [19-point antichain](anti19/README.md)

Run these commands from this directory for the archived broad and subdivided numerical receipts. Add `--rebuild` to any command in a Python environment with MOSEK Fusion to regenerate the corresponding CBFs and check their SHA-256 digests. The checks of solver statuses do not rerun the optimizers.

```sh
python3 -B broad.py
python3 -B anti17/check.py
python3 -B anti18/check.py
python3 -B anti19/check.py
```
