# An entropy comparison for arbitrary incidence matrices

Let the nonempty sets $e_1,\ldots,e_g$ generate $\mathcal F$, counting each distinct union once and including the empty union. Write $m=|\mathcal F|$. We may take the nonempty irreducibles of any finite union-closed family. Indeed, a reducible member is a union of strictly smaller members, so induction on size gives a representation. Adjoining the empty set, if needed, can only decrease point frequencies.

Take **any** row-stochastic matrix $K$ with row $i$ supported on $e_i$. Draw $I$ uniformly in $[g]$ and then $V$ from row $I$. Write $\mu$ for the law of $V$, and discard zero-mass columns in the matrix calculation. The parameter used below is

```math
\delta=\sup_f \frac{\mathop{\mathrm{Var}}\nolimits(\mathbb E[f(V)\mid I])}
                        {\mathop{\mathrm{Var}}\nolimits(f(V))}\in[0,1],
```

over nonconstant $f$, with value zero if there are none. Equivalently it is the square of the second singular value of the matrix $K_{iv}/\sqrt{g\mu_v}$, with missing singular values taken as zero. Indeed this matrix represents conditional expectation in normalized coordinates. The constant functions give one singular pair of value one, and the orthogonal complements give the stated quotient. For generator size $k$, point degree $d$ and uniform rows, the matrix is the incidence matrix divided by $\sqrt{kd}$.

For $A\in\mathcal F$ let $`C(A)=\{i:e_i\subseteq A\}`$, $a=\mu(A)$ and $c=|C(A)|/g$. Then

$$
 c\le b(a):=\frac{\delta a}{1-a+\delta a}\quad(0\le a<1).
 \tag{1}
$$

In fact the conditional probability $Y=\Pr(V\in A\mid I)$ equals one on $`\{I\in C(A)\}`$. Its variance is at least $c(1-a)^2/(1-c)$ by applying Jensen on the complementary event, and at most $\delta a(1-a)$. For $a<1$ we have $c<1$. This proves (1), including $a=0$.

## A finite comparison

Put $p_v=\Pr(v\in U)$ for a uniform union $U$ and $P=\sum_v\mu_v p_v$. Use natural logarithms. For an integer $t\ge1$ let

```math
d_v=|\{i:v\in e_i\}|,\quad
 q_t=\sum_v\mu_v(1-d_v/g)^t,\quad
 S(z)=\sum_{j=0}^{\lfloor g b(z)\rfloor}\binom gj .
```

For $0<\epsilon<q_t$ and $0<z<1$, the following two inequalities hold

```math
m\ \ge\ L=\frac{q_t-\epsilon}{1-\epsilon}\,b(1-\epsilon)^{-t},
 \qquad
 P\ge z\left(1-\frac{S(z)}{L}\right).
 \tag{2}
```

The same statement holds for sampling $t\le g$ distinct generators, using

$$
 q_t=\sum_v\mu_v\binom{g-d_v}t/\binom gt,\qquad
 L=\frac{q_t-\epsilon}{1-\epsilon}
     \frac{\binom gt}{\binom{\lfloor g b(1-\epsilon)\rfloor}t}.
 \tag{3}
$$

The denominator in (3) is positive whenever the event below has positive probability. In the zero singular value case all positive-mass points occur in every generator, and $P=1-1/m\ge1/2$ directly.

**First law.** Take $t$ independent uniform generator indices and write $X$ for their union. The expected missing mass $\mathbb E[1-\mu(X)]$ is $q_t$. The event $`D=\{1-\mu(X)\ge\epsilon\}`$ has probability at least $(q_t-\epsilon)/(1-\epsilon)$. Conditional on $D$, the index tuple is uniform on at least $g^t\Pr(D)$ tuples. For each resulting $X$, every index lies in $C(X)$, so the conditional entropy of the tuple given $X$ is at most $t\log(g b(1-\epsilon))$. The chain rule gives $\log m\ge H(X\mid D)\ge\log L$, where $H(X\mid D)$ means entropy under the event $D$. For sampling without replacement the same argument uses unordered $t$-subsets and gives (3).

**Second law.** A uniform union conditioned on $\mu(U)\le z$ has entropy at most $\log S(z)$, since $C(U)$ determines $U$ and (1) bounds its size. Thus $\Pr(\mu(U)\le z)\le S(z)/m$. Taking expectations proves (2). In particular a strict counterexample must satisfy $L\le 2z S(z)/(2z-1)$ for all $z>1/2$. Strict violation suffices to prove that some point exceeds half.

The proof uses neither uniform generator sizes nor an intersection bound. For $\delta=1$ the size estimate (1) is just $c\le a$ and may be too weak to separate the two laws.

## A growing-degree theorem

Let $D=\sum_v\mu_v d_v$. Along a sequence assume $D\to\infty$, $D/g\to0$, and set

$$
 \gamma=\limsup\frac{D\delta}{\log D}<\infty.
$$

Then

$$
 \liminf P\ \ge\ \frac{1}{1+4\gamma}. \tag{4}
$$

In particular $\gamma<1/4$ suffices for Frankl's conclusion eventually. If $D\delta=o(\log D)$, the weighted mean tends to one. In the regular case this gives the ordinary mean when $d/g\to0$ and the squared second singular value of the unnormalized incidence matrix is $o(k\log d)$.

**Proof.** Fix any $c>\gamma$, with $c>0$. For all sufficiently large indices $\delta\le c\log D/D$. Choose

$$
 t=\left\lfloor\frac{\log D}{-2\log(1-D/g)}\right\rfloor
   \sim \frac{g\log D}{2D},\qquad
 \epsilon=\frac{1}{2\sqrt D}.
$$

By convexity, $q_t\ge(1-D/g)^t\ge D^{-1/2}$. Since $b(1-\epsilon)\le\delta/\epsilon$, (2) gives

$$
 \log m\ge \log L
 \ge t\big(\tfrac12\log D-\log(2c\log D)\big)-\log(2\sqrt D)
 =\big(\tfrac14-o(1)\big)\frac{g}{D}(\log D)^2 .
$$

At any fixed $0<z<1$, $b(z)\le u=c z\log D/((1-z)D)$. For large indices $u<1/2$. Hence $S(z)\le\exp(g h(u))$ by the binomial theorem, where $h$ denotes binary entropy. More explicitly, each term of the binomial mass up to $gu$ is at least its binomial coefficient times $u^{gu}(1-u)^{g(1-u)}$. Consequently

$$
 \log S(z)\le\left(\frac{cz}{1-z}+o(1)\right)\frac{g}{D}(\log D)^2 .
$$

Whenever $z<1/(1+4c)$, the ratio $S(z)/L$ tends to zero. Now (2) gives $\liminf P\ge z$. Let $z$ increase to the endpoint and then let $c$ decrease to $\gamma$.
