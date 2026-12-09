# Tensor products, Boolean consistency, and simultaneous union signals

Research note, 4 December 2026. This note proves several constraints and
barriers relevant to a proposed universal Frankl bound above 0.4. It does
not prove such a bound or exclude the paper's actual survival witness.

All entropies use natural logarithms. A "controlled coupling" below is a
symmetric coupling J of a finite law P with itself such that, for every f,

    0 <= Cov_J(f(X),f(Y)) <= rho Var_P(f),  0<=rho<=1.

## 1. Exact tensorization: unrestricted cross-copy optimization gives no gain

For a finite Boolean law P define

    Gamma_rho(P) = max_J H(X union Y),

where the maximum ranges over all controlled couplings, without a
coordinatewise Gram restriction or any restriction on auxiliary signals.
The feasible set is compact and contains the independent coupling.

**Theorem 1.** For arbitrary finite Boolean laws P and Q,

    Gamma_rho(P tensor Q)=Gamma_rho(P)+Gamma_rho(Q).             (1)

The same statement holds for any fixed binary operation acting separately
on the two factors.

**Proof.** Project an admissible coupling of P tensor Q to either factor.
Taking f to depend only on that factor shows the projected coupling is
controlled at the same rho. Entropy subadditivity then gives the upper
bound in (1).

For the lower bound, take a product of maximizing factor couplings. Their
self-adjoint Markov operators have constant eigenvalue 1 and all
nonconstant eigenvalues in [0,rho]. The product operator has product
eigenvalues, so every nonconstant eigenvalue is still in [0,rho]. The
product coupling is admissible and its output entropies add. QED.

In particular, optimizing even arbitrary cross-copy couplings of P^m
cannot improve Gamma_rho(P^m)/H(P^m). Plain tensor powering therefore
cannot improve a normalized constant of this whole-output method.

The upper-bound argument is stronger than the product statement: if a
correlated law on m factors has marginal P on every factor, every globally
rho-controlled self-coupling has output entropy at most m Gamma_rho(P).
Thus conditioning a tensor power onto an exact empirical type with the same
one-factor marginal does not evade this particular upper bound.

### The sequential version

The same exact tensorization holds when the objective is the best ordinary
sequential floor, optimized over reading orders and controlled couplings
whose next-parent marginals, given both prefixes, equal their respective
one-sided posterior rates. A product source's projected coupling has this
property: average the full-prefix conditional marginal over the other
factor's histories. Conditioning on full parent histories can only lower
each output-bit entropy compared with conditioning on the histories of its
own factor. This proves the upper bound; product couplings give equality.

### What an untwisting transfer would have to change

Li's tensor untwisting lemma retains a shared outer tensor structure under
asymptotic restriction. It does not contradict (1): the tensor operations
there are not constrained to preserve the distinguished probability basis,
the input marginals, or the controlled-coupling feasible set.

For Frankl, any genuine gain must change the observable or exploit exact
support and joint-realization information which a one-copy scalar entropy
functional discarded. The following constraints do precisely retain such
information, though their sufficiency for a universal improvement is open.

## 2. An explicit Boolean consistency cut stronger than covariance PSD

Let B_1,...,B_d be jointly defined Boolean signals on the same probability
space. They need not be independent, and for this section they need not be
coordinates or homomorphisms. Write

    p_i=E B_i,    m_ij=E B_i B_j,    S=sum_i B_i.

Since S is integer-valued, for every integer k,

    (S-k)(S-k-1)>=0.

Taking expectations yields the linear moment inequality

    2 sum_{i<j} m_ij - 2k sum_i p_i + k(k+1) >= 0.             (2)

Equivalently, if delta is the fractional part of E S,

    Var(S) >= delta(1-delta).                                 (3)

The usual covariance PSD condition supplies only Var(S)>=0. Equation (2)
therefore retains Boolean information lost by a second-moment PSD test.
It holds for every subset of the signals and after replacing any selected
signal B_i by its complement 1-B_i.

### A sharp obstruction at frequency 0.4

For three signals with p_1=p_2=p_3=2/5, (2) with k=1 gives

    m_12+m_13+m_23 >= 1/5.                                   (4)

Consider instead the proposed pair data m_ij=1/25 for every i!=j. Every
two-bit table is valid:

    (P00,P01,P10,P11)=(6,9,9,1)/25.

The covariance matrix has diagonal 6/25 and off-diagonal -3/25. Its
eigenvalues are 0,9/25,9/25, so it is positive semidefinite. The augmented
moment matrix of 1,B_1,B_2,B_3 is also positive semidefinite. Nevertheless,
the proposed pair sum is only 3/25, violating (4) by 2/25.

An exact Farkas certificate makes the impossibility especially transparent:
for every three-bit law,

    P000+P111 = 1-(p_1+p_2+p_3)+(m_12+m_13+m_23).              (5)

The proposed data would force P000+P111=-2/25.

The bound (4) is sharp. Give each singleton word probability 4/15 and each
weight-two word probability 1/15; give 000 and 111 probability zero. Then
all three means are 2/5 and all three pair intersections are 1/15.

This is a concrete obstruction to simultaneously realizing scalar signal
profiles. It is not a claim that the published survival witness has these
particular pair moments.

### Shared-prefix conditioning

Equations (2) and (5) hold conditional on every positive-probability shared
prefix H=h. They can then be averaged. The sharper conditional form is

    Var(S|H=h) >= frac(E[S|H=h]) (1-frac(E[S|H=h])).            (6)

Conditional frequencies need not satisfy the original global cap 0.4. The
number 1/5 in (4) applies when the three means under the law being tested
are exactly 2/5; it cannot be inserted blindly into arbitrary prefix fibers.

## 3. The full finite Boolean realization hierarchy

Write y_T=E product_{i in T} B_i, with y_empty=1. For disjoint sets P,N,

    sum_{T subset N} (-1)^|T| y_{P union T} >= 0              (7)

is the probability that all signals in P are one and all signals in N are
zero. At full degree d, these inequalities are necessary and sufficient:
the 2^d complete atom probabilities are given by this Mobius transform.

For a partial set of moments, the exact finite diagnostic is a linear
program with atom weights w_b>=0, b in {0,1}^d, total mass one, and the
specified moment equations. Equations (2), (4), and (7) are inexpensive
explicit cuts and, in the example above, give an exact infeasibility
certificate without solving an LP.

Keeping all moments up to a chosen degree and all associated cylinder
inequalities gives a finite consistency relaxation. Agreement on small
scopes need not imply a common full law, so exactness is only asserted at
the full scope under consideration. The previous near-clone construction
shows why no unproved fixed-scope sufficiency should be assumed.

## 4. Triangle unions impose additional exact support identities

Now let A,B,C be set-valued random variables on one common probability
space, with no independence assumption yet, and define

    U=A union B,    V=B union C,    W=C union A.

Then

    U union V = U union W = V union W = A union B union C.     (8)

At a single coordinate let a,b,c be the parents' absence bits and let
u=ab, v=bc, w=ca be the outputs' absence bits. Pointwise,

    uv=uw=vw=uvw=abc.                                       (9)

Thus 110,101,011 are forbidden absence-output patterns. The allowed
patterns are 000,100,010,001,111. Equivalently, the three presence-output
bits cannot have exactly one one. The complements of U,V,W have equal
pairwise intersections: they form a three-petal sunflower, with possible
empty petals.

These restrictions add information beyond Boolean realizability and PSD.
Three independent fair output bits are a valid common Boolean law and
satisfy every Boolean moment inequality, but their pair moment 1/4 differs
from their triple moment 1/8, contradicting (9).

For any additional common signal event E, (9) also implies

    E[1_E uv]=E[1_E uw]=E[1_E vw]=E[1_E uvw].                (10)

Such multiplied identities retain consistency with all other auxiliary
signals. At finite degree they can be imposed for all cylinder multipliers
within the chosen scope.

## 5. Independent parents give a full joint-moment formula

Suppose A,B,C are iid with a common law mu. For a coordinate set S write

    chi_S(A)=1{A avoids every coordinate in S},
    q_S=E chi_S(A),    q_empty=1.

The key algebraic property is chi_S(A union B)=chi_S(A)chi_S(B).
For arbitrary coordinate sets I,J,K,

    E[chi_I(U) chi_J(V) chi_K(W)]
      = q_{I union K} q_{I union J} q_{J union K}.             (11)

**Proof.** Regroup the product of the six parent characters into

    chi_{I union K}(A) chi_{I union J}(B) chi_{J union K}(C)

and use independence. QED.

This is simultaneous consistency across every designated signal and every
output. It is much stronger than matching separate one-signal averages.
For example, E chi_I(U)=q_I^2 and

    E[chi_I(U)chi_J(V)]=q_I q_J q_{I union J}.

The formula also applies to any fixed collection of Boolean characters
which multiply under union, such as coordinate absences or avoidance of a
set of coordinates. It does NOT automatically apply to arbitrary Boolean
auxiliary flags: those must first be shown to obey the same homomorphism
identity.

### Conditional and nonidentical parents

If the parents are conditionally iid within a shared-prefix fiber H=h,
replace every q by q^h in (11). On averaging, the correct expression is

    E_H[q^H_{I union K} q^H_{I union J} q^H_{J union K}],       (12)

not the product of the three unconditional means. If three conditionally
independent parents have different prefixes h_A,h_B,h_C, use their
respective three conditional moment functions in the three factors.
Without the relevant conditional independence, only identities (8)--(10)
are asserted.

### A precise finite diagnostic

Fix d selected characters. If their full input moment function q is given,
then (11) specifies every joint moment of the 3d triangle-output bits.
Mobius inversion on these 3d bits gives their unique atom distribution.
It must be nonnegative and supported on (9). Any proposed output-profile
moments can be compared with it directly.

If only selected output moments are prescribed, introduce atom weights
v_{u,v,w} on the allowed triangle patterns (at most 5^d atoms), impose
nonnegativity and total mass one, and add (11) for each requested triple
I,J,K, together with the proposed profile constraints. With q fixed this
is an LP with explicit rational coefficients whenever q is rational.

If q itself is unknown, the right side of (11) is cubic in unknown moments.
One must retain that polynomial consistency or justify a relaxation. It is
not an LP merely because new names are assigned to the products. A useful
first test is the linear Boolean-completion LP from Section 3; stronger
tests can fix candidate q, or use a polynomial/moment formulation.

When q comes from an actual input law, its genuine iid triangle law always
passes these tests. A rejection would therefore have to concern the
additional scalar output profiles being required simultaneously, not the
triangle identity in isolation. No such rejection of the paper's concrete
witness has been established here.

## 6. Triangle entropy and the information cost of shared alignment

For independent parents A,B,C, the same triangle has the stronger entropy
constraint

    I(U;V)+I(U;W)+I(A;B|U) <= H(U).                         (13)

Indeed, U-B-V and U-A-W are Markov chains. Data processing bounds the two
output mutual informations by I(U;B) and I(U;A), respectively. Since U is
a deterministic function of independent A,B,

    I(U;A)+I(U;B)=H(U)-I(A;B|U).

In fact the exact nonnegative-gap decomposition is

    H(U)-I(U;V)-I(U;W)-I(A;B|U)
      = I(U;B|V)+I(U;A|W).                                (14)

For iid parents the output law is exchangeable, so (13) implies
2I(U;V)+I(A;B|U)<=H(U). These inequalities use joint source independence,
not merely independent parent pairs or covariance PSD.

For example, take independent fair bits A,B and let C=A xor B. Every pair
of parents is independent, but their three union outputs are identical:
U=V=W=A union B. They are nonconstant, so the inequality
I(U;V)+I(U;W)<=H(U) fails. This illustrates why pairwise prescriptions do
not justify an independent-source triangle calculation.

If the parents are conditionally independent given a shared prefix or
alignment label L, the valid averaged statement is

    I(U;V)+I(U;W)+I(A;B|U,L) <= H(U)+I(U;L).                (15)

To prove it, apply (13) in each fiber. Use
I(U;V)<=I(U;L)+I(U;V|L), and similarly for W, then
H(U|L)+2I(U;L)=H(U)+I(U;L). The extra information term is necessary:
when A=B=C=L, the parents are conditionally deterministic and hence
conditionally independent, while both sides of (15) equal 2H(L).

Thus a common alignment label cannot be treated as free entropy. The
relevant charge can be its actual output information I(U;L), rather than
the cruder H(L).

For completeness there is a dependence-cost variant for arbitrary joint
parents. Define the dual total correlation

    DTC(A,B,C)=H(AB)+H(AC)+H(BC)-2H(ABC).

Then

    I(U;V)+I(U;W)+I(A;B|U) <= H(U)+DTC(A,B,C).              (16)

Data processing bounds I(U;V) by I(U;B)+I(A;C|B), and bounds I(U;W) by
I(U;A)+I(B;C|A). The sum
I(A;B)+I(A;C|B)+I(B;C|A) is DTC, which proves (16). This may be useful
when different controlled pair couplings are to be realized within one
joint construction: their joint source dependence must be accounted for.

## 7. Non-Shannon entropy and the remaining research target

Once four or more auxiliary variables have a common classical realization,
non-Shannon constraints may strengthen an entropy-only relaxation. For
example, the Zhang--Yeung inequality is

    2 I(C;D) <= I(A;B)+I(A;CD)+3 I(C;D|A)+I(C;D|B).

Its conditional-copy proof is a mathematically precise way to retain
additional compatible auxiliary information. No useful quantitative gain
for the present survival model is proved by merely appending this known
inequality. Noncommutative/quantum replacements also cannot be assumed to
preserve the commuting Boolean realization needed in Sections 2--5.

The concrete next theorem to seek is a realization obstruction: under a
frequency cap p<=0.4+eta, show that profiles making all scalar budgets
noncontradictory cannot simultaneously satisfy (2), (7), (10), and (11)
for an appropriate collection of actual coordinate characters, together
with the paper's entropy and support constraints. The present note supplies
exact constraints and counterexamples to weaker consistency notions. It
does not establish that obstruction or a universal constant eta>0.

An actual visible Boolean law automatically satisfies the Boolean moment
cuts; the published construction is not excluded merely by relabeling
these as new constraints. The realization question must require all the
entropy profiles simultaneously and enforce the frequency cap on every
coordinate, including private coordinates used to encode hidden states.
A low-frequency public signal with an unrestricted private encoding is
not yet a candidate uniform union-closed counterexample.

## Primary sources and provenance

* Baitian Li, *Semidirect sums of tensors and the matrix multiplication
  exponent*, ECCC TR26-298, Theorem 2.1:
  https://eccc.weizmann.ac.il/report/2026/298/download/ . This is the precise
  untwisting result motivating the comparison; its algebraic operations
  are not identified here with probability-preserving operations.
* R. Dougherty, C. Freiling, K. Zeger, *Non-Shannon Information Inequalities
  in Four Random Variables*, Theorem 1 and Copy Lemma 2:
  https://arxiv.org/pdf/1104.3602 .

The tensorization proof, Boolean certificates, and triangle moment
derivations are given in full above. They are elementary consequences of
their stated assumptions; no literature-priority claim is made.
