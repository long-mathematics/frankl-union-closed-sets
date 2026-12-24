# Dense traces on distinct columns and a common lower tail

[Entropy with the point names visible](visible.md) · [Independent-label comparison](../weights/) · [Random omission masks](../weights/masks/) · [Finite tests](check.py) · [Output](checked.txt) · [Research log](../../../../research/ongoing.md)

**Research draft for independent review, 23 December 2026.** Write $c$ for the infimum of maximum point frequencies over finite union-closed families with nonempty union. Take any $0<d\le c$. For a union-closed family $F$ of $m\ge2$ distinct sets write $U$ for uniform counting, $L=\ln m$, $q=1-d$ and $p$ for the largest frequency. Keep one point per distinct nonzero incidence column. This preserves the rows and union. All entropy is in nats.

We obtain two consequences of the same choice of point weights.

* For $0<\epsilon<d$ and sufficiently large $m$, there are $k=\lfloor\epsilon\log_2 m\rfloor$ **distinct** points such that all but at most $m\exp(-k\epsilon^2/2)$ rows contain at least $(d-\epsilon)k$ of them.
* There is **one** probability vector $w$ on points such that for every law $\mu$ on the rows, writing $S(X)=\sum_{i\in X}w_i$,
$$
 \mathbb E_\mu S\ \ge\
 d-\sqrt{(2/\sqrt{\mathrm e}-q)\left(1-H(\mu)/L\right)}.              \tag{1}
$$

Thus a single block controls the lower tail at a prescribed scale. With arbitrary weights, one choice controls every scale, including all subfamilies simultaneously. These results apply with the unknown $c$ itself. They give equivalent forms of Frankl's conjecture and do not establish $c=1/2$.

## 1. Choosing after some columns have been used

Let $T$ be a set of previously used points with at least one point outside it. There is a probability vector $w_T$ supported outside $T$ satisfying
$$
 \mathbb E_{U_A}\sum_{i\notin X}w_T(i)
       \le q+\frac{\ln(m/|A|)}{L}                                    \tag{2}
$$
for every nonempty union-closed $A\subseteq F$ on which projection off $T$ is injective. In particular it works in every nonempty trace cell of $T$.

To prove this, take any mixture of those $A$ and project off $T$. Write $P$ for the largest pooled point frequency after projection and $M=\mathbb E\ln |A|$. Every union product lies in the projection of $F$, since we used the same projection for every label. Its log size is at most $L$. The [independent-label comparison, §1](../weights/#1-a-comparison-for-independent-labels) yields $(1-P)M\le q L$ by taking $G=L$, also true when $M=0$. Hence
$$
             1-P\le q+1-M/L .
$$
Indeed $(1-P)(1-M/L)\le1-M/L$. The minimizing point in this omission inequality can depend on the mixture. Finite minimax applied to the payoff “omission frequency minus $\ln(m/|A|)/L$” gives (2) with one distribution for all $A$.

## 2. Distinct points with controlled omission probabilities

Assume $m\ge8$. Draw an ordered list $I_1,\ldots,I_k$ by using $w_T$ at each step with $T$ the set of earlier points. The list is independent of the sampled row $X\sim U$. Write $Z_j={\bf1}_{I_j\notin X}$. For any $k$ up to the number of points and **every** $J\subseteq\{1,\ldots,k\}$,
$$
  \mathbb E\prod_{j\in J}Z_j\le\prod_{j\in J}r_j,\qquad
       r_j=\min\{1,q+(j-1)\ln 2/L\}.                                \tag{3}
$$
The expectation is over the row and the list. No independence of the bits is assumed.

For the induction let $j$ be the largest index in $J$, and let $a=|J|-1$. Fix the preceding list. The event that the earlier $a$ omissions hold is a union of at most $N=2^{j-1-a}$ trace cells. If their probabilities are $u_l$ and $v=\sum_l u_l$, then by (2) the probability of this event together with the next omission is at most
$$
       qv+\frac1L\sum_l u_l\ln(1/u_l)
       \le v\left(q+\frac{\ln(N/v)}L\right).
$$
Use zero by continuity at $v=0$. The final function is concave and increasing for $0\le v\le1$ since $q\ge1/2$ and $L>2$. Thus we may average over earlier lists and substitute the inductive upper bound $v_*=\prod_{h\in J\setminus\{j\}}r_h$ for the mean of $v$. Since $v_*\ge2^{-a}$, the logarithm is at most $(j-1)\ln 2$. The earlier event itself has probability at most $v_*$. This proves (3), starting with the empty product.

For $R=k^{-1}\sum_{j=1}^k r_j$ and $u>R$, $u\le1$, it follows that
$$
       \Pr\left(\sum_j Z_j\ge uk\right)
         \le \exp[-kD_2(u\Vert R)]\le\exp[-2k(u-R)^2],               \tag{4}
$$
where $D_2$ is binary relative entropy. Indeed expand $\prod_j(1+(e^t-1)Z_j)$ for $t\ge0$ and use (3) termwise. Its expectation is at most $\prod_j(1+(e^t-1)r_j)\le(1+(e^t-1)R)^k$. Optimize the exponential bound in $t$ and use binary Pinsker.

For each threshold some fixed list attains the bound on the fraction of rows in (4) by averaging. There are at least $\log_2 m$ distinct nonzero columns. With the stated choice of $k\ge1$, $R\le q+\epsilon/2$. Taking $u=q+\epsilon$ proves the first assertion.

For instance, taking $d=.4042$ from the [frequency draft](../../../../research/frequency/core-margin/joint/bands/blend/) and $\epsilon=.02$ gives density at least $.3842$ on $\lfloor(\log_2 m)/50\rfloor$ distinct points outside at most $m\exp(-k/5000)$ rows. This numerical specialization inherits the verification requirements of that draft.

### Near the infimum

Keep the random list. The law of the membership bits, **with the point names hidden**, has total variation distance from $k$ independent Bernoulli bits of mean $d$ at most
$$
             k(p-d)+\frac{k(k-1)\ln 2}{L}.                           \tag{5}
$$
Given earlier point names and bits, the next success probability $v$ is at least $d+\ln U(A)/L$ by (2) in the current cell $A$. For a fixed earlier list the mean of $-\ln U(A)$ is the trace entropy, at most $(j-1)\ln 2$. Also $\mathbb E v\le p$ by independence of list and row. Thus $\mathbb E|v-d|\le p-d+2(j-1)\ln 2/L$. Hiding the earlier names only decreases this bound by Jensen. Sum the one-step distances by replacing successive conditional bit kernels with the constant Bernoulli law, starting with the last kernel.

In particular, taking $d=c$ gives convergence to the product law for $k=o(\sqrt L)$ with $k(p-c)\to0$. It would take a stronger argument to retain the point names in this conclusion.

## 3. A common weighting for every row law

Now take $w=w_\varnothing$ in (2). Put $Q=\mathbb E_\mu(1-S)$. For $q<Q\le1$ we prove the more precise estimate
$$
  1-H(\mu)/L\ \ge\ \int_q^Q\left(1-\frac{\ln Q}{\ln u}\right)\,du
       \ \ge\ \frac{(Q-q)^2}{2/\sqrt{\mathrm e}-q}.                  \tag{6}
$$
At $Q=1$ the integral is $1-q$. This adapts the [mask argument](../weights/masks/#3-entropy-optimization-and-random-omissions) to a scalar constraint on the **same** weights at all levels.

Let $D(z)$ be the minimum normalized entropy loss under $\mathbb E(1-S)\ge z$. If $\max_X(1-S(X))\le q$ there is nothing to prove. Otherwise, for $q<z<\max_X(1-S(X))$ the entropy maximizer has probabilities proportional to $\exp(-t S(X))$ for some $t>0$. Indeed the mean omission starts at most $q$ by (2), increases with derivative equal to the tilted variance and tends to the maximum. Relative entropy against this tilt proves optimality, and differentiating its entropy gives $L D'(z)=t$.

Under this law, independently mark each omitted point $i$ with probability $1-\exp(-t w_i)$. Given the marks $K$ the row is uniform on the subfamily avoiding $K$. Each unmarked coordinate contributes the same factor $\exp(-t w_i)$ whether present or absent. This subfamily is union-closed. Apply (2) conditionally and average to find
$$
                z-q\le D(z)+I(X;K)/L.
$$
If $z_i$ is the tilted omission probability, then
$$
       I(X;K)\le t\sum_i w_i z_i\ln(1/z_i)\le t z\ln(1/z).
$$
For the first inequality use conditional independence and entropy subadditivity. Realize each mark as the positivity indicator of a Poisson count of mean $t w_i$ on omission, with count zero on presence. The mean divergence of these two count laws against a Poisson law of mean $z_i t w_i$ is $z_i t w_i\ln(1/z_i)$ and bounds the information even before passing to the mark. The second inequality is concavity.

Consequently $D+z\ln(1/z)D'\ge z-q$. The integral in (6), with $Q=z$, solves the equality and vanishes at $q$. Comparison follows by dividing by $z\ln^2(1/z)$ and integrating the derivative of $D/\ln(1/z)$. For the quadratic estimate, the same operator applied to $(z-q)^2$ gives
$$
 (z-q)(z-q+2z\ln(1/z))\le (z-q)(2/\sqrt{\mathrm e}-q)
$$
by maximizing in $z$. Apply the comparison again and take endpoint limits. This proves (1).

In particular, taking $\mu$ uniform on the rows of score at most $d-x$ gives
$$
         U\{S\le d-x\}\le m^{-x^2/(2/\sqrt{\mathrm e}-q)}
                            \le m^{-1.4x^2}\qquad(x>0).
$$
The conclusion is immediate if there are no such rows. This is a one-sided bound. The proof gives no comparable upper tail at $d+x$.

## 4. Conditional version

For any $T$ as in §1 take the **same** $w_T$ from (2). For any joint law of a row $X\in F$ and a finite label $B$ such that each conditional support lies in some union-closed $A_B\subseteq F$ projecting injectively off $T$,
$$
 \boxed{\displaystyle
 \mathbb E\sum_{i\in X}w_T(i)
 \ge d-\sqrt{(2/\sqrt{\mathrm e}-q)\big(1-H(X\mid B)/L\big)} .}       \tag{7}
$$
For example $B$ may be the trace on $T$. Thus the weighting outside $T$ works simultaneously within each large cell, with an explicit charge for the entropy lost in specifying the cell.

Indeed for each label separately repeat §3 inside $A_B$, keeping the original $L$ in the denominator. The uniform starting law may have mean omission $z_0>q$. In that case $D(z)=1-\ln|A_B|/L$ is constant up to $z_0$ and already at least $z_0-q$ by (2). Hence the differential inequality holds on that segment as well. Above $z_0$ the tilt and omission argument applies since every masked subfamily still projects injectively. Continuity handles a constant score and the endpoints. Average the resulting quadratic estimate over $B$ and use concavity of the square root.

## 5. Converse and checks

Either assertion at a candidate $d\in(0,1/2]$ implies $d\le c$. For (1) use uniform counting. For the block assertion apply it to Cartesian powers of any fixed family with at least two rows. Maximum frequency remains $p$, so the mean density on any block is at most $p$. First send the number of factors to infinity, then $\epsilon$ to zero. A one-row family with nonempty union has maximum frequency one.

Run the finite tests from this directory with Python 3.10 or later

~~~sh
python3 -IBS check.py | diff -u checked.txt -
~~~

The [checker](check.py) tests (3) on all 2,355 union-closed families of at least eight rows on four labelled positions. For this small test it finds rational distributions meeting (2) on the needed trace cells at $d=1/2$, then verifies all seven nonempty omission moments of three draws. It rounds the logarithmic penalties in (2) down and the increments in (3) up using integer powers. It also checks the elementary scalar constants. The finite tests do not prove the general comparison or the conjecture.
