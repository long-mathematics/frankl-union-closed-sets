# Two additional routes: determinant and conditional coupling

Research draft for independent review, 10 December 2026. A [later construction](../../density/determinant-obstruction/README.md) disproves the main determinant inequality. The universal entropy-expansion question remains open.

## 1. A regular obstruction to an auxiliary determinant inequality

Use the notation of [the determinant note](../../density/frankl_determinants_and_union_roots.md): for A⊆D in F, m_A(D)=|{B:A∪B=D}|, μ the Möbius function, K_A=∑ μ(A,D)^2/m_A(D), Δ=∏K_A. Put q_A(D)=m_A(D)/m. The determinant bound 0<Δ≤1 is known in that note. The target Δ≥m^{m−2d}, d=max degree, would imply Frankl.

The intermediate sufficient inequality ∑H(q_A)≤(1/2)∑log(mK_A) fails even for regular separating families. Start from a k-cube, replace each coordinate by b≥3 clones, and add every co-singleton of the expanded U. The resulting family is regular with n=bk, m=2^k+bk and d=2^{k−1}+bk−1.

For k=6,b=4, the verifier constructs the 88 rows, computes all fiber sizes and Möbius coefficients directly, and checks
```math
E=H(A\cup B\mid A)-\frac1{2m}\sum_A\log(mK_A)
=0.009041771457869\ldots>0
```
for independent uniform A,B. Its strict sign is equivalent to the exact rational comparison
```math
\prod_A(m/K_A)^m>\prod_{A,D}m_A(D)^{2m_A(D)}.
```
It does not disprove the main determinant inequality.

For fixed b and k→∞ the same discrepancy is positive eventually. Write M=2^k; for an old row A containing a whole blocks (a<k), put l=k−a, v=2^a, w=v+ba. The old proper upper rows have fiber size v, top has size w, and the bl co-singletons containing A have fiber size one. Their Möbius values are the ordinary Boolean values on old proper rows, −1 on the co-singletons if l=1 and zero otherwise, and b−1 at top if l=1, (−1)^l otherwise. Hence
```math
K_A=(2^l-1)/v+\frac{(b-1)^2\mathbf1_{l=1}+\mathbf1_{l>1}}{w}+b\mathbf1_{l=1}.
```
At top K=1/m; each co-singleton has K=1/d+1/(m−d). Compared with the old cube, whose sum of log K_A is zero, the k rows with l=1 add k log M+O_b(k), and the bk co-singletons add −bk log M+O_b(k). All other log corrections sum to O_b(k): for l≥2 the relative difference from M/v² is −bav/(Mw), bounded in magnitude by bk/M. Thus
```math
\sum_A\log K_A=(1-b)k^2\log2+O_b(k).
```
The old-cube sum of fiber terms v log v over all rows is M²k log2/2. The old rows' top-fiber enlargement contributes bM(k²+k)log2/4+O_b(Mk), by summing a² over the cube. The Taylor remainder is bounded by O_b(k²(3/2)^k), since the second derivative of x log x is 1/x. The bk new rows each contribute m log m+O(m). Substitution into
```math
mE=\tfrac12(m\log m-\sum_A\log K_A)-m^{-1}\sum_{A,D}m_A(D)\log m_A(D)
```
gives mE=(b−2)k² log2/4+O_b(k). The common frequency tends to one half from above. E is additive under disjoint Cartesian products, since both conditional union entropy and the normalized logarithmic determinant are additive. No universal additive constant in the normalized intermediate inequality can repair it.

## 2. Möbius matching

For every A choose an upper member D_A with μ(A,D_A)≠0 minimizing δ(A)=|U\D_A|. The row-dependent determinant identity from the determinant note gives
```math
\det[\mathbf1_{A\cup B=D_A}]_{A,B}=\prod_A\mu(A,D_A)\ne0.
```
A nonzero permutation term yields a permutation σ with A∪σ(A)=D_A. Summing set sizes,
```math
2\sum_A|A|\ge mn-\sum_A\delta(A),\qquad
p\ge\tfrac12-\frac{\sum_A\delta(A)}{2mn}.
```
In particular the conjecture follows if μ(A,U)≠0 for every A. A hypothetical frequency deficit ε forces mean δ(A)≥2εn.

The exact product formula Δ(F^r)=Δ(F)^{r m^{r-1}} also shows that a uniform asymptotic bound
```math
\log\Delta(F)\ge(m-2d)\log m-o(m\log m)
```
on regular families would imply the exact determinant target by taking powers. The error must be uniform as m grows (or vanish along the powers of each fixed family). Controlling zero Möbius intervals remains open.

## 3. Optimal scalar conditional coupling and entropy profiles

Let h be binary entropy, D binary relative entropy, and 1−1/√2≤p<1/2. Put
```math
c(p)=\max\left\{\frac{\log2}{-\log p},\frac{\log2}{-2\log(1-p)}\right\}.
```
For two Bernoulli means a,b, choose the union probability u in [max(a,b),min(1,a+b)] nearest to 1/2. Then
```math
\log2-h(u)\le c(p)[D(a\Vert p)+D(b\Vert p)]. \tag{1}
```
If the interval contains 1/2 this is immediate. If a+b=s<1/2, convexity gives D(a||p)+D(b||p)≥2D(s/2||p). The function 2cD(s/2||p)−D(s||1/2) is concave in s: its second derivative is c/[s(1−s/2)]−1/[s(1−s)]≤0 because c≤1. Its endpoints are nonnegative by the definition of c and positivity of divergence. If s=max(a,b)>1/2, use cD(s||p)−D(s||1/2), again concave because c≤1, and its endpoint values. The two choices a=b=0 and a=1,b=p give the two lower bounds on the coefficient, so (1) is sharp.

For any law X of Boolean vectors of common marginal p, reveal coordinates in order and set e_i=H(X_i|X_{<i}). At each pair of histories of two copies, apply (1) with their respective conditional means. This defines a sequential self-coupling with exact marginals. Conditioning on both histories only lowers the entropy of each union bit relative to conditioning on the output history, and E D(a||p)=h(p)−e_i. Consequently
```math
H(X\cup Y)\ge\sum_i[\log2-2c(p)(h(p)-e_i)]_+.
```
This guarantees strict expansion if the right side exceeds ∑e_i. Dropping the positive parts gives
```math
H(X\cup Y)-H(X)\ge n(\log2-h(p))-(2c(p)-1)\mathop{\mathrm{TC}}\nolimits(X).
```
For example, at p=0.4 it suffices that TC(X)/n<0.03925498294 nats. The total-correlation corollary for uniform regular union-closed families is weaker than Reimer's average-size bound. The entropy-profile form is potentially useful for nonuniform projections and conditional laws.

The criterion is not universal: uniform two-subsets of a five-set fail its strict-expansion test, but coupling two such sets with exactly one common point yields uniform three-subsets. Mixing that coupling equally with the diagonal gives a uniform output on all twenty two- and three-subsets, with gain log 2. Blockwise coupling can outperform a coordinatewise floor.

A general strict-expansion self-coupling theorem for nonconstant laws with every marginal below half would suffice for Frankl, as discussed in [Peng's preprint](https://hexagonmath.org/2612.00255v1). The full theorem is not established here.
