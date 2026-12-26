# Conditional frequencies after revealing information about a row

[Trace multiplicity](fibres.md) · [Entropy on named columns](visible.md) · [Rational checks](bias.py) · [Output](bias.txt) · [Research log](../../../../research/ongoing.md)

**Research draft, 25 December 2026.** Suppose a short description of a random row tells us, at every point, whether the point is absent or has conditional probability at least half. Then the maximum original frequency is asymptotically at least
$$
                     \frac1{4-\varphi}=0.41982127\ldots,
              \qquad \varphi=(1+\sqrt5)/2.
$$
We give a robust form for noisy descriptions and extract nearly independent bits of **conditional frequency below half** in large union-closed subfamilies. The threshold is sharp for the scalar comparison used here. The unrestricted conjecture remains open.

## 1. A bound for any description

Let $X$ be uniform on a union-closed family $F$ of $m>1$ distinct rows. Use nats, write $L=\ln m$, $p_i=\Pr(X_i=1)$ for membership bits, $P=\max p_i$, and $\gamma=2-\varphi$. Let $B$ be any finite signal jointly distributed with $X$, possibly randomized. Put
$$
 U_i=\Pr(X_i=1\mid B),\qquad
 R_i=\Pr(a<U_i<b),\qquad A_b=\varphi+\gamma/b .
$$

**Exact zeros.** For $a=0$ and $0<b\le1$, if every $R_i=0$, then
$$
                   (2-A_b P)H(X\mid B)\le L.                       \tag{1}
$$
In particular if $I(X;B)=o(L)$, then $P\ge 1/A_b-o(1)$. This applies to a partition into $\exp(o(L))$ cells within which every occurring point has frequency at least $b$. The cells can be arbitrary. Setting $b=1/2$ gives the opening claim.

**Robust version.** Fix $P_0<1/2$ and $0<b<1$ with $A_b P_0<1$. Equivalently,
$$
                     b>\frac{\gamma P_0}{1-\varphi P_0}.
$$
Fix $0\le t<\gamma$. There exist $0<a<b$ and $d>0$ such that whenever $P\le P_0$, in **every** order of the points,
$$
 \boxed{\quad
 \gamma\sum_{p_i>t} R_i H(X_i\mid B,X_{<i})
       \ \ge\ d L-(1+d)I(X;B).
 \quad}                                                            \tag{2}
$$
In particular the weights $w_i=H(X_i\mid X_{<i})/L$ in any one fixed order work simultaneously for all $B$. We have $\gamma\sum_{p_i>t} w_i R_i\ge d-(1+d)I(X;B)/L$ by conditioning.

Some [verified choices](bias.txt) use $t=.38$ and $a=10^{-8}$.

| $P_0$ | $b$ | $d$ |
|---:|---:|---:|
| .405 | .45 | .0008 |
| .419 | .499 | .001 |
| .425 | .52 | .0001 |
| .425 | .53 | .002 |

The first two rows force conditional frequencies below half. At the target $.425$ these choices allow a small interval above half. Section 5 explains the obstruction.

For example take $I(X;B)\le dL/(4(1+d))$ and let
$$
 J=\{i:p_i>t,\ R_i\ge d/(4\gamma)\}.
$$
Read $J$ last in (2). The points outside $J$ contribute at most $dL/4$, so
$$
                 H(X_J\mid B,X_{J^c})\ge dL/(2\gamma).              \tag{3}
$$
In particular all these points cannot be predicted together even after revealing the other columns.

## 2. Proof by separating the low conditional probabilities

Use an independent copy $(Y,B')$ of $(X,B)$. At a fixed position put $Z=\Pr(X_i=0\mid B,X_{<i})$, let $Z'$ be its independent copy, and write
$$
 q=\mathbb E Z=1-p_i,\quad e=\mathbb E h(Z),\quad u=\mathbb E h(ZZ'),
$$
where $h$ is binary entropy. Given the two histories and signals, the omission probability of the union is $ZZ'$. Conditioning in the chain rule and using closure gives $\sum_i u_i\le H(X\cup Y)\le L$, while $\sum_i e_i=H(X\mid B)$.

The two scalar facts needed are
$$
 u\ge\varphi q e,\qquad
 u\ge(1+d)e\ \text{if }q\ge1-P_0,\ e\le\tau                       \tag{4}
$$
for any $0<d<1-2P_0$ and sufficiently small $\tau>0$. A derivation follows in §3.

Split the histories at $D=\{U_i\le a\}$. Put $q_D=\mathbb E[Z\,1_D]$, $e_D=\mathbb E[h(Z)1_D]$ and $C=D^c$. Apply the first part of (4) to the conditional law on $C$ when both histories are there. For mixed pairs use $h(xy)\ge x h(y)$ with $x$ from $D$. Dropping the $D,D$ pairs gives
$$
 u\ge(\varphi q_C+2q_D)e_C=(\varphi q+\gamma q_D)(e-e_D).
$$
The inequalities include null events by taking their contributions as zero. By the tower property,
$$
 q_D=q-\mathbb E[(1-U_i)1_C]\ge q-R_i-\frac{1-b}{b}p_i.
$$
Indeed on $U_i\ge b$ we have $1-U_i\le(1-b)U_i/b$. Also $e_D\le h(a)$ for $a\le1/2$ by conditional Jensen. Since $\varphi q+\gamma q_D\le2$ we get
$$
             u\ge (2-A_b p_i-\gamma R_i)e-2h(a).                  \tag{5}
$$
When $a=0$ there is no error. Summing proves (1).

For (2) choose
$$
 0<d<\min\{1-2P_0,\ 1-A_b P_0,\ \varphi(1-t)-1\},
 \qquad 2h(a)/\tau\le 1-A_b P_0-d
$$
with $\tau$ from (4) and $a<\min(b,1/2)$. When $p_i\le t$ or $e\le\tau$ we have $u\ge(1+d)e$ directly from (4). Otherwise (5) gives $u\ge(1+d-\gamma R_i)e$. Sum and rearrange. The argument also works for any input law supported on $F$ by replacing $I(X;B)$ on the right of (2) with $L-H(X\mid B)$.

## 3. Scalar details

Here is a short proof of the golden-ratio estimate and small-entropy estimate in (4). We use the [fixed-entropy calculation](../orders/traces.md#1-the-entropy-of-all-points-of-frequency-at-most-one-third). Set $g(v)=e^v h(e^{-v})$ for $v\ge0$. For $q>0$ choose $v$ with $qg(v)=e$. Tilt the forecast law by $Z/q$. Under this tilt the mean of $g(-\ln Z)$ is $e/q$. For every $s\ge0$, the map $y\mapsto g(g^{-1}(y)+s)$ is convex because its derivative is $g'(v+s)/g'(v)$ at $y=g(v)$ and
$$
 g'(v)=-e^v\ln(1-e^{-v})=\sum_{j\ge0}e^{-jv}/(j+1)
$$
is log-convex on $v>0$ by Hölder. Use continuity at zero. Jensen in each tilted input gives $u\ge q^2 g(2v)$.

To see $G(v)=g(2v)-\varphi g(v)\ge0$, put $x=e^{-v}$. Then
$$
 x^2 G'(v)=N(x)=-(2-\varphi x)\ln(1-x)-2\ln(1+x).
$$
We have $N(0)=N'(0)=0$. The polynomial
$$
 (1-x)^2(1+x)^2N''(x)
   =(2-2\varphi+\varphi x)(1+x)^2+2(1-x)^2
$$
has coefficient signs $+,-,+,+$ in increasing order, hence at most two positive roots. By Rolle, $N$ has at most two distinct roots in $(0,1)$. Now $G(0)=G(\ln\varphi)=G'(\ln\varphi)=0$ since $1-\varphi^{-1}=\varphi^{-2}$. Rolle supplies a second critical point strictly between these zeros of $G$. There are no others. Since $G'$ is positive at infinity and also near zero (use $N(x)\to+\infty$ as $x\uparrow1$), $G$ rises, falls to zero, then rises. This proves the first part of (4), with $q=0$ trivial.

For the second part, $g(2v)/g(v)\to2$ as $v\downarrow0$, by $g(v)=v-(e^v-1)\ln(1-e^{-v})$. In the table one may take $\tau=.02$. Indeed $g(v)\ge v(1-\ln v)$ for $0<v\le1$, so $qg(v)\le.02$ forces $v<\exp(-5)$ since $.575\cdot6\exp(-5)>.02$. Also $g''(v)=g'(v)-1/(1-e^{-v})\ge-1/v$. Integrating $g'(2v)\ge g'(v)-\ln2$ gives $g(2v)\ge2g(v)-2v\ln2$. Thus for $e>0$ in this range $u/e\ge 2(.575)(1-\ln2/6)>1.002$. For $e=0$ the claim is automatic.

## 4. A product approximation inside large fibres

Fix parameters as in (2) and consider any sequence with $P\le P_0$ and $L\to\infty$. Let $k\to\infty$, $k^2=o(L)$, and choose an integer $r$ with $k^2=o(r)$ and $r=o(L)$.

There are a fixed set of at most $r$ points and a fixed list of $O(k)$ other points with the following property. Trace cells on the first set of **total probability bounded away from zero** each contain at least $m\exp(-2r)$ rows. Within each such cell one can choose $k$ distinct points from the list such that

* each has original frequency $>t$ and cell frequency in $(a,b)$,
* the divergence of their joint law from the product of its marginals is $O(k^2/r)$.

The choice of the $k$ points can depend on the cell. All constants depend only on the fixed parameters. Every cell is itself union-closed since its defining trace is fixed.

**Proof.** Fix an order and sample names independently with replacement from the weights $w$ of §1, independently of $X$. Choose $j$ uniformly in $\{0,\ldots,r-1\}$, and use the first $j$ names as prefix and the next $K=\lceil 2k/\lambda\rceil$ as list, with $\lambda=d/(2\gamma)$ (decrease $d$ if necessary). For each fixed prefix, the signal of its values has information at most $r\ln 2$. By (2) and the weight bound following it, the expected fraction of list entries satisfying the first bullet, over the row and list, is at least $\lambda$ for large $L$. Thus with probability at least $\lambda/2$ the fraction is at least $\lambda/2$.

As in the [permutation argument](fibres.md#3-product-approximation-with-the-names-fixed), write $e_j$ for the expected entropy of the next bit given the prefix values, with all names known. For fixed $j$, the expected divergence for the whole list, conditional on the prefix values and names, is
$$
                       K e_j-\sum_{\ell=0}^{K-1} e_{j+\ell}.
$$
This holds also with repetitions by independence of the name draws and the chain rule. Averaging in $j$ telescopes to at most $\binom K2\ln2/r$. By Markov the divergence exceeds $8\binom K2\ln2/(\lambda r)$ with probability at most $\lambda/8$. Cells of mass below $\exp(-2r)$ together have mass at most $2^r\exp(-2r)$. Hence we can fix the names and prefix length so that a set of cells of total probability at least $\lambda/4$ passes all three tests.

A qualifying entry cannot be in the prefix. Two identical qualifying entries would have mutual information at least $\min(h(a),h(b))>0$, exceeding the whole list's divergence for large $L$. Keep any $k$ qualifying entries in each passing cell. Projection can only decrease divergence. Remove repeated names and prefix names from the candidate list.

**Two consequences.** Put $z=\min(a,1-b)$. If $k^2 z^{-k}=o(L)$ one can take $k^2 z^{-k}=o(r)$ and $r=o(L)$. Then **every pattern** on the selected bits has conditional probability $(1+o(1))$ times its product probability, uniformly over passing cells and patterns. Indeed writing $u$ for a pattern probability and $v\ge z^k$ for its product probability, the divergence bounds
$$
        u\ln(u/v)+(1-u)\ln((1-u)/(1-v))
             \ge v[(u/v)\ln(u/v)-u/v+1].
$$
The left side is $o(v)$, forcing $u/v\to1$ uniformly.

For $b<1/2$ and the original range $k^2=o(L)$, two rows from a passing cell can be coupled with both marginals uniform there so that **the projected union gains at least a constant times $k$ in entropy** over the projected input. In the product model, for each bit of mean $x$ couple two copies with union probability $\min(2x,1/2)$, feasible since the possible interval is $[x,2x]$. Do this independently across bits. The minimum of $h(\min(2x,1/2))-h(x)$ on $[a,b]$ is positive. Couple each product word to the true projected law with error probability $o(1)$ by Pinsker and maximal coupling, then sample uniform extensions within the cell. The union word changes with probability $o(1)$, costing at most $\ln2+o(1)k\ln2$ in entropy by conditioning on the error indicator. Input entropy is at most the sum of the marginal entropies. This proves the gain on the projection. Conditional entropy on the remaining coordinates could decrease, so the argument does not give a gain for whole rows.

## 5. Sharpness for one coordinate

Take $\gamma\le b<1$ and $0<P\le b$. Let the coarse signal declare the bit inactive with probability $1-P/b$, setting $Z=1$ there. When active, let the refined omission forecast $Z$ equal $1/\varphi$ with probability $\varphi(1-b)$ and zero otherwise. Draw the bit with this omission forecast. Its coarse membership probabilities are exactly $0,b$, and $p_i=P$. For two independent forecasts the mixed pairs give equality in the concavity step of §2 and the active pairs give equality in the golden-ratio step because $h(\varphi^{-2})=h(\varphi^{-1})$. Thus
$$
             \frac{\mathbb E h(ZZ')}{\mathbb E h(Z)}=2-A_b P .
$$
At $P=.425,\ b=1/2$ the ratio is below $.988$. This is a scalar forecast model. It supplies neither a union-closed family nor a simultaneous realization along a low-information chain. Any improvement exploiting several positions together would have to address that distinction.

## Verification

Run the following from this directory with Python 3.10 or later.

~~~sh
python3 -IBS bias.py | diff -u bias.txt -
python3 -IBS fibres.py | diff -u fibres.txt -
~~~

The first check uses rational enclosures for the thresholds, finite cases of the forecast split with the weakened constant $8/5$, and formal coefficients in the sampling identity with replacement. The second includes finite tests of the entropy telescoping identity for permutations. The analytic proof, including its use of sampling with replacement, awaits independent review.
