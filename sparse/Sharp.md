# Three-coordinate entropy bound for separating families

**Proposition.** Let $\mathcal F$ be a finite union-closed family with nonempty union, $m$ its size, and $n$ the number of distinct nonzero incidence columns. If $m\le Rn$, where $R=1+2000000/468459\approx5.26931706$, then some element belongs to at least half the family.

The proof uses the known [small-family results](https://arxiv.org/pdf/1706.06167) for $n\le12$ or $m\le50$, and the scalar entropy inequality of [Chase and Lovett, Corollary 3.2](https://arxiv.org/pdf/2211.11689). The argument for $N=m-n-1\le2^{50}$ needs only these results. For larger $N$ we additionally rely on the computer-assisted scalar estimates of [Jiang, arXiv:2609.08291](https://arxiv.org/pdf/2609.08291). We use those estimates as an external input. The program here verifies a seven-variable inequality in `Sharp.cpp`. All logarithms are natural. Throughout, $\Phi=(1+\sqrt5)/2$.

## Removing maximal sets avoiding a column

Keep one representative per nonzero column. This preserves cardinality and closure. Call a column maximal if no other column has strictly larger support under inclusion. For each element $x$, let $M_x$ be the union of the sets omitting $x$. In a counterexample this union is over a nonempty collection. We have $y\notin M_x$ exactly when the support of $y$ is contained in that of $x$. Thus all $M_x$ are distinct. Together with the full union $U$, they form a subfamily $S$ of size $n+1$. Every maximal column occurs in all of $S$ except its own $M_x$.

Write $E=\mathcal F\setminus S$, $N=m-n-1$, and $D$ for the largest column frequency. Then $D\ge n$, $m\ge2n+1$, and the largest column frequency on $E$ is exactly $k=D-n$. Indeed every column is contained in a maximal one. Define $a=1-k/N$, $e=1/N$. By the finite cases $m\ge51$ and $n\ge13$, whence $N\ge25$.

Let $X,Y$ be independent and uniform on $E$. For an arbitrary prefix of coordinates, let $p_i$ and $z_i$ give the respective probabilities of prefix cell $i$ for $X$ and $X\cup Y$. Write $f_i$ for the corresponding number of members of $\mathcal F$ divided by $N$. Then
```math
0\ge (\Phi a-1)\log N + \sum_i \left(\Phi a\,p_i\log p_i-z_i\log f_i\right). \tag{1}
```
Terms with zero multiplying probability are zero. Indeed the entropy of the union tail given its prefix is at most $\sum_i z_i\log(Nf_i)$. To lower-bound this entropy, condition at each tail coordinate on both entire input histories before it. The conditional absence probabilities $r,s$ are independent copies, each of mean at least $a$. The scalar inequality

```math
h(rs)\ge(\Phi/2)(s h(r)+r h(s))
```

therefore yields a total lower bound $`\Phi a\,H(X_{\rm tail}\mid X_{\rm prefix})=\Phi a\sum_i p_i\log(Np_i)`$. This proves (1).

In particular the empty prefix gives $\log m\ge\Phi a\log N$. Since $m\le2N+1$ and $N\ge25$, this forces $a<0.77$. For example $(0.77\Phi-1)\log25>\log(2+1/25)$. On the other hand, $2D\le m-1$ gives $n\le N-2k=N(2a-1)$. The slope assumption implies $n\ge468459(N+1)/2000000$. In summary,
```math
\frac12+\max\left\{\frac{468459(1+e)}{4000000},\frac{13e}{2}\right\}\le a<0.77. \tag{2}
```

## A lower bound for frequencies in every smaller family

Any union-closed family of $T\ge2$ distinct sets has an element missed by at most
```math
B(T)=\max\{T/2,\ 0.61804 T-5.6\} \tag{3}
```
members. To see this, suppose the family is a counterexample. Then $T\ge51$ and it has $n'\ge13$ distinct nonzero columns. First consider $T\ge85$. Applying the empty-prefix estimate with $b=T-n'-1$ and largest frequency $D'$ gives
```math
T-D'\le 1+\frac{b\log T}{\Phi\log b}
\le 1+\frac{(T-14)\log T}{\Phi\log(T-14)}.
```
Here $b\ge\lfloor T/2\rfloor$, and $b/\log b$ increases in this range. Using $\log(1+x)\le x$, the right side is at most
```math
\frac{T}{\Phi}-\left(\frac{14}{\Phi}-1-\frac{14}{\Phi\log71}\right)
\le0.61804T-5.6 .
```
The constants use $0.61803<1/\Phi<0.61804$ and $\log 71>4.25$. Importantly, (3) invokes no slope assumption for the smaller family.

### Improving (3) by retaining one coordinate

For $51\le T\le50000$ we may replace $0.61804T-5.6$ in (3) by
```math
d_0(T)=\max\{0.606T-5,\ 0.610T-7,\ 0.613T-17.5\}.
```
Again we only need to check a counterexample. Put $b=T-n'-1$, $d=T-D'$, $r=d/T$, and $x=(d-1)/b$. The entropy of the union of two uniform independent residual inputs is at least $\Phi x\log b$. Its relative entropy against the uniform law on the full family is therefore at most $\log T-\Phi x\log b$. Projecting onto a most frequent element maps the two laws to binary distributions with absence probabilities $x^2,r$. Binary divergence is at least $2(x^2-r)^2$, as follows by differentiating twice in the first argument. Consequently
```math
\Phi x\log b +2(x^2-r)^2\le\log T .
```
With $d$ fixed, substitute $b=(d-1)/x$. The derivative of the left side in $x$ is
$\Phi(\log b-1)+8x(x^2-r)>0$ for $b\ge25$, since $x(1-x^2)\le2/(3\sqrt3)$. We may thus replace $b$ by $T-14$ and $x$ by $(d-1)/(T-14)$. The resulting left side is increasing in $d$ throughout $T/2\le d\le T-14+1$. In fact $x\ge r$ in this range, so $x^2-r\ge-1/4$, and the derivative multiplied by $T-14$ equals
```math
\Phi\log(T-14)+4(x^2-r)(2x-(T-14)/T)>0.
```
The first loop of the program checks that this left side already exceeds $\log T$ at $d=d_0(T)$ for every integer $51\le T\le50000$. This proves the strengthened bound. Since $d_0(T)\le0.61804T-5.6$ for $51\le T\le50000$, it also proves (3) in the remaining range $51\le T<85$. We may also use it for $2\le T<51$ upon retaining the $T/2$ alternative in (3).

## The three coordinates

Choose the first bit with maximum global frequency. Choose the second with maximum frequency among rows missing the first, then the third with maximum frequency among rows missing both. In each choice we can take a globally maximal column by extending its support. Earlier columns are absent on the rows being examined. The first restriction has size $Na+1$, and the second has size at least $N-2k=N(2a-1)>1$. Both are union-closed.

Index the bits by masks $1,2,4$. For each mask $`J\subseteq\{1,2,4\}`$, put
```math
t_J=\Pr(X\text{ misses every bit of }J).
```
Write a mask numerically as the sum of its listed bits. Thus $t_0=1$ and $t_1=a$. We have $t_2,t_4\ge a$, and $t_3\le t_5$ by maximality of the second choice. The discarded rows include exactly one row missing the first bit and no row missing two of these bits. Formula (3) therefore gives
```math
t_3\le\max\{(a+e)/2,\ 0.61804(a+e)-5.6e\},\qquad
t_7\le\max\{t_3/2,\ 0.61804t_3-5.6e\}. \tag{4}
```

When the corresponding restriction has size at most $50000$, we can replace the second argument of each maximum by $e d_0((a+e)/e)$ or $e d_0(t_3/e)$ respectively.

Möbius inversion gives
```math
p_i=\sum_J M_{iJ}t_J,\qquad z_i=\sum_J M_{iJ}t_J^2,\qquad
M_{iJ}=\begin{cases}
(-1)^{|i\cap J|}&i\cup J=7,\\[0pt]
0&\text{otherwise}.
\end{cases}
```
The second identity uses independence. Also $0\le p_i,z_i\le1$, $z_i\ge p_i^2$, and $f_i=p_i+s_i$ where
```math
s_3=s_5=s_6=e,\qquad s_7=(n-2)e\le 2a-1-2e,
```
with all other $s_i=0$.

## Two ranges and one extra coordinate

For $N\le 2^{50}$ we will use (1) with $C=\Phi$. In the range $N\ge 2^{50}$ put $C=1/\mu$, where
```math
\mu=2468459/4000000=0.61711475.
```
Here we use Jiang's scalar inequalities (K) and (M), given in [Proposition 3.1 of his preprint](https://arxiv.org/pdf/2609.08291), with the parameters of Section 5. In this range the second and third coordinates in (4) may be selected with the stronger bounds
```math
t_3\le\mu(a+e),\qquad t_7\le\mu t_3,
```
by his frequency bound on the two avoiding subfamilies.

If the all-zero cell has at least two rows, choose as fourth coordinate a most frequent element of this cell. The cell consists of all members of $\mathcal F$ missing the first three bits, so it is union-closed. Within it the fourth coordinate has frequency at least
```math
\beta=\begin{cases}
0.38196 &\text{in the independent range},\\[0pt]
1-\mu &\text{in the coupled range}.
\end{cases}
```
The first bound follows from the scalar estimate applied to the full uniform law of this cell, using $1-1/\Phi>0.38196$. The second is Jiang's theorem. If there are fewer than two such rows choose any remaining coordinate.

### Keeping the first four coordinates independent in both sampling rules

The following step is needed only in the coupled range. In Jiang's notation there are functions $A:[0,1]\to[0,1]$, $\psi:[0,1]\to[0,\infty)$ and weights $w_0=0.8102221$, $w_4=1-w_0$ satisfying
```math
h(xy+A(x)A(y)(\min(x,y)-xy))\ge\psi(x)\psi(y),
```
```math
w_0h(xy)+w_4\psi(x)\psi(y)\ge \tfrac C2(xh(y)+yh(x)).
```
The weights average entropies of two sampling rules. The first uses independent inputs. In the second sample the first four bits of each input independently of the other input, according to its correct marginal law on those four bits. On each later coordinate use Jiang's shared randomness. If $x$ is the absence probability given one input's history, replace it by
```math
x+A(x)(\mathbf1_{V\le x}-x)
```
with one fresh uniform $V$ shared by both inputs, then draw their bits using independent local randomness. Averaging over $V$ preserves each input's law. The conditional union-bit entropy given both histories is the left side of the first displayed scalar inequality.

Given all previous shared uniforms, the histories of the two inputs are independent with the same law. Thus for native conditional absence probabilities $x,y$ the expectation of $\psi(x)\psi(y)$ under the shared rule is at least $(\mathbb E\psi(x))^2$, by nonnegativity of variance. Integrating the second scalar inequality over two independent native histories gives a weighted lower bound $`C\,\mathbb E x\,\mathbb E h(x)\ge Ca\,\mathbb E h(x)`$ on every coordinate after the fourth.

On the fourth bit both rules are independent. Relative to the same lower bound, Chase–Lovett loses at most
```math
(C-\Phi)(\mathbb E x)\,\mathbb E h(x)
\le (C-\Phi)\max_{0\le u\le1}u h(u)
\le (C-\Phi)\frac{(\log3)^2}{4\log2}<0.0011 .
```
Here we used concavity and the tangent $h(u)\le\log3-u\log2$ at $2/3$.

In both ranges consider the conditional entropy
```math
H((X\cup Y)_{\rm tail}\mid X_{\rm prefix},Y_{\rm prefix})
```
for the **three-bit** prefix, averaging the two rules with weights $w_0,w_4$ in the coupled range. Just as for (1), condition additionally on full input histories at each step for the lower bound. Each pair of input prefixes has probability $p_i p_j$ under either rule. The entropy for such a pair is bounded above by the logarithm of the number of family rows in the output cell. We therefore obtain
```math
0\ge (Ca-1)\log N+\sum_i(Ca\,p_i\log p_i-z_i\log f_i)-\varepsilon,\tag{5}
```
where $\varepsilon=0$ in the independent range and $0.0011$ in the coupled range. We now strengthen (5).

## Three gains in the entropy estimate

### Deterministic absences in the remaining coordinates

Use this gain only in the independent range. Suppose $N\ge35$. Then $k>0.23N\ge8$. Put $q=N-k=aN$. Before revealing each successive bit, partition $E$ by the history so far. Let $h$ equal $N$ minus the current number of parts. If this bit splits $d$ parts, then $h$ decreases by $d$, with $d\le k$. Across all split parts, at most $h$ rows lack the bit, since at most $s-1$ lack it in a split part of size $s$. Thus at least $(q-h)_+$ rows belong to parts where absence is deterministic.

For an ordered pair of histories with one such deterministic absence and one split part, the slack in the scalar inequality is $(1-\Phi/2)h_2(r)$, where $h_2$ is binary entropy and $r$ is the split part's absence probability. Each split part has $s h_2(r)\ge2\log2$, by concavity in the two positive integer class sizes or by minimizing at sizes $1,s-1$. Counting both orders gives a gain of at least
```math
4(1-\Phi/2)\log2\,d(q-h)_+/N^2\ge0.529\,d(q-h)_+/N^2 .
```

Initially $h\ge N-8\ge q$, and it ends at zero. Write $v$ for the successive increases of $`(q-h)_+`$, so $`0\le v\le d\le k`$ and $`\sum v=q`$. Consequently
```math
\sum d(q-h)_+\ge\tfrac12(q^2-\sum v^2)\ge k(q-k).
```
Indeed $q\ge k$, and the vector $(k,q-k,0,\ldots)$, sorted, majorizes the vector of increases because its largest entry is at least $k$ and its two largest entries total $q$. Since $(1-a)(2a-1)\ge0.089$ on $[0.61711475,0.77]$, we may add $0.529\cdot0.089$ to (5) when $N\ge35$. We use no such gain for smaller $N$.

### Ordering the rows of each cell

For a non-top cell $i$ put $s=Np_i$ and $f=Nf_i$. Then $s\le f\le s+1$. Under independent sampling, when $s>0$ and both inputs lie in that cell, order all $f$ rows in the cell by nondecreasing cardinality. If the union is among the first $u=\lfloor f/2\rfloor$ rows, both inputs must also be among those rows. The conditional probability is thus at most $(u/s)^2$, whereas the uniform probability is $u/f$. For $f=s$ or $s+1$, checking parity gives
```math
u/f-(u/s)^2\ge 1/4-3/(4s).
```
The loss from the uniform upper bound $\log f$ is therefore at least $2(1/4-3/(4s))_+^2\ge1/8-3/(4s)$ by the binary divergence inequality. This event of two inputs in cell $i$ has probability $p_i^2$. Summing over the seven non-top cells and applying Cauchy–Schwarz gives the second gain
```math
\max\{0,(1-p_7)^2/56-3/(4N)\}.
```
The program uses an upper bound on $p_7$ from the box and $p_7\le 1-a$.

A second estimate is useful for large cells. For the same two independent inputs, let $J$ be the rank of the output among the $f$ rows. It dominates the larger of two independent uniform ranks from $1$ to $s$, since the $s$ eligible inputs occupy $s$ distinct positions. In particular
```math
\mathbb E\log(J/s)\ge \mathbb E\log\max(V_1,V_2)=-1/2
```
for independent uniforms on $[0,1]$, by rounding up $sV_1,sV_2$. Comparing the output to the probability distribution proportional to rank, or applying the variational formula for relative entropy, shows a loss against $\log f$ of at least
```math
\mathbb E\log(J/s)-\log((f+1)/(2s))
\ge \log2-1/2-2/s.
```
Consequently we may take the larger of the preceding diagonal gain and
```math
0.193\left(p_0^2+\frac{(1-p_0-p_7)^2}{6}\right)-2/N
```
by Cauchy–Schwarz on the six remaining non-top cells. In the coupled range credit only $0.81$ times the chosen nonnegative diagonal gain, since this argument applies just to the independent component.

### Input pairs with exactly one all-zero prefix

Suppose $Np_0\ge2$. For $j=1,\ldots,6$ with $p_j>0$ let $r_j$ be the frequency of absence of the fourth bit in the residual input cell $j$. Among the $Nf_j$ actual family rows in cell $j$ its absence frequency is at least $r_j-s_j/p_j$. For inputs with prefixes $0,j$ or $j,0$ the output has prefix $j$. Its absence probability on bit four is at most $(1-\beta)r_j$, because the fourth bit was sampled independently between the inputs in **both** rules. Thus the binary divergence lower bound supplies an entropy loss at least $2(\beta r_j-s_j/p_j)_+^2$ for each such pair.

The total residual absence frequency is at least $a$. Cell zero contributes at most $(1-\beta)p_0$, and the top cell contributes at most $p_7$. Since $\sum_{j=1}^6 s_j=3e$, summing both orientations and applying weighted Cauchy–Schwarz proves an additional gain
```math
\frac{4p_0}{1-p_0-p_7}
\left(\beta\big(a-p_7-(1-\beta)p_0\big)-3e\right)_+^2 .
```
Use zero for this gain when its denominator vanishes or the cell-size condition cannot be certified. This gain concerns disjoint input pairs from the two diagonal estimates. Unlike the diagonal gain, it applies at full weight in both ranges.

## Certifying the contradiction to (5)

The program splits $25\le N\le 2^{50}$ into overlapping intervals $[N_0,N_1]$ and treats $N\ge2^{50}$ in a single unbounded interval. Put $e_-=1/N_1$, $e_+=1/N_0$, taking $e_-=0$ in the final interval. For each interval the program covers (2)–(4) by boxes in $t_1,\ldots,t_7$. It rounds the variable ranges outwards. The routine `constrain` tightens them using (4), $t_2,t_4\ge t_1$, $t_5\ge t_3$, and $p_i\ge0$. In (4) it uses $e_+$ in the positive terms and $e_-$ in the negative ones. The stronger form is applied only where the upper bound on the corresponding normalized size is at most $50000 e_-$. For a linear inequality $p_i\ge0$ with box maximum $H$, each signed summand can fall by at most $H$ from its maximum. This accounts for the corresponding coordinate updates.

For a box with $a\ge a_0$, round $C$ down to $C_0$ (using $1.61803398$ before fixed-point conversion in the independent range) and let $w=C_0a_0$ rounded down. Take upper bounds $s$ for the individual $s_i$. In the independent range set $`N_*=N_0`$ if $`w\ge1`$ and $`N_*=N_1`$ otherwise. In the coupled range take $`N_*=N_0=2^{50}`$, because $`Ca\ge1`$ before rounding by (2), so we may first replace $`\log N`$ by $`\log N_0`$. Since $`Ca-w\ge C_0(a-a_0)`$ and $`-\sum p_i\log p_i\le\log 8`$, the right side of (5) is at least
```math
(w-1)\log N_* + C_0(a-a_0)\log(N_0/8)
+\sum_i\left(wp_i\log p_i-z_i\log(p_i+s)\right)-\varepsilon . \tag{6}
```
The program adds lower bounds on the gains detailed above, according to the range. For the last gain it uses a lower bound on $p_0$ in the numerator's prefactor, upper bounds on $p_7,p_0$ inside the positive part, and an upper bound on the denominator.

For one cell, suppose $p\in[p_-,p_+]$ and $z\in[z_-,z_+]$. Fix any common slope $L$. At each endpoint $z$ separately choose any $x>0$. Convexity in $p$ gives
```math
wp\log p-z\log(p+s)-Lp\ \ge\space
wp(\log x+1)-wx-z\log(x+s)-\frac{z(p-x)}{x+s}-Lp.
```
The minimum of the right side is attained at an endpoint of the $p$ interval. Interpolate the two resulting lower bounds in $z$. This works because the left side is affine in $z$ for fixed $p$. Adding back $Lp$ gives a lower bound of the form $A+Lp+Rz$. The routine `row` implements this step. The choices of $L,x$ affect efficiency only.

Substituting $p=Mt$ and $z=M(t^2)$ now bounds (6) from below by a constant plus a sum of seven **separate univariate quadratics**. Their exact minima on the coordinate intervals occur at endpoints or at an interior vertex. A positive lower bound excludes the whole box. Otherwise the program subdivides a coordinate interval into two closed subintervals and repeats. Every branch either proves infeasibility or proves strict positivity. This contradicts (5).

## Reproduction and rounding

Compile and run in a directory containing the source.

```sh
g++ -O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=all Sharp.cpp -o Sharp
./Sharp
```

In the first loop $d_0(T)$ is represented exactly at scale $1000$. The program rounds down $x$ and $r$, bounds $x^2$ from above using the next grid point, and checks that the lower bound on $r-x^2$ is nonnegative before squaring. The checked run visited 157,795 boxes in the independent range and 62,852 in the coupled range after constraint propagation. The number of boxes may depend on the floating-point suggestions for $L,x$. All bounds are checked with integer arithmetic, using scale $Q=2^{28}$, signed floor and ceiling division, and signed 128-bit intermediate products. For the chord the slope is rounded down and its intercept is lowered to keep the bound valid at $z_-$. The sanitizer is included to detect any signed overflow.

For the logarithm routine, write the input as $2^k u$ with $1\le u\le2$, $|k|\le32$. At scale $R=2^{47}$ the routine `series` sums the first 18 terms of $2\sum_{j\ge0}t^{2j+1}/(2j+1)$ for $t=(u-1)/(u+1)\le1/3$. The omitted tail is at most $2\cdot3^{-37}/(37(1-1/9))<1/R$. The rounded-down $t$ and its square have errors at most $1/R$ and $2/R$. Each subsequent odd power has error at most $2/R$ by induction, since $1+2/3+2/9<2$. Each term after division and doubling loses at most $6/R$. Thus the error for one series is at most $109/R$, and combining it with $k$ times the series for $\log 2$ loses at most $33\cdot109/R<8192/R$ in either direction. Subtraction of 8192 at scale $R$ followed by floor conversion gives the lower logarithm. Adding 2 at scale $Q$ gives an upper bound.
