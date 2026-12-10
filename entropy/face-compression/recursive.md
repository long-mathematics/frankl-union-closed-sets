# Recursive residual entropy and directional faces

Research draft for independent review, 10 December 2026. All logarithms are natural unless marked otherwise. This note assumes the Chase–Lovett binary entropy inequality ([Corollary 3.2](https://arxiv.org/abs/2211.11689)). The unrestricted conjecture is open.

## 1. Face transport

For a union-closed family F on U with m members, let Q(T,D) consist of the sets T\S for S⊆D⊆T, and let r(D) count its full faces of direction D (r(∅)=m). For any law X supported on F, the union of X with each vertex of a full face Q(T,D) produces exactly Q(X∪T,D\X). Thus
```math
H(X\setminus T)\le H(D\setminus X)+\mathbb E\log r(D\setminus X). \tag{1}
```
Indeed, conditional on the missing directions S, the projected union has at most r(S) possible tops. In particular the cost of the empty missing-direction pattern is Pr(D⊆X) log m, rather than the single-coordinate presence probability of the unit-edge bound.

## 2. Exact residual and projection invariant

Let F be regular and separating (distinct nonzero columns), with common frequency p<1/2. All co-singletons U\{i} belong to F: the union of all sets avoiding i must contain each j≠i, since equal column sizes preclude proper containment between distinct columns. Write S for the shell consisting of the top and these n co-singletons.

Peel disjoint strata A_l of sizes a_l outside S. After t steps, let E_t be the remaining rows, N_t=|E_t|>0, J_t⊆U a nonempty retained coordinate set, G_t=π_{J_t}F and M_t=|G_t|. Let X_t be uniform on E_t, NOT uniform on its projection. With any order of the retained coordinates, put
```math
e_i=H(X_{t,i}\mid X_{t,j}:j\lt i,\ j\in J_t),\quad
L_t=H(X_t\mid\pi_{J_t}X_t).
```
Then ∑e_i=log N_t−L_t. Write
```math
W_{\ell,t}=\frac1{a_\ell}\sum_{A\in A_\ell}\sum_{i\in J_t\setminus A}e_i .
```
Each coordinate is absent in exactly one shell row, so
```math
N_t\Pr(i\notin X_t)=m(1-p)-1-\sum_{\ell=1}^t a_\ell\Pr_{A\sim U_{A_\ell}}(i\notin A).
```
For independent residual parents, the union of the projections has entropy at most log M_t. The binary inequality h(xy)≥(Φ/2)[xh(y)+yh(x)], Φ=(1+√5)/2, applied to independent parent histories, gives
```math
N_t\log M_t\ge\Phi\left[(m(1-p)-1)(\log N_t-L_t)-\sum_{\ell=1}^t a_\ell W_{\ell,t}\right]. \tag{2}
```
This identity of the accounting terms and inequality for their sum hold at every stage; no union closure of E_t is needed.

For the exact recursion, keep f_t(z)=|{A∈E_t:π_{J_t}A=z}|. If the next peeled stratum has counts a_t(z), and J_{t+1}⊆J_t, use
```math
f_{t+1}(w)=\sum_{z:\pi_{J_{t+1}}z=w}(f_t(z)-a_t(z)),\qquad
L_{t+1}=\frac{\sum_w f_{t+1}(w)\log f_{t+1}(w)}{N_{t+1}}.
```
Zero counts contribute zero. Thus projected multiplicities and entropy losses can be maintained exactly without substituting a uniform projected law.

## 3. Credits from assigned faces

Assign each row A of a peeled stratum a full face Q(T_A,D_A) containing A. In G_t the face projects to directions D'_A=D_A∩J_t and top T'_A=T_A∩J_t. Assume all face dimensions are at most b. Put
```math
u_{\ell,t}=\mathbb E_A\Pr(D'_A\subseteq X_t),\qquad
\eta_{\ell,t}=\max_{i\in J_t}\Pr_A(i\in D'_A).
```
Then
```math
\begin{aligned}
W_{\ell,t}\le{}&u_{\ell,t}\log M_t+b\log2\\[0pt]
 &+\log(1+\eta_{\ell,t}M_t\log_2 M_t/2)
 +\eta_{\ell,t}(\log N_t-L_t).
\end{aligned} \tag{3}
```
To prove this, the contribution from J_t\T'_A is bounded by projection entropy by the chain rule. Apply (1) in G_t. For nonempty S, r(S)≤r({i}) for each i∈S, so log r(S)≤log(1+∑_{i∈D'_A}r({i})). Averaging and using Jensen and the edge bound ∑r({i})≤M_t log_2 M_t/2 gives the logarithmic term. The missing-direction pattern has at most b bits; the remaining contribution from T'_A\A is bounded by ∑_{i∈D'_A}e_i, whose average is at most η times the retained entropy.

In a sequence with m=O(n), bounded b, η=O(1/n), M_t→∞, and a fixed number of strata (or aggregate error o(m log M_t)), put κ_t=(log N_t−L_t)/log M_t. Equations (2)–(3) imply
```math
\frac{N_t}{m}\ge\Phi\left[(1-p)\kappa_t-\sum_\ell\frac{a_\ell}{m}u_{\ell,t}\right]-o(1). \tag{4}
```
The main term is the all-present probability of a direction block, potentially much less than a single marginal.

## 4. Disjoint face packings

Suppose a sequence of regular separating counterexamples has n→∞, m/n→c<∞, and a linear number of vertex-disjoint residual faces of fixed dimension b whose direction sets are pairwise disjoint. Peel their vertices as a stratum A. Retain at least one direction of each face in a projection, with M_t→∞. Pass to subsequences on which the following limits exist:
```math
\alpha=\lim n/m,\quad \beta=\lim |A|/m,\quad \rho=1-\alpha-\beta,\quad
\varepsilon=1/2-\lim p,\quad\kappa=\lim\kappa_t .
```
In formulas below p denotes the limiting frequency. Let δ be the limit of p minus the average probability (under the original uniform law) of containing all retained directions of an assigned face.

For distinct selected faces, if each top omits some retained direction of the other, unioning the two corresponding edges yields a square. Each unordered pair of faces gives distinct direction pairs. The total number of squares is at most m(log_2 m)^2/8: the squares using direction i are edges in the lower-endpoint family of i-edges, and summing their bounds r_i log_2 r_i/2 counts each square twice. Thus only o(n²) pairs can omit directions mutually. At least one containment holds for every other pair, and disjoint direction sets ensure it holds at every vertex of the other face. The mean all-present probability in A is at least 1/2−o(1).

The shell contributes α−o(1) to the original all-present probability, since at most b co-singletons can omit a retained direction. Consequently ρu≤p−δ−α−β/2, where u is the limiting residual all-present probability; in particular ρ≥α+2ε+2δ>0. Multiplying (4) by ρ and rearranging gives
```math
(\sqrt5-2)\rho^2+2(1-p)(1-\kappa)\rho
\ge(\alpha+2\varepsilon)(1-\alpha)+2\beta\delta . \tag{5}
```
Without projection κ=1. If the disjoint residual faces cover all directions, β=B/c with B=2^b/b. Dropping the nonnegative terms involving ε and δ yields
```math
(\sqrt5-2)(c-1-B)^2\ge c-1,\qquad
c\ge1+B+\frac{1+\sqrt{1+4(\sqrt5-2)B}}{2(\sqrt5-2)}. \tag{6}
```
The second implication uses c>1+B (positive residual mass). Examples of the necessary limiting ratios:

| b | Lower bound on c (rounded down) |
| ---: | ---: |
| 4 | 11.7473 |
| 5 | 15.1391 |
| 6 | 20.8324 |
| 7 | 30.4561 |
| 8 | 46.9518 |
| 10 | 126.4526 |

These are conditional asymptotic estimates, not a general improvement of the finite lower bound or a proof of divergent sparsity. Large disjoint face packings themselves require many members.

## 5. Near-clone entropy losses

Partition coordinates into blocks and keep one representative per block. Let K_t be the number of residual rows mixed on at least one block. Every nonexceptional row is determined by its projection. Hence the sum of f_t(z)−1 over occupied fibers is at most K_t. Convexity and superadditivity of (x+1)log(x+1) for x≥0 imply
```math
L_t\le\frac{(K_t+1)\log(K_t+1)}{N_t}. \tag{7}
```
For K_t=o(N_t) the loss is o(log N_t); for K_t=O(N_t^a), a<1, it is o(1). If a block D has size b, put δ_D=b^{-1}∑_{i∈D}Pr(i∈X_t)−Pr(D⊆X_t). The mixed-block probability is at most bδ_D, since its contribution to δ_D is the expected fraction present on that event. Small individual errors alone do not imply a small global K_t. See the [compression note](compression.md) for structural ways to avoid charging a union of independent exceptional events.

## 6. Top faces and regular padding

Partition U into g blocks D_j of fixed size b, n=bg. Suppose every top face Q(U,D_j) is present. Their union S_b has 1+g(2^b−1) rows and each coordinate is absent in exactly 2^{b−1} of them. Uniform residual parents after deleting S_b satisfy
```math
N\log m\ge\Phi[m(1-p)-2^{b-1}]\log N .
```
For regular separating counterexample sequences with fixed b and bounded m/n, the shell frequency and p<1/2 force N to be linear in n. The displayed inequality gives liminf m/n≥(3+√5)(2^b−1)/b.

If every residual row is homogeneous on each block, projection onto one representative per block loses exactly r=g(2^b−2) rows, and loses z_i=2^{b−1}−1 omissions of each retained coordinate. Nonexceptional residual rows cannot project onto a shell projection, since a homogeneous row projecting to top or a co-singleton was already in S_b. The projected family is regular with frequency (pm−r+z_i)/(m−r)<p for b≥2, p<1/2. If K residual rows are mixed, choose shell representatives first, then homogeneous residual rows. Now r≥g(2^b−2), z_i≤2^{b−1}−1+K. By the projection criterion in [compression.md](compression.md), a counterexample survives if
```math
K<(g-1)(2^{b-1}-1)+m(1/2-p).
```
Approximate compression need not preserve regularity.

Conversely, assuming the exact regularization theorem in [Peng's preprint](https://hexagonmath.org/2612.00255v1), any counterexample yields regular counterexamples with bounded m/n and arbitrary prescribed fixed minimum directional and residual edge counts. Start with a regular counterexample of common p<1/2, take an r-fold power of size M, and replace each original coordinate by at least two blocks of b exact clones (all clones of a given original coordinate agree on the old rows). Add all top faces on the g blocks. Every old row missing one coordinate of a block misses its entire block, so union closure is preserved. No non-top added row equals an old row, because each original coordinate has at least two blocks. Put T=g(2^b−1). Then
```math
m'=M+T,\quad n'=bg,\quad p'=\frac{pM+T-2^{b-1}}{M+T}.
```
Choose the number of blocks so T/M→s with 0<s<1−2p, possible because the number of original coordinates grows only linearly with r. The family separates by co-singletons, p'→(p+s)/(1+s)<1/2, and m'/n'→B(1+s)/s<∞. Every direction has at least 2^{b−1} edges, including 2^{b−1}−b edges with both endpoints outside the co-singleton shell. Thus a superlinear sparsity theorem for regular separating counterexamples with these fixed edge requirements would suffice. This uses Peng's reported regularization as an external input; its Lean proof is not replayed here.

The padding itself is compressible. Neither choosing b arbitrarily large nor iterating the entropy accounting without a progress theorem yields an unconditional contradiction.
