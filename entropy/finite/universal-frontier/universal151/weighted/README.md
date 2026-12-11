# One weighted input per ground for the non-antichain orders

At 149 members, one conic input covers the 172 remaining non-antichain orders on 18 points and a second covers the 234 on 19 points. COPT 8.0.7 and MOSEK 12.0.1 each reported primal infeasibility on both inputs. The 19-point MOSEK run with presolve disabled returned unknown before a second configuration gave a decisive verdict. The archive retains both runs. [Numerical records](runs.json.gz) · [Order and hash checker](check.py)

## Give the empty member weight two

Let $L=149-n-2$, $k=74-n$ and $q=L-k$. The original residual law puts unit weight on each of $L$ ordinary rows. Restore the empty set as an atom of weight $c=2$, giving total input weight $N=L+c$. The family still consists of 149 distinct members. Write $d_i$ for the number of ordinary rows containing $i$ and let $Z$ be the union of two independent weighted samples.

The scalar chain-rule bound on $N^2H(Z)$ has main term at least
$$
P(q+c)\,[N\log N-c\log c],\qquad P=1.6180339.
$$
Indeed, the absence mass of point $i$ is $q+c+(k-d_i)$, and the sum of the conditional input entropies is $\log N-(c/N)\log c$. The degree correction $4.48\sum_i(k-d_i)$ still applies. Each of the at least two original edges in direction $i$ contributes $2\log2$ to the unnormalized entropy conditional on all other bits. Adding nonnegative mass to either side of a split can only increase its unnormalized entropy. [Scalar and edge arguments](../../universal147/ground18/leaf-entropy.md)

Use the greedy deletion order of the **original** ordinary rows with the two prefix coordinates reserved. Adding an all-zero row keeps every original deterministic-absence class absent at that bit, and preserves or increases the unnormalized entropy of each original split. The same original lower bound on the deterministic-absence correction therefore remains valid in the weighted law. Its calculation uses the original $L,q$ and the original projected cells.

## Reserve one comparable pair

Choose a leaf and its center in the order. Let $a$ be the center’s residual degree and $b$ the leaf’s. The established bounds give $6\le a\le k$ and $2\le b\le a-4$. In the weighted input the three possible patterns have masses $x=(N-a,a-b,b)$. The ordered union masses are
$$
y_0=x_0^2,\quad y_1=(N-b)^2-y_0,\quad y_2=N^2-y_0-y_1 .
$$
Revealing these two bits first contributes their exact union entropy. Replace their charged scalar term by this value and subtract the already charged degree correction $4.48(2k-a-b)$. For each degree pair, the program rounds the output entropy down and the subtracted input entropy up using certified bounds on logarithms. The locked deterministic-absence recurrence stops before including these first two bits, since their projection has at most three rows. [Comparable-pair proof and original recurrence](../../universal147/ground19/README.md) · [Weighted calculation](model.py)

To tighten the recurrence, keep track of the three original prefix cells, of sizes $L-a,a-b,b$. At $s$ remaining bits, projections inside a cell with initial size $h$ occupy between one and $\min(h,2^{s-2})$ patterns. If they occupy $t$ patterns, the number of edges along free directions is at most the original cube-edge bound $V(t)$. Maximize the sum of these three edge bounds over allowed cell sizes with total $L-j$, where $j$ is the number of identifications so far. At least one of the $s-2$ free directions has at most the resulting bound divided by $s-2$. This replaces the unconstrained numerator $V(L-j)$ in the locked recurrence. The checker groups degree pairs by their first integer gain estimate and takes conservative maxima of the three cell sizes in each group. The resulting additional lower bounds, beyond the weighted scalar, the unreserved original correction and the degree term, are **594** on 18 points and **562** on 19 points.

## Count union outputs with the same weights

Every ordinary output gains $2c$ ordered input weight from pairing it with the empty member in either order. The empty output has weight $c^2$. Each marked output keeps its original weight. For a known small-output profile of original multiplicity $w$ use $w+2c$; for a pooled rank $u$ add $2cF_u$ to its ordered pair count. The output entropy identity, summing over nonempty outputs $B$ with weighted multiplicity $w_B$, is
$$
\sum_B w_B\log(w_B/L)
= 2N^2\log N-N^2 H(Z)-c^2\log(c^2)-(L^2+2cL)\log L .
$$
The count and Gram variables continue to describe the original ordinary rows. Only the entropy test uses the new law. [Conic exporter](../../../fifteen/solver/conic_build.py) · [Ordinary output multiplicities](../../universal147/output-entropy.md)

Run these commands with Python assertions enabled. The second command also requires MOSEK Fusion and regenerates the two inputs before checking their SHA-256 hashes.

~~~sh
python3 -B check.py
python -B check.py --rebuild
~~~
