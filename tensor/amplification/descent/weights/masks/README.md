# Entropy loss below the true frequency infimum

[Transport for arbitrary conditional laws](transport.md) · [Applications to intersections and sparse families](consequences.md) · [Comparison for independent labels](../#1-a-comparison-for-independent-labels) · [Local checks](check.py) · [Output](checked.txt)

**Research draft, 23 December 2026.** Independent review is pending. All logarithms are natural. Let $c$ be the infimum of maximum uniform point frequencies over finite union-closed families of distinct finite sets with nonempty union. Fix $0<d\le c\le1/2$.

Let $X$ have **any** probability law on such a family $F$ of size $m\ge2$. Put $P=\max_i\Pr(i\in X)$ and $Q=1-P$. Then
$$
 \boxed{\quad 1-\frac{H(X)}{\ln m}\ \ge\ B(1-d,Q)
             \ \ge\ (d-P)_+^2 .\quad}                              \tag{1}
$$
No order or closure hypothesis is needed on the positive support. In particular a row law with $H(X)=\ln m-o(\ln m)$ has $P\ge c-o(1)$. Taking $d=1/2$ in (1) for all families and laws is equivalent to Frankl's conjecture by specializing back to uniform counting.

## 1. The function and a labelled version

For $0<r\le1$ set $B(r,Q)=0$ when $Q\le r$. For $r<Q<1$ set
$$
 B(r,Q)=\ln(1/Q)\int_r^Q\frac{1-r/u}{u\ln^2(1/u)}\,du
       =\int_r^Q\frac{r}{u^2}\left(1-\frac{\ln Q}{\ln u}\right)du.
$$
Integration by parts gives the second expression. Dominated convergence gives $B(r,1)=1-r$.

Let $E$ be a random label of finite support. For each label $e$, let $A_e$ be a nonempty upper subfamily of $F$, so every row of $F$ above a row of $A_e$ belongs to $A_e$. Require only $X\in A_E$ almost surely. For an independent copy $E'$ put
$$
 L_0=\mathbb E\ln |A_E|>0,\qquad J=\mathbb E\ln|A_E\cap A_{E'}|,
 \qquad r=1-2d+dJ/L_0 .
$$
The top row is common, and coincident labels ensure $0<J\le L_0$. In particular $r>0$. With the **pooled** $P,Q$ as before, we claim
$$
             1-H(X\mid E)/L_0\ \ge\ B(r,Q)\ \ge\ (Q-r)_+^2.          \tag{2}
$$
A single label with $A_e=F$ gives (1).

## 2. Uniform conditional laws

Given $E$, choose a random nonempty union-closed subfamily $C\subseteq A_E$ and draw a uniform member of $C$. Write $Q'$ for one minus the largest pooled frequency in this experiment and $M=\mathbb E\ln|C|$. The union product of any $s\ge2$ independent draws of these families is contained in the intersection of the first two ambient upper families. Its mean log size is at most $J$. Applying the [independent-label comparison (1)](../#1-a-comparison-for-independent-labels) with labels $(E,C)$ gives
$$
 Q'M\le
 \begin{cases}
 (1-d)J& M\le J,\\
 (1-2d)M+dJ& M\ge J
 \end{cases}
 \quad\le r L_0.                                                    \tag{3}
$$
For $M=0$ this holds directly. The last inequality uses $M,J\le L_0$ and $d\le1/2$.

## 3. Entropy optimization and random omissions

Keep the label law fixed. Write $D(z)$ for the minimum of $1-H(X\mid E)/L_0$ over conditional laws on $A_E$ with every pooled frequency at most $1-z$. The feasible $z$ in $[0,1]$ form a closed interval starting at zero. Compactness gives attainment. Mixing conditional laws shows that $D$ is convex, and it is nonnegative and nondecreasing.

Take $r<z<z_{\max}$ where $z_{\max}$ is the largest feasible value. Minimize over $t_i\ge0$ the function
$$
 \mathbb E\ln Z_E+(1-z)\sum_i t_i,\qquad
 Z_e=\sum_{x\in A_e}\exp\left(-\sum_{i\in x} t_i\right).
$$
The log-sum inequality applied to any strictly feasible law bounds this below by its conditional entropy plus a positive multiple of $\sum_i t_i$. Hence a minimizer exists. By the coordinate derivatives the Gibbs laws with these weights meet all caps, with equality when $t_i>0$. They attain the entropy upper bound given by the displayed function. The same weights bound the optimal entropy at any other feasible parameter. Thus at points of differentiability
$$
                           L_0D'(z)=\sum_i t_i .
$$
At least one weight is positive, since uniform counting within the labels would violate (3) with $M=L_0$.

Under the Gibbs laws, independently mark each **absent** point $i$ with probability $1-e^{-t_i}$, leaving present points unmarked. Let $K$ be the mark set. Given $(E,K)$ the law is uniform on
$$
                    C=\{x\in A_E:x\cap K=\varnothing\}.
$$
Indeed each unmarked point contributes the same factor $e^{-t_i}$ whether present or absent, and the marked factors are fixed. These nonempty conditional families are union-closed. The pooled frequencies are unchanged, so (3) gives $zH(X\mid E,K)\le rL_0$.

Writing $X_i,K_i$ for the individual bits, conditional independence and entropy subadditivity give
$$
 I(X;K\mid E)\le\sum_i I(X_i;K_i)
             \le z\ln(1/z)\sum_i t_i .
$$
For the last inequality a positive weight has omission probability $z$. Its mark is the nonzero indicator of a Poisson count of mean $t_i$ on omission and zero otherwise. Mutual information is at most the mean divergence of these two count laws from the Poisson law of mean $zt_i$, by data processing and the divergence chain rule. This average is exactly $zt_i\ln(1/z)$. Zero weights transmit no information.

## 4. Integration and sharp local behavior

Combining the bounds at almost every interior point gives
$$
              D(z)+z\ln(1/z)D'(z)\ge1-r/z .
$$
Divide by $z\ln^2(1/z)$ to get a lower bound on the derivative of $D(z)/\ln(1/z)$. Convexity gives absolute continuity on compact interior intervals. Integrating from $r$ and using $D(r)\ge0$ yields (2), with the last feasible endpoint covered by monotonicity and continuity of $B$. If $z_{\max}\le r$ the claim is immediate.

The same differential operator applied to $(z-r)^2$ gives at most $1-r/z$ for $r<z<1$, since
$$
                z(z-r)+2z^2\ln(1/z)\le z^2(1-2\ln z)\le1.
$$
Integrating the difference gives the quadratic estimate. At fixed $r<1$,
$$
 B(r,r+\eta)=\frac{\eta^2}{2r^2\ln(1/r)}+O_r(\eta^3)
 \qquad(\eta\downarrow0).
$$
At $d=1/2$ in (1), the proposed leading coefficient $2/\ln2$ cannot be increased. Independent Bernoulli bits of mean $1/2-\eta$ on a full power set give exactly this leading entropy loss. This sharpness example does not establish the conjectured value of $c$.
