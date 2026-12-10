# Sharp marked-element frequency bounds for seven systems of triples

Let \(T\) be one of the systems below on \(U=\bigcup T\). Among all finite union-closed families \(F\) containing the triples as actual members, on any larger finite ground set, consider
\[
p(T)=\inf_F \max_{i\in U}\frac{|\{A\in F:i\in A\}|}{|F|}.
\]
Only the marked points in \(U\) count toward this maximum. In particular, the upper constructions say nothing against Frankl's conjecture on the full ground set.

| Label | Marked triples | Exact infimum | Positive integer weights in label order | Threshold |
|---|---|---:|---|---:|
| P1 | 123 | 4/9 | 3,3,3 | 4 |
| P2 | 123 345 | 23/47 | 25,25,41,25,25 | 69 |
| P3 | 123 345 567 | 233/469 | 102,102,195,140,195,102,102 | 466 |
| P4 | 123 345 567 789 | 1093/2189 | 164,164,328,244,389,244,328,164,164 | 1093 |
| D2 | 123 124 | 27/55 | 31,31,24,24 | 54 |
| D3 | 123 124 356 | 278/559 | 111,111,127,74,68,68 | 278 |
| D4 | 123 124 356 678 | 2171/4345 | 630,630,819,420,502,672,336,336 | 2171 |

## Verification

Run `python3 -IB verify_local.py` with Python 3.10+ and the accompanying `certificates` directory. The checker uses only standard-library integer and rational arithmetic. It requires assertions enabled. Each mask uses bit \(i-1\) for vertex \(i\).

## Lower bound

Write \(G\) for the family of unions of members of \(T\), including the empty union. Fixing the exterior part of a set in \(F\) gives a fibre \(H\subseteq 2^U\). Each nonempty fibre is union-closed, is closed under adjoining any member of \(G\), and contains \(U\). Its indicator variables \(x_A\) satisfy
\[
\sum_{A\subseteq U}\left(\sum_{i\in A} w_i-z\right)x_A \ge 0
\]
by the certificates described below. Here \(w_i\) are the tabulated weights and \(z\) is the threshold. Summing over the fibres gives the bound \(p(T)\ge z/\sum_i w_i\).

Each leaf of a certificate fixes some singletons as present and others as absent. The checker verifies that these cases partition all possible singleton membership patterns. It forces every nonempty union of present singletons, with any member of \(G\) adjoined. For each row \((m,Z,B,X)\), any member of \(X\) forces \(Z\) by adjoining a member of \(G\), and every two distinct members of \(X\) have union \(B\). Consequently
\[
x_Z+(|X|-1)x_B-\sum_{A\in X}x_A\ge0.
\]
Indeed, examine whether zero, one, or at least two members of \(X\) occur. The checker scales the claimed inequality by a positive integer, subtracts nonnegative integer multiples \(m\) of these rows, and bounds the residual by independently minimizing over each remaining binary variable. The resulting lower bound strictly exceeds minus the scale. Integrality of the unscaled sum proves the claim. This verification permits rounded multipliers without any floating-point assumptions.

## Sharpness

For each \(J\subseteq U\), put \(H_J=\{g\cup a:g\in G,\ a\subseteq J\}\). These families are union-closed and stable under adjoining members of \(G\). The table `CASES` in the checker lists pairs of integer masses and masks \(J\). Normalize by total mass and distribute each entry uniformly over the indicated permutations preserving \(T\). For each resulting term \(j\), of rational mass \(\lambda_j\), use the uniform distribution on its relabelled family \(H_j\). The checker verifies that this mixture has marginal exactly \(z/\sum_i w_i\) at every marked vertex.

To realize the limiting frequencies, choose positive integer multiplicities \(N_j\) proportional to \(\lambda_j/|H_j|\), and multiply them all by a common integer tending to infinity. Take disjoint exterior blocks \(B_j\) of sizes \(N_j+1\) with union \(E\). Use exterior part \(\varnothing\) with fibre \(G\), and exterior part \(E\) with fibre \(2^U\). For term \(j\) use \(N_j\) more exterior parts, each consisting of \(E\setminus B_j\) together with one member of a chain of nonempty proper subsets of \(B_j\) of sizes \(1,\ldots,N_j\). Use fibre \(H_j\) on each. Unions within the chain stay in the chain, unions across distinct chains have exterior part \(E\), and adjoining the base fibre preserves each fibre. The resulting family is union-closed and contains the original triples. The two fixed fibres contribute negligible mass in the limit. This proves the reverse inequality for the infimum.
