# An inverse-theorem route: quantized posteriors and robust entropy transport

Research note, 4 December 2026. The results proved below supply a concrete
inverse-to-contradiction bridge for the union-closed problem. They do not
establish the required inverse classification or a universal bound above
0.4. Natural logarithms are used throughout.

## 1. What is transferable from the new Littlewood proof

Alsalem introduces H_f(s)=s integral log(1+|f|^2/s^2), whose logarithmic-scale
integral is pi times the Fourier L1 norm. Theorem 3.1 turns bounded localized
maximal H_f, together with approximation to an indicator transform, into
approximation by a bounded signed sum of progressions. The proof separates
structured heavy classes from a small Fourier-L4 residual, annihilates the
heavy classes with finitely many difference operators, and combines
near-orthogonality with integer coefficients to force a contradiction.
Theorem 3.15 gives an exceptional set of size N^eta; Corollary 3.17(a)
produces an actual approximating set. Further stability and finite-defect
analysis yield the sharp theorem.

The useful architecture is a localized inverse theorem followed by a
robust transfer from verified structured models. No relevant Fourier-norm
hypothesis has been proved for union-closed entropy extremizers; additive
progressions also need not respect union. The coefficient 4/pi^2 in the
Littlewood result is unrelated to a Frankl frequency constant.

Primary source: Abdulaziz E. Alsalem, *A Proof of the Inverse and Strong
Littlewood Conjectures*, arXiv:2612.03970v1, December 2, 2026,
https://arxiv.org/pdf/2612.03970 . The brief summary above is not a full
independent verification of the new preprint.

## 2. Uniformity gives exact posterior quantization

Let X be uniform on a nonempty family F of Boolean words. Fix a coordinate
i and write p=P(X_i=1). Given all other coordinates, the remaining fiber
has one or two words, so

    Q=P(X_i=1 | X_{-i}) belongs to {0,1/2,1}.                 (1)

If F_0 and F_1 are the two outside-coordinate slices and
m=|F_0 intersect F_1|, N=|F|, then

    P(Q=1/2)=2m/N,
    H(X_i|X_{-i})=(2m/N) log 2.                             (2)

For p<=1/2, m<=pN, and therefore

    I(X_i;X_{-i}) >= h(p)-2p log 2,                         (3)
    Var(Q) >= p(1/2-p).                                    (4)

The second bound follows pointwise from Q^2>=Q/2. For general p replace
p on its right by min(p,1-p). Both inequalities are sharp: uniformity on
the five words {000,001,010,011,100}, using either coordinate of frequency
2/5, gives p=2/5, P(Q=1/2)=4/5 and Var(Q)=1/25.

In particular, at p=0.4 the unavoidable information is at least

    h(0.4)-0.8 log 2 = 0.11849392256... nats,

and the unavoidable posterior variance is at least 0.04.

### Exact energy along any reveal order

Reveal the other coordinates in an arbitrary order j_1,...,j_{n-1}, and
let Q_t=P(X_i=1|X_{j_1},...,X_{j_t}). This is a Doob martingale from p to Q.
At step t and a prefix history, put

    b=P(X_{j_t}=1|history),
    c=Cov(X_i,X_{j_t}|history).

The conditional variance of its increment is c^2/[b(1-b)], interpreted as
zero at b=0 or 1. Orthogonality of martingale increments gives

    sum_t E[c_t^2/(b_t(1-b_t))]
       = Var(Q)
       >= p(1/2-p),                 when p<=1/2.             (5)

The entropy chain rule likewise gives

    sum_t I(X_i;X_{j_t}|X_{j_1},...,X_{j_{t-1}})
       = I(X_i;X_{-i})
       >= h(p)-2p log 2.                                    (6)

Thus uniformity forces a definite amount of covariance energy and
information across the reveal scales. This is a precise analogue of an
integer-valued constraint which an inverse theorem could exploit.

It is not yet usable entropy expansion. The energy can be spread among
many scales, or occur where a union hides the parent information. Uniform
fixed-size layers exhibit this obstruction: the final posterior is fully
determined, but independent block reserves divided by input entropy tend
to zero. Near-clone examples show why a covariance-to-expansion conversion
must also retain the exact global support.

## 3. Robust transport of a structured model's entropy gain

Let Q be uniform on a family G of size M, and P uniform on a family F of
size N, on the same Boolean ground set. Suppose

    delta=TV(P,Q)<1/4.

For uniform supports,

    delta=1-|F intersect G|/max(N,M),
    (1-delta)<=N/M<=(1-delta)^(-1).                          (7)

There is a Markov channel K from G to F coupling the uniform laws such that
a Q-draw changes with probability exactly delta. Take any self-coupling
pi of Q. Apply K independently to its two parents, conditional on them.
Call the transported parents A',B', and write U=A union B, U'=A' union B'.
Then A',B' have marginal P and

    TV(Law(U),Law(U'))<=2delta.                              (8)

### All the useful coupling properties survive

**Proposition 1.** This transport has the following properties.

* Mutual information contracts: I(A';B')<=I(A;B).
* A symmetric coupling remains symmetric.
* Positive covariance control is preserved with the same rho. Precisely,
  if for every f,

      0<=Cov(f(A),f(B))<=rho Var_Q(f),

  then the same inequalities hold for A',B' under P.
* Complete positivity is preserved. A mixture of conditional iid laws
  becomes a mixture of their channel images.
* The ordinary matrix rank does not increase, since pi'=K^T pi K.

**Proof.** For an observable f on F put g(a)=E[f(A')|A=a]. Conditional
independence of the two channel uses gives

    Cov(f(A'),f(B'))=Cov(g(A),g(B)).

The assumed bounds and Var_Q(g)<=Var_P(f), by conditional expectation,
prove covariance control. Data processing proves the mutual-information
claim. Applying K to every factor in a nonnegative rank-one decomposition
proves complete positivity; the matrix identity proves the rank claim.
The two parent changes each have probability delta, which proves (8) by
the union bound. QED.

### A dimension-free entropy loss

Suppose now F is union-closed. Then U' has at most N possible values,
while U has at most M^2. Their combined output alphabet has size at most
N+M^2. Entropy continuity and (8) give, for M>=2,

    H(U') >= H(U)-h(2delta)-2delta log(N+M^2-1).              (9)

Consequently, any model coupling with gain g=H(U)-log M must obey

    g <= h(2delta)+2delta log(N+M^2-1)+log(N/M)              (10)

if F is union-closed. Since N<=M/(1-delta)<=M^2 for delta<1/4 and M>=2,
a convenient sufficient condition for contradiction is

    g > h(2delta)+2delta(2log M+log 2)-log(1-delta).           (11)

The coefficient depends on log M, not on the number of ground-set
coordinates. The estimate is therefore invariant under arbitrary clone
inflation or other injective union-preserving embeddings of the model.

In particular, if model gains satisfy g>=gamma log M, any approximation
with limsup delta<gamma/4 is excluded for sufficiently large M. Errors
delta=o(1) are more than sufficient for any fixed gamma>0.

### The correlation-penalized objective has no additional lambda loss

For lambda>=0 define

    Lambda_lambda(P)=max_pi [H(A union B)-lambda I(A;B)],
    Psi_lambda(P)=Lambda_lambda(P)-H(P).

Since the parent mutual information contracts under transport, (9) gives

    Psi_lambda(P) >= Psi_lambda(Q)
      -h(2delta)-2delta log(N+M^2-1)-log(N/M),               (12)

provided F is union-closed. For such F the left side is at most zero.
There is no extra lambda-dependent error term. The same transport also
works when the chosen model coupling is subject to the optional rho, CP,
or rank restrictions in Proposition 1.

Without union closure, one still has a two-sided continuity statement with
the larger combined alphabet bound N^2+M^2; the special bound in (12) uses
union closure only to reduce the target output alphabet.

## 4. An explicit robust exclusion above 0.4

Take G to be the 4001-subsets of a 10000-element ground set. Couple two
uniform parents by choosing their joint coordinate counts uniformly with

    (n00,n01,n10,n11)=(4600,1399,1399,2602).

Each parent has size 4001 and the union has size 5400. Permutation symmetry
makes both parent marginals uniform and makes the union uniform on the
5400-layer. Put

    M=binom(10000,4001),
    E=10000!/(4600!1399!^2 2602!).

At lambda=1/10 the penalized gain is exactly

    g_lambda=log binom(10000,5400)+(1/10)log E-(6/5)log M.

Rational logarithm enclosures in the verifier certify g_lambda>80 nats.
This witness was developed in the preceding tensor-capacity analysis; the
new result here is its robust transfer.

For delta<=1/400, log M<=10000log2 makes the right side of (11) less than

    h(1/200)+(20001/200)log2-log(399/400)<70.

**Corollary 2.** No uniform union-closed family can be within total
variation 1/400 of the uniform 4001-layer on 10000 coordinates. The same
conclusion holds after any injective union-preserving embedding, including
arbitrary cloning of coordinates.

The contradiction has a certified margin exceeding 10 nats in the
penalized entropy objective. This is a theorem about a structurally
specified neighborhood, not a universal Frankl bound of 0.4001.

## 5. The precise inverse theorem still needed

Suppose one could prove the following OR-compatible inverse statement:
every large uniform candidate family with maximum frequency at most
0.4+eta and nonpositive entropy certificates is o(1) in total variation
from a model class whose members admit couplings with

    H(A union B)-lambda I(A;B)-H(A) >= gamma H(A),

for fixed eta,gamma>0. Equations (11)--(12) would then contradict union
closure. An asymptotic classification would suffice: tensor powers of a
finite union-closed counterexample preserve its maximum frequency and
make its cardinality arbitrarily large.

The model class cannot be assumed to consist only of independent clone
cubes. Fixed-size layers and near-clone constructions demonstrate the
need to retain global count constraints. Products of layer blocks are
one already analyzable class; no theorem here says that all low-frequency
entropy extremizers resemble them.

An actual approximation with symmetric difference at most N^eta, eta<1,
would have delta<=N^(eta-1), hence would be ample for the transfer bound.
This explains exactly what the error quality in a Littlewood-style inverse
theorem could buy. It does not supply the missing Fourier hypothesis,
identify arithmetic progressions with union-compatible models, or prove
the inverse statement.

## Appendix: a recoverable common label is cheaper than its full entropy

Let L=f(X) partition a uniform input law into conditional laws P_l. Couple
two parents by choosing the same L, then choosing any self-coupling pi_l
inside that fiber. For U=A union B, define

    g_l=H(U|L=l)-H(P_l).

The exact assembly identity is

    H(U)-H(X)=E g_L-H(L|U).                                (13)

Thus the only unpenalized label loss is its ambiguity after observing the
union. A coordinate-prefix label is recovered from the union of two words
in the same fiber, so its loss vanishes. More generally, a decoder error
epsilon for a label with at most q values gives
H(L|U)<=h(epsilon)+epsilon log(q-1).

For the penalized objective the exact identity is

    H(U)-lambda I(A;B)-H(X)
      =E[H(U|L)-lambda I(A;B|L)-H(X|L)]
        -lambda H(L)-H(L|U),                               (14)

where the expectation on the first line means the average fiber score.
Here L must be a deterministic label of each parent. It cannot be silently
replaced by an unobserved latent variable with different information.

If the parents are independent within each fiber, put
C=TC(X|L)=sum_i H(X_i|L)-H(X|L) and
p_i(l)=P(X_i=1|L=l). Data processing of relative entropy gives
TC(U|L)<=2C. Substitution into (13) yields the useful sufficient criterion

    H(U)-H(X) >= sum_i E[h(2p_i(L)-p_i(L)^2)-h(p_i(L))]
                    -C-H(L|U).                            (15)

Its scalar gain is negative at p=0.4, so (15) alone is not the required
improvement. The exact assembly identity remains available for stronger
dependent couplings on structured fibers.
