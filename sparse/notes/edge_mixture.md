# A projection bound from residual edges

Let $\mathcal F$ be a separating union-closed counterexample with $m$
members on $n$ nonzero columns. Put
```math
M_i=\bigcup\{T\in\mathcal F:i\notin T\},\qquad
 E=\mathcal F\setminus\{[n],M_1,\ldots,M_n\}.
```
Let $b$ be the number of directions $v$ with a unit edge in $E$, meaning
two rows differing precisely at $v$. Consider a sequence with $n\to\infty$,
$m/n\to c<\infty$ and $b/n\to\beta$. Write
$\Phi=(1+\sqrt5)/2$, $\phi=1/\Phi$, $\delta=\phi-1/2$.

**Claim.** We have $c\ge3+\sqrt5$. If $\beta>0$, set
```math
L=c-1-\beta,\qquad a=\frac12+\frac{1-\beta}{2L},\qquad
 d=\frac{\delta L-(1-\beta)/2}{\beta},\qquad
 U=\frac{L}{\beta}(d-a).
```
Then
```math
U\ge0,\qquad 2(a-d)+\frac{\beta}L\le (2-\Phi)\sqrt{\phi U}. \tag{1}
```
For $\beta=1$ this gives $c>6.5958$. The root is approximately
$6.5958406213$.

## Entropy estimates

Use natural logarithms, with $h$ binary entropy. We use the diagonal
Chase–Lovett inequality $h(t^2)\ge\Phi t h(t)$ on $[0,1]$. In particular
```math
h(xy)\ \ge\ xh(y)+yh(x)-(2-\Phi)\sqrt{xyh(x)h(y)}. \tag{2}
```
Indeed, for $0<t<1$, let $g(t)=h(t)/t$. Expansion of the logarithm gives
```math
g(t)=-\log t+\sum_{k\ge1}\frac{1-t^k}{k(k+1)}.
```
Hence $D(x,y)=g(x)+g(y)-g(xy)$ is the inner product of the vectors
with entries $(1-x^k)/\sqrt{k(k+1)}$ and $(1-y^k)/\sqrt{k(k+1)}$.
By Cauchy–Schwarz and the diagonal inequality,
```math
D(x,y)\le\sqrt{D(x,x)D(y,y)}\le(2-\Phi)\sqrt{g(x)g(y)}.
```
Multiply by $xy$ and extend by continuity.

For a random row $X$, write $q_X(i)=\Pr(i\notin X)$,
$p_X(i)=1-q_X(i)$, and $e_X(i)=H(X_i\mid X_{<i})$ in one common
coordinate order. Put $W(X)=\sum_i q_X(i)e_X(i)$.
For independent $X,Y$ supported on $\mathcal F$,
```math
\log m\ \ge\ H(X\cup Y)
 \ \ge\ \sum_i [q_X(i)e_Y(i)+q_Y(i)e_X(i)]
       -(2-\Phi)\sqrt{W(X)W(Y)}. \tag{3}
```
To see this, condition each union bit on both input histories.
This can only reduce its conditional entropy. For each pair of histories
let $x,y$ denote the corresponding probabilities of absence at $i$.
Independence makes the conditional union entropy $h(xy)$ and the histories
independent. Taking expectations in (2) therefore yields the stated
linear terms. The expected square root factors as
$`\mathbb E\sqrt{xh(x)}\,\mathbb E\sqrt{yh(y)}`$ and is at most
$\sqrt{q_X(i)e_X(i)q_Y(i)e_Y(i)}$ by Cauchy–Schwarz. Summing and
applying Cauchy–Schwarz once more gives (3). Independent copies give
$\Phi W(X)\le\log m$.

## Removing the first layer

The sets $M_i$ exist since each occurrence count is below half.
Their complements are the principal downsets in the order of inclusion
of column supports, so these rows are distinct. Every maximal column
occurs in exactly $n$ of the $n+1$ removed rows. Every column is
dominated by a maximal column, so each occurs in $E$ at most
$k=\lfloor(m-1)/2\rfloor-n$ times. Write $N=|E|=m-n-1$.
In particular $m\ge2n+1$, $N\ge n$, and $\log N=\log n+O(1)$.
For uniform $X$ on $E$, $W(X)\ge(1-k/N)\log N$.
Dividing $\Phi W(X)\le\log m$ by $\log n$ gives
$c/[2(c-1)]\le\phi$, or $c\ge3+\sqrt5$. Hence $L>0$.

## The projection estimate

Assume $\beta>0$. Choose one unit edge of $E$ in each of the $b$ available
directions, whose set we call $B$. These edges form a forest since any
cycle uses every direction an even number of times. Root each component
and assign to direction $v$ the child endpoint $T_v$ of its chosen edge.
Thus the rows $T_v$ are distinct. Let $A$ be uniform on these rows
and $Y$ uniform on the other $N-b$ rows of $E$.

For $v\in B$, let $r_v$ count all edges in direction $v$ in $\mathcal F$.
For uniform $R$ on $\mathcal F$,
```math
\sum_{v\in B}\frac{2r_v\log 2}m
 =\sum_{v\in B}H(R_v\mid R_{[n]\setminus\{v\}})\le\log m.
```
Consequently the average of $\log r_v$ over $B$ is $O(\log\log n)$.

For $X=A$ or $Y$, fix $v\in B$. If $X$ omits $v$, taking its union
with both endpoints of the chosen edge produces a unit edge in
$\mathcal F$ in the same direction. In particular $X\cup T_v$ has
at most $r_v$ possible values on this event, since its endpoint
orientation is fixed. The projection of $X$ to coordinates outside
$T_v$ determines and is determined by $X\cup T_v$. Thus
```math
\sum_{i\notin T_v} e_X(i)
 \le H(X\cup T_v)\le\log2+\log r_v+p_X(v)\log m.
```
The first inequality follows from the chain rule restricted to the
projected coordinates. Averaging over $v\in B$ yields
```math
\sum_i q_A(i)e_X(i)\le\frac1b\sum_{v\in B}p_X(v)\log n+o(\log n). \tag{4}
```

## Combining the estimates

Set $w_X(i)=e_X(i)/H(X)$ for $X=A,Y$. Both entropies are
$\log n+O(1)$. Pass to a subsequence on which the following limits exist,
```math
u=\lim\frac1b\sum_{v\in B}p_A(v),\qquad
 s=\lim\sum_iq_A(i)w_A(i),\qquad x=\lim\sum_iq_A(i)w_Y(i).
```
Since $b p_A(i)+(N-b)p_Y(i)\le k$, uniformly in $i$ we have
```math
q_Y(i)\ge a+\frac{\beta}L p_A(i)-o(1).
```
Applying (4) to both laws gives
```math
s\le u,\qquad x\le1-a-\frac{\beta}L u.
```
Applying (3) to two independent copies of $Y$ gives
```math
\phi\ge\limsup\frac{W(Y)}{\log n}
 \ge a+\frac{\beta}L(1-x).
```
Hence $x\ge1-d$ and $0\le u\le U$. Applying (3) to $A,Y$ gives
```math
1\ge x+a+\frac{\beta}L(1-s)-(2-\Phi)\sqrt{\phi s}
 \ge 1-d+a+\frac{\beta}L(1-U)-(2-\Phi)\sqrt{\phi U}.
```
This proves (1).

For $\beta=1$, $U=L(\delta L-1/2)$ and the condition reads
```math
1-2\delta L+1/L\le (2-\Phi)\sqrt{\phi L(\delta L-1/2)}.
```
The left side strictly decreases and the right side increases on
$L\ge 1/(2\delta)$. At $L=4.5958$ the left side exceeds the
right side by more than $0.000018$, as one sees by substituting
$2.2360679774<\sqrt5<2.2360679776$ and squaring. Therefore
$c>6.5958$.

The argument also permits any probability law on pairs $(v,T)$ of a
direction and an endpoint of an edge of $E$ in that direction, provided
the direction and row probabilities are each at most $1/b$. Use the row
marginal for $A$ and the probability law $`(N\,\mathrm{Unif}(E)-bA)/(N-b)`$
for $Y$. Both entropies remain $\log n+O(1)$ by the point mass bounds,
and the projection estimate averages against the law on pairs.
If there are exactly $b$ available directions the direction marginal
must be uniform. More generally one can replace $b$ in the argument
by a larger effective size $b'$ if the row probabilities are at most
$1/b'$ and the direction probabilities are $O(1/n)$. This only requires
$0<\lim b'/n<c-1$, and the resulting inequality (1) still holds with
$\beta=\lim b'/n$, which may exceed one.

## Multiple edges in the same direction

Suppose $R$ of the $b$ directions have at least two unit edges in $E$.
Choose one edge for every available direction and a second edge in each
of those $R$ directions. The number $V$ of distinct incident rows satisfies
```math
V\ge b+1+R/2 \qquad(b>0).
```
Indeed, regard the rows $T$ as vectors $(1,\mathbf1_T)$ over the reals.
Their span has dimension at least $1+b$ by the edge differences. For each
repeated direction the two edges give a four-term linear relation.
Choose a basis of $t$ of these relations for the space they generate, so
$V\ge b+1+t$. Partition the basis into components under overlap of
supports. Every original four-term relation belongs to one component.
Otherwise it splits into nonzero relations of disjoint support, each
requiring at least four vertices, since no three distinct cube vertices
are collinear. A component of $t_j$ basis relations covers at most
$3t_j+1$ vertices by connectivity. Those vertices have affine dimension
at most $2t_j$ because the relations are independent. Each repeated
direction whose relation belongs to the component supplies a distinct
unit vector in its difference space, so there are at most $2t_j$ such
directions. Thus $R\le 2t$ and the inequality follows.

Each incident row can now be assigned an arbitrarily chosen incident
selected edge, with each direction used at most four times. One can
thin these rows to any desired linear size up to $V$. If
$R/n\to\rho$ and $b/n\to\beta>0$, the preceding generalization therefore
allows the replacement $\beta\mapsto\beta+\rho/2$ in (1).
