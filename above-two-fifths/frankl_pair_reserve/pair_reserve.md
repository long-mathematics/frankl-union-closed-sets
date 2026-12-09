# An explicit two-coordinate reserve for independent unions

Research note, 4 December 2026. This is a proved strengthening of an entropy
inequality. It does not establish a new universal Frankl frequency constant.
The argument below was independently checked algebraically by a second agent.

## 1. Setup and the exact reserve

All logarithms are natural. Let h be binary entropy. Coordinates are **absence
bits**, so taking a union of sets takes the coordinatewise AND of these bits.

Let P be a probability distribution on {00,01,10,11}, and write

    a = P(X1=1), b = P(X2=1), d = P(11),
    c = d-ab, alpha = a-d = P(10), beta = b-d = P(01).

For a second distribution Q, use primed symbols. Independently draw X~P and
Y~Q, and set Z=X AND Y. Its four probabilities are

    (1-aa'-bb'+dd', bb'-dd', aa'-dd', dd').

For 0<a,a'<1, put

    u=beta/(1-a), v=d/a, u'=beta'/(1-a'), v'=d'/a'.

These are the conditional probabilities of the second absence bit given the
first bit is zero or one. Put

    w00=(1-a)(1-a'), w10=a(1-a'), w01=(1-a)a', w11=aa',
    r00=uu', r10=vu', r01=uv', r11=vv'.

The ordinary sequential independent-output floor for order (1,2) is

    U12(P,Q) = h(aa') + sum_{s,t} wst h(rst).

Define the reserve

    R12(P,Q) = H(Z1,Z2) - U12(P,Q).

Equivalently, R12=I(Z2;X1,Y1 | Z1), with P,Q held fixed. Set M=1-aa'.
The exact formula is

    R12 = M h((bb'-dd')/M)
          - w00 h(r00)-w10 h(r10)-w01 h(r01).

Terms with zero weights are zero. The entropy formula defines the continuous
extension to every boundary distribution, including M=0.

## 2. A polynomial lower bound

**Theorem 1.** For all P,Q,

    R12(P,Q) >= 8[c^2 beta'^2 + c'^2 beta^2]
                  + 32[a' c beta' - a c' beta]^2.                 (1)

**Proof.** Binary entropy satisfies h''(x)=-1/[x(1-x)] <= -4. Thus, for
nonnegative weights wi summing to M,

    M h(sum wi ri/M) - sum wi h(ri)
       >= (2/M) sum_{i<j} wi wj (ri-rj)^2.                       (2)

Apply this to the three states 00,10,01. Direct algebra gives respectively

    w00 w10 (r00-r10)^2 = beta'^2 c^2/[a(1-a)],
    w00 w01 (r00-r01)^2 = beta^2 c'^2/[a'(1-a')],
    w10 w01 (r10-r01)^2
       = [a' c beta'-a c' beta]^2/[a(1-a)a'(1-a')].

Use M<=1, a(1-a)<=1/4, and a'(1-a')<=1/4 in (2). This proves (1) in the
interior. Continuity proves all boundary cases. QED.

The coefficient 8 in the first two terms cannot be increased uniformly while
keeping those terms' form. Take Q concentrated on 01 and P with a=b=1/2,
d=1/4+epsilon. Then R12=I_P(X1;X2)=8 epsilon^2+O(epsilon^4), while the first
bracket equals epsilon^2 and the final square vanishes.

## 3. Mixing independent histories and randomizing the order

Let P,Q be independent draws from a common probability law mu on two-bit
distributions. Expectations below refer to one draw P~mu. Define

    C = E c^2,
    A = E alpha^2, B = E beta^2,
    D_beta = C E(a beta)^2 - [E(c a beta)]^2,
    D_alpha = C E(b alpha)^2 - [E(c b alpha)]^2.

Both D terms are nonnegative by Cauchy-Schwarz. Let P^T denote exchange of
the two bit labels, and define

    Delta(mu) = (1/2) E_{P,Q}[R12(P,Q)+R12(P^T,Q^T)].

**Corollary 2.**

    Delta(mu) >= 8 C(A+B) + 32(D_alpha+D_beta)
               >= 4 E c^2 E(alpha+beta)^2.                       (3)

To verify constants, averaging (1) first gives

    E R12 >= 16 C B + 64 D_beta.

Exchange coordinates, add, and divide by two. Finally
alpha^2+beta^2 >= (alpha+beta)^2/2.

**Exact zero-reserve classification.** Delta(mu)=0 if and only if at least
one of the following holds:

1. mu-almost every P has independent coordinates (c=0);
2. mu-almost every P is supported on {00,11} (alpha=beta=0), so the two
   coordinates are identical.

Necessity follows from the last product in (3). For sufficiency, the second
union bit is conditionally independent of the parent first bits in case 1,
and is determined by the first union bit in case 2.

The two alternatives concern the entire conditional law mu. A mixture of
nondegenerate clone tables with independent nonclone tables can have positive
reserve; it is not sufficient that each P individually belongs to one of the
two alternatives.

## 4. A valid strengthened union-closed entropy budget

Let X,Y be independent uniform members of a finite union-closed family, in
absence-bit representation. Fix an ordered partition of coordinates into
pairs and perhaps one singleton. Orient each pair by an independent fair
coin, chosen independently of X,Y. Before pair j, let H_j be one parent's
already read coordinates and let mu_j be the law of

    P_j = Law(next pair | H_j)

under that parent's history distribution. The two parent histories are
independent and identically distributed, hence P_j,Q_j are independent
draws from mu_j. The set of coordinates preceding the pair does not depend
on the orientation inside that pair.

Let U_sym(P,Q)=[U12(P,Q)+U12(P^T,Q^T)]/2 and let Psi(mu) be the first
right side of (3). Then

    sum_j { E_{P,Q~mu_j} U_sym(P,Q) + Psi(mu_j) }
       + [the ordinary singleton floor, if any]
       <= H(X) = log |F|.                                       (4)

Proof: the output history is a function of both parent histories, so

    H(Z_pair | output history)
       >= H(Z_pair | both parent histories).

Sum the chain rule over blocks, use Theorem 1/Corollary 2, and use union
closure to obtain H(Z)<=log|F|. This proves (4).

Exactly the same argument works **inside each fixed common-prefix fiber**,
because that fiber is union-closed and the two continuations can be sampled
independently. When averaging over a random shared prefix K, the product
moment term is E_K[(E[c^2|K])(E[(alpha+beta)^2|K])]. One must not replace it
by the product of the two unconditional moments.

More generally, the history-conditioned distributions may be dependent for
other sequential couplings. The pointwise bound (1) requires independence
of the two parent PAIR draws given their histories. The product-moment
formula (3) additionally requires iid parent history laws. The present
note does not assert it for arbitrary controlled-correlation couplings.

## 5. Quantitative frequency consequence and near-extremal rigidity

Let phi=(1+sqrt(5))/2, and psi=(3-sqrt(5))/2. Chase--Lovett,
Corollary 3.2, gives the pointwise inequality

    h(xy) >= (phi/2)[x h(y)+y h(x)].                              (5)

Their paper uses the reciprocal constant (sqrt(5)-1)/2 under the name phi;
the notation in (5) instead uses the usual golden ratio. The inequality is
homogeneous in the logarithm convention, so it applies to natural entropy.

**Corollary 3 (quantitative frequency bound).** For any prescribed ordered
pair partition, with fair within-pair orientations as in Section 4, and any
uniform law on a nontrivial union-closed family F with |F|>=2, let p be its
maximum point frequency. Then

    sum_j Psi(mu_j) <= [1-phi(1-p)] H(X).                         (6)

Equivalently, defining the nonnegative normalized pair reserve

    kappa = [sum_j Psi(mu_j)]/H(X),

one has

    p >= psi + kappa/phi.                                       (7)

**Proof.** For each fixed full reading order, let q_i be the conditional
absence rate of coordinate i given that parent's preceding history. The
two original samples, hence their histories, are independent. Applying
(5) and averaging gives

    E h(q_i q_i') >= phi (E q_i)(E h(q_i))
                  = phi (1-p_i) H(X_i | X_past)
                  >= phi (1-p) H(X_i | X_past).

Sum over all coordinates and average the prescribed pair orientations.
The input chain rule sums to H(X) for every orientation. Consequently the
ordinary sequential floor in (4), including a possible singleton, is at
least phi(1-p) H(X). Substitution in (4) proves (6), and rearranging proves
(7). QED.

In fact, if e_i is H(X_i|X_past) averaged over the prescribed orientations,
then sum_i e_i=H(X), and the same proof gives the stronger entropy-weighted
frequency conclusion

    [sum_i p_i e_i]/H(X) >= psi + kappa/phi.                      (8)

There is no common random prefix in this application. For a fixed shared
prefix fiber, (6) applies with that fiber's OWN maximum frequency. The
conditional frequencies need not be bounded by the original global p,
so the global cap cannot simply be reused after conditioning.

At p0=0.3851086, the exact upper threshold for kappa is

    kappa0 = 1-phi(1-p0)
           = [6925543-3074457 sqrt(5)]/10000000
           = 0.0050848154099929069346941149953446659... .

Exact rational squaring verifies

    0.00508481540999290693 < kappa0 < 0.00508481540999290694.

Thus a family with p<=0.3851086 must have kappa<=kappa0 for EVERY prescribed
paired reading order. Conversely, finding one such order with kappa>kappa0
forces p>0.3851086 for that family. This is a quantitative rigidity statement
and a concrete sufficient certificate. No uniform lower bound kappa>kappa0
for all candidate families is proved here.

## 6. A strict example tied to survival models

Take the nested table

    P=(31/100, 0, 3/40, 123/200),

in order 00,01,10,11. Its absence means are a=69/100 and b=123/200, so its
presence means are .31 and .385. Here X2<=X1, beta=0, c=3813/20000, and
alpha=3/40.

Reading coordinate 1 first gives R12(P,P)=0. Reading coordinate 2 first
gives a positive reserve. The symmetric bound yields

    Delta(delta_P) >= 8 c^2 alpha^2 > 0.

Thus merely exhibiting a survival channel with zero forward reserve does
not establish zero reserve under both reading directions. No actual
union-closed family with all frequencies below one half is asserted: this
is a probability-table example for the entropy relaxation.

For an actual uniform union-closed example, take the three nonempty subsets
of a two-point ground set. Its absence table is P=(1/3,1/3,1/3,0). Both
orders have reserve 0.0849800790640... nats, while (1) gives 16/729.
Thus the block improvement can be strict even compared with the better
of the two single-coordinate orders. By contrast, the nested example has
one exact single-coordinate order and only illustrates the benefit over
an average of orders.

## 7. What this does and does not establish

The published .3850905 proof's independent union floor discards the reserve
in (1). Equations (1)-(4) provide explicit nonnegative two-coordinate moment
rows that may be added to an enlarged certificate. They use joint pair
data, not only the designated coordinate's posterior process. They are
different from allowing multiple missing coordinates to be inserted into
a trace, which the author's .3851086 follow-up already considers.

The author's supplementary `finite-probes/shearer/PROOF.md`, Section 3,
already considers reading two coordinates together while retaining the
parent histories and reports strict finite examples. Its Section 5
explicitly leaves a dimension-free gain near the model ceiling unproved.
Therefore the block-reading idea itself is prior work. The concrete output
here is the explicit polynomial bound (1), its iid-history Gram-determinant
version (3), the exact two-regime zero classification, and the sharpness of
the coefficient 8. A priority claim for these formulas would require a
broader literature search.

The result does **not** prove that the .385106872529 or .385116085606
relaxation examples violate these new rows: those examples do not specify
all required pair laws. Nor does strict positivity prove a uniform gain
after normalization by H(X). Fixed small blocks can recover only bounded
information in high-order dependence examples. A numerical record requires
a certificate using jointly realizable pair laws and a dimension-free
positive total gain, or an additional structural argument.

Sources for comparison:

- https://hexagonmath.org/pdf/2612.00374v1, Sections 2, 3, and 7.
- https://github.com/Asaka-Astronage/frankl-3850905/blob/main/PROOF.md
- https://github.com/Asaka-Astronage/frankl-union-closed
- https://github.com/Asaka-Astronage/frankl-union-closed/blob/main/working-notes/fiber-entropy/finite-probes/shearer/PROOF.md
- https://arxiv.org/pdf/2211.11689, Corollary 3.2 and the proof of Claim 4.1.

These sources are not needed for the proofs above. No novelty priority
claim is made for chain-rule entropy or strong concavity; the explicit
polynomial reserve is the concrete output of this calculation.
