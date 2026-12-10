# Universal lower bound of 143 members

**Every counterexample to Frankl’s conjecture has at least 143 distinct sets.** This is a computer-verified lower bound using the reproduced fourteen-point theorem. The triple-free part uses numerical conic infeasibility. Every new exclusion involving a triple has an integer certificate. [Fourteen-point proof replay and assumptions](../../fourteen/README.md) · [Earlier universal lower bound of 141](../README.md#excluding-139-members)

Choose a counterexample with the fewest members and then the fewest distinct nonzero incidence columns. At 141 members the earlier proofs cover at most seventeen columns, and the prefix verification rules out twenty-one and above. The table exhausts the three remaining ground sizes. At this size, triples are pairwise disjoint, so there can be at most six. [Seventeen points and smaller grounds](../sixteen151/seventeen141/README.md) · [Prefix verification](../prefix/README.md) · [Disjointness of triples](../../fourteen/context/frankl_restrictions.md)

| Points | Triple-free column orders | Exactly one triple, possible sizes of the largest disjoint member | Two or more triples |
| ---: | --- | --- | --- |
| 18 | 41 excluded by counting, 340 together in one solver input | 8–15, all 8 excluded exactly | 2–6, all excluded exactly |
| 19 | 41 excluded by counting, 445 together in one solver input | 8–16, all 9 excluded exactly | 2–6, all excluded exactly |
| 20 | 41 excluded by counting, 582 together in one solver input | 8–17, all 10 excluded exactly | 2–6, all excluded exactly |

In a triple-free normalized minimum, the union of all rows omitting a specified point contains at least 71 family members. An omission on at most seven points holds at most 65, counting the empty set and all subsets of ranks four through seven. This explains the first 41 exclusions on each ground. For the other orders, the model keeps the pair counts of the marked rows for each possible order. Selecting any actual order gives its exact marked Gram matrix. Allowing convex combinations retains every candidate and makes one solver input sufficient per ground. The model also counts unions of four-sets and the rows forced by adjoining leaves of the compressed stars. MOSEK 12.0.1 and COPT 8.0.7 returned explicit primal infeasibility for each of the three inputs, with one solver thread per run. [Conditional Gram theorem](zero18/conditional-gram.md) · [Triple-free model](zero18/model.py) · [18-point records](zero18/runs.json.gz) · [19- and 20-point records](zero/runs.json.gz)

With exactly one triple, its largest disjoint member generates eight forced rows when united with subsets of the triple. Conditioning on the size of that member covers every column order at once. With multiple triples, the union-completion and rank-count arguments also avoid order enumeration. Gurobi found integer multipliers and the checker replays the resulting contradictions. [One-triple proofs](one-triple/README.md) · [Multiple-triple proofs](multiple/README.md)

An inclusion-minimal row cannot be the union of two other rows. Deleting it from a 142-member failure therefore preserves union closure. Every point still occurs at most 70 times among the remaining 141 members, giving the excluded odd size. This proves the bound for any ground size. The next possible odd sizes through 149 are 143, 145 and 147 on 17–20 points, and 149 on 17–21 points, for a total of 17 ground-size/member-count pairs. [Frontier toward universal 151](../README.md#what-universal-151-would-require)

## Reproduction

From this directory run the first command with Python assertions enabled. It checks the earlier prefix thresholds, replays the integer certificates, reconstructs the partition inventories and validates both engines’ archived verdicts on identical inputs. The second command also rebuilds the three primary conic inputs using MOSEK Fusion and compares their SHA-256 digests. [Combined checker](check.py) · [Independent 18-point subdivision](zero18/README.md)

```sh
python3 -B check.py
python -B check.py --rebuild
```
