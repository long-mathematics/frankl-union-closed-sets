# Boolean cube density, determinants and union roots

The [3/50 preprint](https://hexagonmath.org/2612.08301v1) proves a strict majority at this density except for the family of all unions of blocks of a partition. The result extends to increasing weights. [Paper and exact verification](../research/frequency/shadow-density/)

The earlier [8/25 research draft](../research/frequency/cube-density/) gives a strict majority down to density 8/25, except for the whole cube and the family defined by equality of a single pair of bits. The proof uses two fixed-dimensional interval checks and is awaiting independent review.

The earlier [density manuscript](frankl_density.pdf) proves Frankl’s conjecture for a union-closed family $\mathcal F$ with nonempty union of size $n$ whenever

```math
|\mathcal F|\ge \frac{17}{48}\,2^n.
```

The argument controls the odd Fourier levels by rounding the even part of a Boolean function to a quadratic polynomial. It applies antipodal isoperimetry to both the intersection and the union of a set with its antipode. The two external inputs to the proof are [Karpas, Theorem 1.3](https://arxiv.org/abs/1708.01434) and [Ellis and Leader, Theorem 2](https://arxiv.org/abs/1609.04270). The final inequality follows by recursion on a continuous triangle. No enumeration is needed for this proof.

The [first-level Fourier correction to Ellis–Leader](b-correction/) would give a separate proof at one third. Combining antipodal reflection with Parseval and edge-count parity [proves it through dimension seven](b-correction/seven/). On the eight-cube every positive singleton correction is covered, and the [balanced calculation](b-correction/seven/joint/) leaves fifteen sizes. The [binary pullback argument](b-correction/seven/pullbacks/) covers functions of at most six independent parities in any dimension. The note also proves a structural case of unbounded Fourier rank, gives the finite gain from deleting the empty member, and tests which rooted-shadow constraints can improve the argument below one third.

The [source](frankl_density.tex) and the [alternate proof at density 91/256](alternate/proof91.pdf) ([source](alternate/proof91.tex)) are available for independent review. The alternate proof uses a finite interpolation table. The Agentic Information Theory project reports the earlier threshold $1/2-1/200000$ using Karpas’s shadow bound. Its December 6 review identifies a gap in a separate claim that would avoid Karpas’s bound. [December 5 argument](https://github.com/gokhanmergen/agentic-information-theory/blob/69b81459c51ad0c666d8dce087d526c36ea815c0/attempts/union-closed-sets-conjecture/2026-12-05-gemini-4-neon-explicit-dense-frankl.md) · [December 6 review](https://github.com/gokhanmergen/agentic-information-theory/blob/69b81459c51ad0c666d8dce087d526c36ea815c0/attempts/union-closed-sets-conjecture/2026-12-06-claude-opus-5-5-referee-dense-frankl.md)

The final scalar comparison is sharp at $17/48$. An explicit sequence of dyadic pairs approaches the threshold from below and violates the required scalar inequality at every step. Whether union-closed families realize those pairs remains open. [Derivation](scalar-sharpness.md)

Asaka-Astronage’s working note gives the same half-frequency conclusion at density at least $127/256$. Karpas had previously proved such a threshold strictly below $1/2$ without giving an explicit margin. [Asaka-Astronage](https://github.com/Asaka-Astronage/frankl-union-closed/blob/f6c5304624a72fa9197aeb635c99405a8d496ed9/working-notes/karpas-density/README.md) · [Karpas](https://arxiv.org/abs/1708.01434)

## Determinants and union roots

Write $N=|\mathcal F|$ and let $d$ be the largest number of members containing a single element. The following notes assume $\varnothing\in\mathcal F$.

* [Determinants, union entropy and finite convolution roots](frankl_determinants_and_union_roots.md) defines a Gram determinant $\Delta$ using the Möbius function and the sizes of the fibers of union. The upper bound $\Delta\le1$ holds at all densities. The proposed lower bound $\Delta\ge N^{N-2d}$ would imply Frankl’s conjecture. The note establishes it for up-sets with the empty set added. A five-cycle defeats the simpler unweighted estimate.
* [The half-density argument](frankl_determinant_half_cube.md) proves the determinant lower bound for $N\ge2^{n-1}$. The unrestricted inequality is false.
* The [binary affine construction](determinant-obstruction/README.md) disproves the general determinant bound on a separating, point-transitive family. The normalized determinant loss can stay bounded away from zero even as all point frequencies tend to half from above. [Exact checks](determinant-obstruction/checked.txt)
* [Uniform union roots](frankl_uniform_union_roots.md) studies when the union of $k$ independent samples from a common law is uniform on the family. For $k\ge3$ this forces each atomistic principal ideal to be Boolean. Sections 9–12 develop the consequences for pairs of ideals. The separate construction in Part I concerns the frequency of an entire minimal member and requires independent review.

The [determinant continuation](../entropy/face-compression/other-routes.md) proves a Möbius matching bound and gives a regular separating obstruction to the intermediate conditional-entropy comparison. The separate affine construction above addresses the main determinant bound directly.

## Reproduce the checks

Run these commands in this directory with Bash, Python 3.10 or newer, and GCC with C++17. Leave Python assertions enabled. Each comparison is silent on success.

```bash
set -euo pipefail
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 verify_density.py | diff -u density_checks.json -
python3 alternate/verify91.py | diff -u alternate/proof91checks.json -
g++ -std=c++17 -O3 check_boolean_5.cpp -o "$work/check_boolean_5"
"$work/check_boolean_5" | diff -u boolean_5.csv -
python3 frankl_determinant_check.py --cyclic | diff -u determinants.txt -
```

* [Exact arithmetic](verify_density.py) checks the constants and tests the recursion at [66,049 rational grid points](density_checks.json). The grid is a regression test. The [alternate verifier](alternate/verify91.py) reproduces the [finite table](alternate/proof91checks.json).
* [Five-bit enumeration](check_boolean_5.cpp) checks all 1,610,324,760 functions in the mean range of Theorem 2 up to negating the output. The [counts](boolean_5.csv) use 16 times the sum of influence and absolute singleton coefficients. All 720 equality cases have vanishing singleton coefficients.
* [The determinant checker](frankl_determinant_check.py) enumerates families up to relabeling through five points, then families invariant under a fixed cycle on six, seven and eight points. The [census](determinants.txt) records zero failures of the proposed weighted inequality in those classes. Omitting `--cyclic` runs only the first seven output lines.

To reproduce the submission PDF, run `pdflatex -halt-on-error frankl_density.tex` twice. The alternate manuscript builds with `(cd alternate && tectonic proof91.tex)`.
