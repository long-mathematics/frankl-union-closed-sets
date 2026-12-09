# Global zero-reserve rigidity, and an obstruction to naive quantitative stability

Research continuation, 4 December 2026. These are rigorous structural results;
they do not establish a universal Frankl bound above 0.4.

Notation and the pair-reserve inequalities are as in `pair_reserve.md`. All
entropies are natural. A coordinate is a clone of another if the two bits
are equal almost surely under the original law.

## 1. Exact global rigidity

Let X=(X_1,...,X_n) have any probability law on a finite Boolean cube.
For i!=j and S contained in the other coordinates, let mu_{ij,S} be the law
of the conditional two-bit table

    Law((X_i,X_j) | X_S)

when X_S is sampled under its actual law. Zero-mass conditioning events are
ignored. Let Delta(mu) be the fair-orientation, independent-history reserve
defined in the preceding note.

**Theorem 1.** The following are equivalent:

1. Delta(mu_{ij,S})=0 for every distinct i,j and every S excluding i,j.
2. After identifying global clone coordinates, the remaining nonconstant
   coordinate representatives are mutually independent Bernoulli variables.
   The other coordinates are deterministic.

**Proof.** Fix a pair that is not globally identical. For every S, the
zero-reserve classification in the preceding note says either all
conditional tables have independent coordinates, or all conditional tables
are diagonal. The latter alternative would imply X_i=X_j almost surely
under the original law. Consequently, for every nonclone pair and every S,

    X_i is independent of X_j conditional on X_S.                 (1)

Choose one representative Y_1,...,Y_r from each nonconstant clone class.
For every k, the mutual-information chain rule gives

    I(Y_k ; Y_1,...,Y_{k-1})
      = sum_{j<k} I(Y_k ; Y_j | Y_1,...,Y_{j-1}) = 0,

by (1). Thus the representatives are mutually independent. Deterministic
coordinates do not affect this conclusion. Conversely, conditioning on any
subset of a product of independent clone blocks merely fixes some block
bits. Distinct remaining blocks stay independent, while coordinates within
one block stay identical. The pair reserve therefore vanishes. QED.

It suffices to test every pair after every possible prefix set: allowing all
permutations supplies exactly the subsets S used above. Strict positivity
of the law on the whole cube is not required.

**Corollary 2 (uniform support).** Suppose X is uniform on its finite support
and the condition in Theorem 1 holds. Every nonconstant clone-block bit is
Bernoulli(1/2). Thus, if the support includes a set containing some element,
the maximum point frequency is at least 1/2.

Indeed, the support contains all combinations of the independent
nonconstant block bits. Comparing two support points that differ only in
one block forces its two probabilities to be equal. A deterministic-present
coordinate instead has frequency one. The conclusion does not need union
closure: the zero-reserve condition itself has already forced the support
to be a Boolean cube of clone blocks, with fixed coordinates.

For an arbitrary nonuniform law, the block bits can be biased. Uniformity is
essential: independent presence bits of probability 0.4 on the full cube
have zero reserve everywhere, despite every marginal being 0.4.

## 2. A universal upper bound on the recoverable independent-block reserve

Write total correlation as

    TC(X)=sum_i H(X_i)-H(X).

For fixed two-bit P,Q and independent parent draws X~P,Y~Q, put
A=(X_1,Y_1), B=(X_2,Y_2). Since Z_1=f(A) and Z_2=g(B), conditional data
processing gives

    R12(P,Q)=I(g(B);A | f(A))
        <= I(B;A | f(A))
         = I(B;A)-I(B;f(A))
        <= I(B;A)
         = I_P(X_1;X_2)+I_Q(Y_1;Y_2).                            (2)

**Theorem 3.** For two independent copies of any Boolean random vector X,
any prescribed ordered block partition, and any prescribed order inside
each block, the total improvement obtained by reading each output block
jointly instead of exposing both parent histories one coordinate at a time
is at most 2 TC(X).

This also bounds any average over prescribed orders, including the sum of
the exact pair reserves Delta(mu_j), and therefore the sum of the lower
certificates Psi(mu_j).

**Proof.** Inside a block B, conditional on the preceding parent histories,
the difference between the exact output-block entropy and the one-bit
floor is

    sum_{i in B} I(Z_i ; X_{B,<i},Y_{B,<i} | Z_{B,<i}).

Applying the data-processing argument of (2) to each term bounds this by
TC(P_B)+TC(Q_B), where these are the two conditional block laws. Averaging
the independent histories gives twice the conditional total correlation
of one parent in that block. Moreover,

    sum_B E TC(X_B | X_{preceding blocks})
      = sum_i H(X_i | X_{preceding blocks}) - H(X)
      <= sum_i H(X_i)-H(X)=TC(X).

This proves the assertion. The proof is independent of union closure. QED.

This is an upper bound on the gain from retaining within-block information,
not on the entire output entropy. It does not cover arbitrary dependent
couplings or extra exact-support/insertion inequalities.

## 3. A uniform fixed-layer obstruction

Take n divisible by 5, k=2n/5, and let X be uniform on the k-subsets of [n].
Every point has presence frequency exactly 0.4. This family is **not**
union-closed. Nonetheless it establishes a precise limitation of trying to
turn the zero-reserve theorem into dimension-free approximate stability
without using union closure strongly.

Elementary Stirling asymptotics give

    H(X)=log binom(n,k)=n h(0.4)-(1/2)log n+O(1),
    TC(X)=n h(0.4)-log binom(n,k)=(1/2)log n+O(1).

Hence Theorem 3 implies, simultaneously for all prescribed block partitions
and orders (with arbitrarily large blocks),

    total exact within-block reserve / H(X)
       <= 2 TC(X)/H(X) = O(log n/n) -> 0.                        (3)

The distribution is nevertheless far from the independent product law
with the same marginals: it is that product law conditioned on total weight
k, so their total variation distance is

    1-Pr(Bin(n,0.4)=k) -> 1.

It has no identical nonconstant coordinates. Thus small normalized reserves
do not imply dimension-free total-variation proximity to a product of clone
blocks for general uniform Boolean laws.

All projections onto at most 0.4n coordinates have full-cube support: every
partial word can be completed to weight k. Therefore bounded projection
support tests alone cannot distinguish this family from a union-closed
support. The multiplicities and consistency between projections matter.

### Stronger bound for our explicit polynomial reserve

After any prefix, suppose m coordinates remain and r of their absence bits
are one. The conditional law is another uniform layer. For any remaining
pair,

    a=b=r/m,
    c=-a(1-a)/(m-1),
    alpha=beta=m a(1-a)/(m-1).

Thus, for every conditional table with m>=2,

    c^2 <= 1/[16(m-1)^2],   alpha,beta <= 1/2.

For the law mu of those tables, let C=E c^2. The first term of Psi is at
most 4C. Each of its two Gram determinants is at most C/4, so

    Psi(mu) <= 20C <= 5/[4(m-1)^2].                              (4)

Summing over the successive pairs gives the convenient uniform estimate

    sum_j Psi(mu_j) <= (5/4) sum_{r>=1} 1/r^2 = 5pi^2/24.

Consequently our explicit kappa is O(1/n), even after optimizing over all
prescribed pair orders. Exchangeability makes every such order equivalent.
The exact-reserve bound (3) also allows arbitrary block sizes.

## 4. The same obstruction already satisfies the independent entropy cap

More generally, take a fixed presence density p in (psi,1/2), where
psi=(3-sqrt(5))/2, and uniform fixed-weight layers of density p. If Z is the
union of two independent samples and L=|Z|, then symmetry gives

    H(Z)=H(L)+E log binom(n,L)
        <= log(n+1)+n h(E L/n)
         = log(n+1)+n h(2p-p^2).

Also log binom(n,pn)>=n h(p)-log(n+1). Because p>psi implies
2p-p^2>1-p, entropy symmetry and monotonicity give

    h(2p-p^2)<h(p).

It follows that H(Z)<H(X) for all sufficiently large n. Thus these
non-union-closed uniform laws satisfy the same global independent-union
entropy upper bound used for a union-closed family, as well as every exact
independent-block comparison, while retaining point frequency p.

This is a rigorous no-go for obtaining a constant greater than psi using
only that independent global entropy cap plus arbitrary independent-block
readings. It is **not** a no-go for the paper's common-prefix conditional
budgets, dependent couplings, ordered insertions, or exact union closure.
Those additional ingredients are precisely what the layer example omits.

## 5. Meaning for a target above 0.4

The quantitative corollary in the preceding note would force p>0.4 if one
could produce a paired order with

    kappa > 1-(3/5)phi = (7-3sqrt(5))/10
          = 0.02917960675006309... .                             (5)

For genuine uniform union-closed families with all frequencies at most 0.4,
no lower bound of this strength has been proved. The exact rigidity theorem
identifies what happens at zero, but the uniform-layer obstruction proves
that a dimension-free step cannot follow from zero classification and
continuity alone. A successful theorem must use uniformity and exact union
closure together, and must exclude layer-like global consistency despite
locally full supports and negligible normalized independent-block reserve.

## 6. Why total correlation plus global Reimer is still insufficient

Reimer's theorem does give a substantial extra restriction on a genuine
uniform union-closed family. If all its presence frequencies are at most
p<1/2, then the decreasing function h(t)/t and Reimer's inequality imply

    sum_i h(p_i) >= [h(p)/p] sum_i p_i
                 >= [h(p)/(2p log 2)] H(X).

Thus

    TC(X)/H(X) >= h(p)/(2p log 2)-1.

At p=0.4 the right side is 0.213688243068336... . However, large total
correlation, uniformity, and absence of exact clones still do not force a
positive dimension-free independent-block reserve. The following precise
countermodel also defeats projection-support tests on a linear number of
coordinates. It is not union-closed.

**Theorem 4.** For all sufficiently large m divisible by 10, there is a
uniform Boolean law X on 2m coordinates such that:

* Every coordinate has presence frequency exactly 0.4.
* No two coordinates are clones, and TC(X)/H(X) tends to 1.
* Its support satisfies Reimer's average-size inequality.
* Every projection onto at most m/10 coordinates has full-cube support, so
  every such projection is union-closed and satisfies Reimer's inequality.
* The total exact independent-block reserve divided by H(X) tends to zero,
  uniformly over all prescribed ordered block partitions and internal
  orders. The global independent-union entropy cap H(X union Y)<=H(X) also
  holds for large m.

**Construction and proof.** Let L be the layer of all 2m/5-subsets of [m],
N=|L|, and d=m/10. We construct a permutation tau of L which fixes all but
exponentially few of its points and set

    F={(x,tau(x)):x in L},     X uniform on F.

For each partial assignment on at most d of the 2m coordinates, choose two
previously unused layer points u,v: u matches all assigned coordinates in
the first half, and v matches all assigned coordinates in the second half.
Transpose u and v in tau. The resulting row (u,v) realizes that assignment.
There are at most

    T=sum_{s<=d} binom(2m,s) 2^s
      <= (d+1) exp(m B),
    B=2h(1/20)+(log 2)/10=0.4663452047477397...,

assignments to handle. Every relevant completion class in L has at least

    binom(9m/10,3m/10)
      >= exp(m A)/(9m/10+1),
    A=(9/10)h(1/3)=0.5728627514653315...,

points. Thus the choices can be made greedily with distinct unused u,v,
since A>B. For an exact check, A-B is

    (1/10)log[3^9 19^19/(2^47 5^20)]>0.

The permutation moves at most 2T points. Since
N>=exp(m h(0.4))/(m+1), its exceptional probability epsilon satisfies

    epsilon<=2T/N=exp(-Omega(m)),

as h(0.4)-B=0.2066664622615168...>0. The latter strict inequality is also
equivalent to the integer comparison 19^19>2^45 3^6 5^10.

Both halves have exactly the uniform layer marginals because tau is a
permutation. Full-cube two-coordinate projections exclude exact clones.
Furthermore,

    H(X)=log N,
    TC(X)=2m h(0.4)-log N,
    every support point has size 4m/5.

Consequently TC/H tends to 1, and Reimer's numerical inequality holds
comfortably: (1/2)log_2 N<=m/2<4m/5.

Compare X with X0=(U,U), for U uniform on L. Their total variation distance
is at most epsilon. For X0, any independent-block reading is exactly a
reading of the original layer after repeated coordinates are removed: a
repeat has already been determined by a preceding parent coordinate, and
its output is either already known or repeats an output in the current
block. Thus every total reserve for X0 is at most 2TC(U)=O(log m).

This remains true up to o(1) for X, uniformly over all readings. One explicit
continuity bound is as follows. For n coordinates, each averaged block
reserve is a difference of conditional entropies of deterministic functions
of the independent parents. For two parent laws at total variation distance
at most delta<=1/2, the entropy continuity inequality on an alphabet of
size at most 2^(2n) bounds the change in each conditional entropy by

    2[2n delta log 2+h(delta)].

There are at most 2n such conditional-entropy terms in a complete reading,
so the total-reserve change is at most

    4n[2n delta log 2+h(delta)].

Here n=2m and delta<=2epsilon; this bound tends to zero exponentially.
The strict independent-union entropy gap for the original layer in Section
4 is linear in m, while the corresponding output entropy changes by o(1).
This also proves the claimed independent-union entropy cap. QED.

The first-half projection of F is exactly L, and this projection violates
Reimer's inequality for large m. Therefore Theorem 4 does not rule out a
bridge using Reimer on genuinely all projections, nor a quantitative
reduction of near-clone coordinates which preserves the necessary closure
and uniformity information. It does rule out a bridge based only on global
Reimer, exact-clone removal, and projection tests up to five percent of the
ground-set dimension. Such a bridge must retain large-scale consistency.

## Primary reference for Reimer

David Reimer, *An Average Set Size Theorem*, Combinatorics, Probability and Computing (2003), https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/an-average-set-size-theorem/88D85977CB6F33F1FED3827D995E09DD.
