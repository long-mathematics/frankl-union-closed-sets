# Antichain order on 17 points at 147 members

Six conic inputs exclude the triple-free antichain case for a normalized smallest counterexample with 17 points and 147 members. COPT 8.0.7 returned infeasible on every input. MOSEK 12.0.1 independently returned a primal-infeasibility certificate status and primal-infeasible problem status on each of the same six inputs. These are numerical conic exclusions. [Saved statuses and SHA-256 digests](runs.json.gz)

Let $q$ be the residual four-set count. Removing the empty set and 18 marked rows leaves $L=128$ ordinary rows. The marked rows are all 17 coatoms and the top, so all four-sets are ordinary. Each point occurs in at most 73 members, of which 17 are marked. The residual degree cap is therefore 56. At $q=0$ the ordinary rank model suffices. At $q\ge1$ choose one four-set $A$; all its placements are equivalent under permutation of the 17 singleton stars. [Rank model](../../ground19/ground19.py) · [Pointed model](../anchor.py)

The pointed model counts residual rows of rank $a$ by their intersection size $t$ with $A$. A row gives one actual partner of the specified rank and intersection, and its union with $A$ has rank $a+4-t$. For a fixed exterior there are at most $\binom4t$ input rows giving that union. Each distinct four-set partner contributes two ordered pairs to the global four/four count, whereas the anchor paired with itself contributes one. The chosen anchor supplies an additional harmonic layer, with its original rank-four marked-partner coordinates repurposed only after removing their old zero contributions. The original family mass and marked counts stay fixed.

The six disjoint intervals are $q=0$, $1$–$15$, $16$–$19$, $20$–$23$, $24$–$30$, and $31$–$128$. The integer count bounds also restrict the products between $q$ and the other rank populations. On the wider interval $16$–$23$, MOSEK returned optimal for the fractional relaxation. Splitting at 19 gave explicit infeasibility on each side. The model uses degree-deficit entropy and the exact small-output profiles for ranks four through six. [Output multiplicities](../../output_entropy.py) · [Coverage checker](check.py)

Run the first command with standard Python. The second uses MOSEK Fusion to regenerate the six exclusion inputs and the wider-interval control and compare each SHA-256 digest.

```sh
python3 -B check.py
python -B check.py --rebuild
```
