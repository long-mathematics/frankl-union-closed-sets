# Feedback from the residual error of a union-count certificate

Fix a point i and a dictionary of distinct known members containing i.
For a member C, let d_C count the rows containing C. Write b_C=d_C and
G_CD=d_(C∪D). These are the inner products of the containment indicators
in the counting inner product on the actual family.

The known degree bound is

\[
d_i\ge Q_{\mathcal L}=b^{\mathsf T}G^{-1}b.
\]

The indicators are independent. Evaluate them on the dictionary members
in an inclusion-compatible order to obtain a unit triangular matrix.
Thus G is positive definite.

## Adding one join

Let H be a distinct known join containing i, put g_C=d_(C∪H), and
write h=d_H. The enlarged Gram matrix is

\[
\begin{pmatrix}G&g\\g^{\mathsf T}&h\end{pmatrix}.
\]

The Schur complement is positive. Block inversion gives the exact gain

\[
\boxed{
Q_{\mathcal L\cup\{H\}}-Q_{\mathcal L}
=\frac{(h-g^{\mathsf T}G^{-1}b)^2}
       {h-g^{\mathsf T}G^{-1}g}.
}
\]

This is also the squared correlation of the present approximation error
with the part of the new indicator orthogonal to the old dictionary,
divided by that indicator's squared norm. It is strictly positive when
that residual correlation is nonzero.

For a proposed vector of count data, this quantity identifies a useful
next join. The resulting coefficients can be fixed as rational numbers
and exported through the always-valid inequality

\[
d_i\ge2\sum_C a_Cd_C-\sum_{C,D}a_Ca_Dd_{C\cup D}.
\]

The last inequality holds for every rational vector a. Its proof is
the pointwise inequality 2f−f²≤1 on the i-containing slice, with
f equal to the weighted sum of the dictionary indicators.

## Finite exactness and its scope

Use all minimal members containing i as anchors. Their containment
events cover the i-containing slice. Inclusion–exclusion therefore
represents that slice indicator in the span of all anchor-join indicators.
The full dictionary is exact.

An inclusion-minimal expression of a join using ell anchors gives each
anchor a private point. Its 2^ell−1 nonempty subjoins are distinct members
containing i. Consequently every join has a representation using at most
floor(log2(d_i+1)) anchors. This is the exactness bound already proved in
the repository.

Thus the residual-error update supplies a concrete way to expand a
dictionary towards that complete representation. It is exact for a fixed
family's known counts. Enumerating candidate anchors or obtaining their
counts in an unknown counterexample can still be expensive. The argument
does not provide a complexity bound for the unrestricted conjecture.

The independent verifier checks every update and final equality for all
121 nonempty union-closed families on three points, comprising 324 active
columns and 408 updates. It uses exact fractions.

The underlying event-union inequality and join-order bound are in the
[repository's union-count note](https://github.com/long-mathematics/frankl-union-closed-sets/tree/main/research/potential-capacity/union-counts).
