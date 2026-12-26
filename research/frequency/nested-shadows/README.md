# Frankl's conjecture at cube density 1/20

Research note, 26 December 2026. Computer-assisted proof for independent review.

[Exact checker](check.py) · [Certificate](certificate.json.gz) · [Expected output](checked.log) · [Direct edge tests](test_edges.py) · [Previous paper, version 2](https://hexagonmath.org/2612.08301v2)

## Statement

Let $\mathcal F$ be a finite union-closed family on its nonempty union $I$, with $n=|I|$.
If

$$
|\mathcal F\cup\{\varnothing\}|\ge 2^n/20,
$$

then some point occurs in **strictly more than half** the sets, unless $\mathcal F$ consists of all unions of blocks of a partition of $I$. In that case every point has frequency exactly half.

More generally take positive, inclusion-nondecreasing weights $V$ on $\mathcal F$, normalized by $V(I)=1$. The same conclusion holds for weighted frequency if $\sum V\ge 2^n/20$. The exceptions require constant weights too.

For a strict counterexample on 16 points, counting the empty set whether or not present, the proof gives at most **3,243 sets for odd size and 3,230 for even size**. For any strict counterexample with original size $s$ and maximum degree $d$, padding as in [Corollary 8 of the previous paper](../shadow-density/main.pdf) gives $2(s-d)<2^n/20$. These are necessary conditions. The unrestricted conjecture remains open.

The method starts with [Aguilera's shadow ordering and transfer](https://hexagonmath.org/2612.08211v1). We use Sections 2–5 and 7 of [Long, *Frankl's conjecture at cube density 3/50*, v2](../shadow-density/main.tex), denoted by [L] below. There are two new steps. We recover a boundary contribution on edges that leave a larger generator level, and we bound sums of signs on several overlapping suffixes of the order. The second step needs the cost of omissions, so we keep it as a variable throughout.

## 1. Reduction to sections

Complement the rows to obtain an intersection-closed family $D$ containing $\varnothing$, with nonincreasing weights $W(X)=V(I\setminus X)$ and $W(\varnothing)=1$. Write

$$
\alpha=2^{-n}\sum_{X\in D}W(X),\qquad
t_i(D)=2^{-n}\sum_{X\in D}W(X)(2\mathbf1_{i\in X}-1).
$$

Assume all signs $t_i(D)$ are nonnegative. For $i\notin A$, let $K_i^A$ be the downset of subsets $y$ of $I\setminus(A\cup\{i\})$ such that some row omits $i$ and contains $A\cup y$. Use the uniform probability measure $\mu$ on the relevant cube. Starting at $A=\varnothing$, choose a remaining coordinate minimizing $\mu K_i^A$ if this minimum is below $1/3$, and adjoin it to $A$. Label coordinates by order of choice. For a complete order put

$$
E_t=\{x\subseteq\{t+1,\ldots,n\}:[t-1]\cup x\in D\},\qquad
\kappa_t=\mu(\downarrow E_t)=\mu K_t^{[t-1]}<1/3 .
$$

Rows in $E_t$ have first zero at $t$. Only the top row lies outside this decomposition, if present. The last two sections are empty. Each nonempty section contains the empty tail by intersection, as in [L, Section 4].

We prove $\alpha<1/20$ for complete orders in dimensions at least seven, assuming distinct columns for dimensions seven through nine. This suffices for the weighted theorem by the induction of [L, Section 7], with the following detail about the order of reductions. **First** remove twins (two identical columns), if any. The projection reflects inclusion and doubles density, preserves the other signs, and the partition conclusion lifts. With distinct columns, adding a missing top row with positive weight at most the smallest existing weight keeps columns distinct, preserves the weight conditions, and makes every sign positive. Strictly positive signs force a complete order by [L, Section 4]. In dimensions at most six use the elementary argument of [L, Section 7]. Thus the top is present. With the top present the same section of [L] handles rows missing one or two points, dimensions at most six, and every stopped order. Those arguments use the threshold only to ensure the induction hypothesis survives projections of nondecreasing normalized density. This proves the reduction. For the ordinary result, adjoining a missing empty set makes all dual signs strictly positive if there was no strict majority.

## 2. Boundary stability for a downset

Normalize edge counts in a $d$-cube by $2^d$. Write $P(K)$ for the total edge boundary and $b_i$ for its part in direction $i$. Let $w=\mu K$, $b=\max_i b_i$ and $v_0=w-b$. Unused coordinates may be added freely. For downsets we prove

$$
P(K)\ \ge\ 2w+v_0/3\qquad (w\le1/3). \tag{1}
$$

Consequently, for **any** $H\subseteq K$, with $e(H,K^c)$ counting edges between the two sets in the same normalization,

$$
P(K)+\tfrac13 e(H,K^c)\ \ge\ 2w+\tfrac13\mu H. \tag{2}
$$

Indeed, in a direction attaining $b$, at most $w-\mu H$ of the boundary edges start outside $H$.

Here are the details of (1). Put $f(j)=\sum_{r=0}^{j-1}\operatorname{popcount}(r)$. By [Harper's cube inequality](https://doi.org/10.1137/0112012), the minimum boundary at $z=j/2^d$ is $\phi(z)=(dj-2f(j))/2^d$. We use [L, Section 2] for $\phi(z)\ge z$ up to $2/3$, $\phi(z)\ge2z$ up to $1/3$, symmetry, and $\phi(z)=z+\phi(2z)/2$ up to $1/2$. As in [L, Section 8] let

$$
x=\min(z,1-z),\qquad
\psi_0(z)=\min(2x,1-x),\qquad \psi_{p+1}(z)=x+\psi_p(2x)/2 .
$$

These piecewise linear lower bounds on $\phi$ have knots among $(i+r)/2^p$ for $0\le i<2^p$ and $r=0,1/3,1/2,2/3,1$.

For the Walsh expansion of $\mathbf1_K$ in characters $\prod_{i\in S}(-1)^{x_i}$, each singleton coefficient is $b_i$ by downward closure. Parseval gives total nonconstant squared mass $w(1-w)$ and degree-weighted squared mass $P(K)/2$ (take the squared difference across each coordinate). Hence

$$
P(K)/2\ge 2w(1-w)-\sum_i b_i^2\ge 2w(1-w)-bP(K).
$$

For $w\le1/4$ this yields $P(K)-2w\ge(4w/3)(1-4w+2v_0)\ge2v_0/3$, since $(1-4w)(2w-v_0)\ge0$. Splitting at a direction attaining $b$ gives faces of densities $w+b,w-b$. If $v_0\le1/12$, then $\phi(v_0)\ge4v_0$ by the recurrence, while $\phi(w+b)\ge w+b$. Adding the crossing edges gives $P(K)\ge b+(w+b+4v_0)/2=2w+v_0/2$.

For the remaining rectangle the function `stability()` uses two face splittings. Here are all the bounds used in the finite check.

* Take $M=384$, $S=1024$. Use closed bins $[i,i+1]/M$ for $w$ and $[j,j+1]/M$ for $b$. It suffices to take $0\le j\le i<M/2$, reflecting a downset of density above half by complementing both the family and all bits. Endpoints may use either applicable bin. The bounds below are in units $1/(MS)$.
* In each box take the maximum of three lower bounds. The first is $MS$ times the smaller endpoint value of $\psi_4$ (all knots are on the grid). The second is $\lfloor4S\min_{r=i,i+1}r(M-r)/(M+2j+2)\rfloor$ by Parseval. The third is $Sj$ plus half the sum of the two face bounds rounded down.
* The zero face can use bins $i+j,i+j+1$ and the one face bins $i-j-1,i-j$, clipped to $[0,M-1]$. Take the smaller bound in each pair. On the first pass the face bounds use only $\psi_4$. On the second pass use the first-pass minimum over all possible directional bins through $2j+1$ and through the reflected density bin. This is valid since each directional boundary on a face is at most twice its parent value, and at most the smaller of the face density and its complement. Prefix minima implement this step.
* For $M/4\le i<M/3$ and $i-j+1>M/12$ the second-pass bound $B$ satisfies $3(B-2S(i+1))\ge S(i-j+1)$ in all 2,576 boxes. These cover the remaining cases.

## 3. The transfer with a second cutoff

Work first with uniform weights on an ideal $E$ of $E_t$ retained at one positive weight level. Write $d=n-t$, $K=\downarrow E$ and $X=x(y)$ for the intersection of rows containing $y\in K$. The class of $X$ consists of its $J_X$ generators $y$ with this closure. Write $J(y)=J_X$ and $O(y)=X\setminus y$. Set $v(y)=1/J(y)$, extended by zero outside $K$, and $O=\varnothing$ there. By [L, Section 3], $v$ decreases, and with $\partial_i$ denoting the sum of absolute edge differences in direction $i$ divided by $2^d$,

$$
m=\mathbb E v,\qquad G_i=2\mathbb E[v\mathbf1_{i\in O}],\qquad
G=\sum_i G_i,\qquad T=\sum_i t_i(E)=G-\partial v.
$$

Here $\partial=\sum_i\partial_i$. For the empty ideal take all quantities zero. Integrating in the level gives the corresponding quantities for the weighted section, since the ideal preserves the entire class of every retained row. In particular the weighted generator density is $W([t-1]\cup X)/J_X$.

Use $x_j=\mu\{y\in K:J(y)=j\}$, $H_j=\{v\ge1/j\}$, $z_j=\mu H_j$, $p_j=1/(j(j+1))$ and $r_j=2f(j)/j$. Then $z_j=\sum_{i\le j}x_i$, $m=\sum x_j/j$. The contribution $G^{(j)}$ from size $j$ classes is at most $r_j x_j/j$ by counting internal edges of each class.

Let $c$ be any number in $[0,1]$ with $\phi(z)\ge cz$ for dyadic $0<z\le1-\kappa_t$. In a fixed dimension it suffices to check the densities of the actual forcing faces and their subsets. By [L, Sections 3–4] this controls every column on the section and all its ideals. Put $\tau_{\ell j}=\min(1,(2-j/\ell)_+)$.

For integers $q\ge\ell\ge2$ and any $a,u\ge0$ the new bound is

$$
T+a m+uG\le\sum_{j\ge1}A_j x_j-\sum_{\ell\le j<q}p_j(\phi(z_j)-2z_j), \tag{3}
$$

$$
\begin{aligned}
A_j={}&\frac{a+(1+u-c\tau_{\ell j}\min(1,q/j))r_j}{j}\\
&-\frac{2}{\max(j,\ell)}
-\min\left(\frac1{3q},(1/j-1/\ell)_+\right).
\end{aligned}
$$

We also use (3) with $q=\infty$ (encoded as zero), allowing $\ell=1$ in that case. This is the original cut of [L, Section 5] with the extra $uG$ term.

**Proof.** Fix $r\ge q$. In the proof of the transfer inequality in [L, Section 3] retain only destinations $X$ with $J_X\le r$. This keeps every incoming arrow at each retained destination, as required by the grouping argument. The weight in the column calculation becomes $v(y)\tau_{\ell,J(y)}\mathbf1_{H_r}(y)$ on $K$ and zero elsewhere. It is decreasing, so the same compression argument applies. Edges from $H_{\ell-1}$ to $H_r^c$ have not been used. On those edges $(v-1/\ell)_+$ drops to zero. Counting these drops separately gives

$$
\partial(v-1/\ell)_+\ge
c\sum_{i\le r}\tau_{\ell i}G^{(i)}
+\sum_{j<\ell}p_j e(H_j,H_r^c).
$$

Average with probabilities $q p_r$ for $r\ge q$. The survival factor for a destination of size $i$ is $\min(1,q/i)$. The remaining boundary is $\partial\min(v,1/\ell)=\sum_{r\ge\ell}p_r P(H_r)$ by additivity on decreasing edges.

For $j<\ell$ assign amounts $0\le d_j\le p_j$ totaling $1/(3q)$, filling the largest $j$ first. This is possible since $\sum_{j<\ell}p_j=1-1/\ell$. For every $r\ge q$, apply (2) with $K=H_r$, $H=H_j$ and average with weights $3q d_j$. This gives

$$
P(H_r)+q\sum_{j<\ell}p_j e(H_j,H_r^c)\ge 2z_r+q\sum_{j<\ell}d_j z_j .
$$

Summing with weights $p_r$ leaves the extra payment $\sum_{j<\ell}d_j z_j$. Its coefficient on $x_i$ is exactly $\min(1/(3q),(1/i-1/\ell)_+)$. Use Harper for the remaining levels and $\sum_{r\ge\ell} p_r z_r=\sum_i x_i/\max(i,\ell)$. All coefficients multiplying $G^{(i)}$ in the resulting upper bound are nonnegative. This proves (3).

## 4. Certifying section scores

Each of the sixteen tables in `certificate.json.gz` proves a bound $T+a m+uG\le B$ whenever $\kappa_t\le h$. The parameters $(a,u,h,B)$ are stored as integers with divisors $(300000,300000,12288,10^6)$. [The log](checked.log) lists all parameters. The fifth field covers $[0,h]$ by consecutive intervals beginning at zero. On $[l,r]$ the upper bound on every $z_j$ is $r$, while $c$ is the minimum of 1 and $\psi_p(z)/z$ for $0<z\le 1-l$. Check positive knots and the right endpoint, since the ratio is monotone on each linear piece.

A record consists of the right endpoint in grid units $1/12288$, a cutoff $H$, profile depth $p$ and tree. Internal nodes split at $z_j$ equal to a specified knot, with both children including equality. Indices $j$ start at one and knot indices at zero. A leaf begins with zero and has triples $(\ell,q,w)$ of cuts and positive integer weights. Normalize the weights to sum to one and average (3). Round the coefficient of each nonnegative $x_j$ upwards, separately for the base $(a-2+(1+u)r_j)/j$ and the increment per cut in units $10^{-13}$. The increment is zero for $j\ge 2\ell$. Denote the averages by $b_j$. Take

$$
M=\max\left(0,\frac{a+9(1+u)-2}{512},\max_{H<j\le512} b_j\right).
$$

The middle term is rounded up too. This handles arbitrarily large classes since $r_j\le\log_2 j$ and $(a+(1+u)\log_2 j-2)/j$ decreases for $j\ge512$, with $\ell\le512$. Put $b_{H+1}=M$. The averaged right side is bounded above by

$$
Mr+\sum_{j=1}^H\left[(b_j-b_{j+1})z_j-e_j(\psi_p(z_j)-2z_j)\right].
$$

Here $e_j$ is $p_j$ times the normalized weight of cuts with $\ell\le j<q$, rounded **down** in units $10^{-13}$ divided by the total integer weight. The profile excess is checked nonnegative. The dropped terms beyond $H$ have the right sign by $\phi(z)\ge2z$. On the ordered region $0\le z_1\le\cdots\le z_H\le r$, it suffices to use knots including $r$. On each product of knot intervals a block of equal non-knot variables could move either way, so it cannot occur at a vertex. The checker maximizes by successive prefix maxima as in [L, Section 8]. All 7,253 leaves pass. Integration in the weight level preserves each bound.

We also need the following less expensive inequalities at a section with $\kappa_t\le h$.

$$
\begin{aligned}
0\le m&\le h,\qquad 0\le G\le h/2,\qquad T+2m\le G,\\
G&\le (l-1)m+2^{-l}h\quad(l=0,1,\ldots),\\
T+a m&\le h+\max_{0\le z\le h}((a-1)z-\psi_6(z)),\\
T+a m&\le (a-2)h \quad(a\ge3).
\end{aligned} \tag{4}
$$

For the first line use $2f(j)\le j^2/2$ by bipartiteness, and integrate $\phi(z)\ge2z$ on superlevel sets of $v$. For the second line, $r_j\le l-1+j/2^l$. The minimum over integer $l$ occurs at $b=\lfloor\log_2 j\rfloor$ by consecutive differences. Write $j=2^b+y$. Then $2f(j)=b2^b+2y+2f(y)$, and for $y>0$, $2f(y)\le y\log_2 y\le y(b-1+y/2^b)$ by $\log_2 x\le x-1$ on $(0,1]$. The case $y=0$ is immediate. For the third line take $l=0$ and use coarea over $[0,1]$. The last line follows from the first two with $l=0$.

## 5. Small sections and dimensions

For uniform ideals in dimension $d$ put $Q(k)=dk-2f(k)$, $k\le\lfloor2^d/3\rfloor$. List generator class sizes in nondecreasing order. A nonempty ideal includes the empty tail, whose class has size one. If a part $j$ ends at cumulative size $k$, the unnormalized contribution to the upper bound on $T+a m$ from the original cut is

$$
a+(1-c\tau_{\ell j})r_j-\frac{Q(k)-Q(k-j)}{\max(j,\ell)} . \tag{5}
$$

This is (3) at $q=\infty$ by telescoping. Equal parts have equal denominators. The formula holds for arbitrary real $a$.

For $d=2,\ldots,6$ the checker `sign_table` enumerates every such list, including the initial one, and also allows the empty ideal. At final size $k$ take $c=\min(1,\min_{1\le i\le 2^d-k}Q(i)/i)$, using that the ambient section shadow has at least $k$ generators. All forcing faces have dyadic denominator dividing $2^d$. Minimize the sum (5) at $a=0$ over $1\le\ell\le8$. For $b$ rows the unnormalized sign is an integer congruent to $bd$ modulo two, so round down to that parity. Now add $ab$, maximize and divide by $2^d$. This rounding precedes integration over weight levels.

For $n=7,8,9$ use a separate estimate. In the first section every positive level contains the empty tail because $W(\varnothing)=1$. If the ideal has $k$ generators and $d=n-1$, put $r=\lceil\log_2 k\rceil$. We claim at least

$$
M(k)=1+\left\lceil r/(1+d-r)\right\rceil
$$

classes have size one. The support has at least $r$ points. For each such point $x$ take a minimal nonempty row of $D$ inside the closure of $\{x\}$ in the ideal. This row belongs to the ideal, and it must be a singleton $\{j\}$ since otherwise intersection closure would make its points twins in $D$. Any full row containing $x$ contains $j$, by intersecting with a witnessing row of the ideal. If $b$ support points choose the same $j$, at least $b-1$ other points are forbidden in $K_j^\varnothing$. The minimizing rule gives $k/2^d\le\kappa_1\le\mu K_j^\varnothing\le2^{-(b-1)}$, so $b\le1+d-r$. Each chosen singleton has a unit class since the empty tail is present. Counting the empty class proves the claim.

Use (5) with $\ell=1$ (the transfer term vanishes). For each possible required number $M$ of initial ones initialize the value at $M$ to $Ma-Q(M)$. In increasing order of part $j$, and then increasing total $k$, maximize against the value at $k-j$ plus (5). This permits repetitions. Retain final sizes requiring $M$ initial ones. Later sections need only one initial one when nonempty, and may be empty.

Apply the resulting bounds to $\alpha+\sum_{i>1}t_i(D)$, multiplied by $2^n$. The section coefficients $a$ are 1 for $t=1$ and $t-2$ otherwise. The top adds at most $n$. The totals at $n=7,8,9$ are at most $3,9,149/6$ respectively, all strictly below $2^n/20$.

## 6. Coupling the suffix sums

Write $m_t,G_t,T_t$ for the weighted section quantities and $B_s=\sum_{i>s}t_i(D)$. For $t\le s$ the sign sum restricted to coordinates beyond $s$ in that section is at most both

$$
T_t+(s-t)m_t\qquad\text{and}\qquad (1-c_s)G_t,
$$

where $c_s$ is any admissible compression constant for $\kappa_{s+1}$. The first inequality discards $s-t$ signs each at least $-m_t$. For the second, restrict the zero-truncation transfer to directions beyond $s$ and retain only columns beyond $s$. For each such column $i$ fix any trace on the bits between $t$ and $s$. On this face, the forcing event can be taken to be the complement of the corresponding slice of $K_i^{[t-1]}$, with bit $t$ fixed to zero. Indeed a witness omitting $i$ intersects a row of the section containing the generator to give a witness in the section, retained in the ideal. By downward closure this slice contains $K_i^{[s]}$, whose density is at least $\kappa_{s+1}$. Apply compression on each face as in [L, Section 3]. Thus at least a fraction $c_s$ of the omission term for the retained columns is paid by movement in the retained directions. Their omission term is at most $G_t$. Integrate over ideals.

For $t>s$, the fixed bits contribute $t-s-2$ to the suffix sign of each row. Use the second early bound through section $j$ and the first thereafter. For $0\le j\le s\le\min(N,8)$ this gives

$$
\begin{aligned}
0\le B_s\le{}&U_s+\sum_{t=1}^j 2^{-t}(1-c_s)G_t\\
&+\sum_{j<t\le s}2^{-t}(T_t+(s-t)m_t)\\
&+\sum_{s<t\le N}2^{-t}(T_t+(t-s-2)m_t).
\end{aligned} \tag{6}
$$

We use $N=8$ for $n=10$ and $N=9$ otherwise. For a strict unweighted counterexample after adjoining the empty set, replace the left zero by $\epsilon(n-s)2^{-n}$, with $\epsilon=1$ for odd size and 2 for even size. Indeed each unnormalized dual sign is positive with that parity.

### Tail terms

The objective is $\alpha\le U+\sum_{t\le N}2^{-t}m_t$. For $10\le n\le17$ use

$$
U=2^{-n}\left(1+\sum_{t=N+1}^{n-2}\lfloor2^{n-t}/3\rfloor\right),\qquad
U_s=(n-s)2^{-n}+\sum_{t=N+1}^{n-2}2^{-t}h_{t,s}.
$$

The leading terms cover the top row. With $k=t-s$, use the following upper bounds on $T_t+(k-2)m_t$.

| Range | $h_{t,s}$ |
| --- | --- |
| $k\le2$ | $247/20000$ |
| $k=3$ | $1477/50000$ |
| $k=4$ | $9/100$ |
| $k\ge5$ | $(k-4)\lfloor 2^{n-t}/3\rfloor/2^{n-t}$ |

The first three follow from the score tables with $(a,u)=(3/10,1/15),(5/4,0),(2,0)$ using nonnegative mass and omissions. For these three we may take the smaller of this bound and the parity calculation of Section 5 when $n-t\le6$. The fourth uses (4).

For $n\ge18$ take $U=2^{-N}/3$ by summing the geometric series, including space for the top. For $U_s$ take the infinite sum over $t>N$ with no top term and the last line replaced by $(k-4)/3$. After index $L=N+5$ the series contributes $(L-s-2)2^{-L}/3$. To verify this upper bound, the terms starting at $t=n-1$ contribute $2^{-n}4(n-s-4)/3$. Further, the integer floors save at least $2^{-n}(2+3+4)/3$ from indices $14,15,16$ since $s\le8$ and $2^{n-t}\bmod 3\ge1$. Together these cover $(n-s)2^{-n}$ since $n-s\ge10$.

### Checking the linear combinations

The four trees in `boxes` have 5, 10, 32 and 96 leaves for $n=10,11,12$ and $n\ge13$. The last tree is reused with each of the finite and infinite tails. The root covers $[0,1/3]^N$ for the $\kappa_t$. A node $(i,k,L,R)$ splits at $\kappa_i=k/12288$ with both children including equality. Section indices start at one. For a finite dimension the upper endpoint may be rounded down to a multiple of $2^{-(n-t)}$ when the grid permits. For $c_s$ use the lower endpoint for $\kappa_{s+1}$ and profile depth six, or zero with no endpoint.

Leaf entries following the initial zero give a label, indices and a positive multiplier in units of $10^{-12}$. Start with the upper bound on $\alpha$. Add the following nonnegative slacks with these multipliers.

| Label | Inequality used |
| --- | --- |
| `S` | (6) with indices $s,j$, subtracting the lower bound from the upper bound |
| `M` | $m_t\le h$ with $h$ the upper endpoint |
| `power` | Second line of (4), with integer $l$ |
| `phi` | $T_t+2m_t\le G_t$ |
| `Q` | Indexed section score after checking its shadow cap |
| `l` | Third line of (4), with four times $a$ stored |
| `R` | Section 5 parity score with $1000a$ stored |

Each sign coefficient cancels exactly. A positive residual coefficient on $m_t$ or $G_t$ uses $1/3$ or $1/6$ respectively. A negative one uses zero. The largest upper bound rounded up to nine decimal places is **0.049997322**, in dimension 12. This proves the required strict inequality and hence the theorem. The same combinations with positive sign lower bounds give the two 16-point ceilings.

## 7. Reproduction and scope

From this directory run the following with Python 3.10 or later and only the standard library.

```sh
python3 -IBS check.py > replay.txt
diff -u checked.log replay.txt
python3 -IBS audit_scores.py
python3 -IBS test_edges.py
```

The search used floating-point linear programming to suggest subdivisions and multipliers. In each section one can replace each profile excess on its current interval by the lower convex envelope and use dual weights on the cuts. Subdivide where this relaxation loses too much. For (6), maximize the mass bound on a shadow box subject to the listed inequalities, splitting boxes when necessary. Only the stored certificate enters the proof. The checker uses rational arithmetic and outward integer rounding. [A second implementation](audit_scores.py) uses exact fractions, a triangular-wave expansion of the profile and suffix maxima to check all section leaves without coefficient rounding. The edge tests are separate diagnostics on 951 downsets and all 5,096 nonempty intersection-closed families through dimension four. These checks do not replace independent review of the mathematical reductions.
