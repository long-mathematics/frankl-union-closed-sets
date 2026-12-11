# Seventeen points, 145 members, no triples

All 293 normalized column orders are excluded. A largest star of more than nine points rules out 41 orders, since the corresponding omission on at most seven points cannot contain the required 73 members. At zero triples the seven-point capacity is $1+\binom74+\binom75+\binom76+1=65$. One conditional marked-Gram input covers all 251 eligible orders having a nontrivial star. MOSEK 12.0.1 and COPT 8.0.7 both returned explicit primal infeasibility. The earlier single-order input covers the antichain. These are floating-point conic verdicts. [Earlier antichain input](../../universal145/next-orders/README.md) · [Saved records](runs.json.gz)

The common model has $L=126$ residual rows and a residual center frequency cap $k=55$. It evaluates the contribution to entropy of each four-, five- and six-point union output from its exact local profile. Reserving a comparable center and leaf, and accounting for the residual degree deficit, gives an additional entropy lower bound of
$$
\frac{462+4.48(17k-\sum_a aF_a)}{L^2}.
$$
The checker independently recomputes the comparable-pair bound before accepting the records. The 251-order input takes the full range of four-set counts and uses all size-eligible non-antichain orders, including the ones already excluded by packing. [Comparable-pair computation](../ground19/comparable.py) · [Output entropy](../output_entropy.py) · [Exporter](model.py)

## A separate fixed-order check

Earlier packing and conic checks excluded 152 of the 252 size-eligible orders. The independent route covers the remaining 100 orders and all 127 integer values of the four-set count $q$, without the comparable-pair entropy gain. Ninety fixed-order models close using rank, orbit, low-output and leaf-cube restrictions. Two more close with the projection below and integer rank-product bounds. Seven more close using these projections and the refined small-output entropy. This leaves order 289, with three two-point stars and eleven singleton stars. Five grouped windows cover $0\le q\le18$ and $24\le q\le126$ for that order. A fixed-order input closes $19\le q\le23$.

For each harmonic degree $\ell=1,2,3$, partition all $\ell$-point subsets into their orbits under the permutations preserving the stars. For each orbit take the sum of its harmonic vectors. These extra test vectors need not be members of the family. For a residual representative $A$ of rank $a$ and test orbit $O$, the quantity $\sum_{B\in O}g_\ell(a,\ell,|A\cup B|)$ is constant on the orbit of $A$. The fixed-order row populations therefore give its scalar product with the residual layer. Mutual scalar products between test vectors are computed by summing over all orbit pairs. A rational positive-semidefinite pivot test retains independent layers. Each augmented block is a Gram matrix, with the residual vectors scaled by $1/\sqrt{L g_\ell(a,a,a)}$ and test vectors by their own norms. [Harmonic projection](projection.py)

Run the first command with standard Python to check coverage, the comparable-pair constant and the saved solver verdicts. The second regenerates the 106 new CBF inputs and verifies their SHA-256 hashes, including all 105 inputs from the fixed-order route, using MOSEK Fusion. [Checker](check.py)

```sh
python3 -B check.py
python -B check.py --rebuild
```
