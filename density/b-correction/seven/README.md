# The first-level correction to Ellis–Leader on the seven-cube

**Theorem.** For every $A\subseteq Q_7$ of density $c\le1/2$, with $f=2\mathbf1_A-1$,
$$
 I(f)+B(f)\ge g(c)=F(c)+2c.
$$
Here $I$ is total influence, $B=\sum_i|\widehat f(\{i\})|$, and $F$ is the influence of a binary initial segment of density $c$. Below half density the inequality is strict if $B>0$. This includes all balanced sets with $W_3>3W_5+7W_7$. The proof uses the spacing of edge counts and works without enumerating Boolean functions. [Normalization and the proposed inequality](../README.md) · [Antipodal reflection identity](../reflections.md) · [Ellis and Leader](https://arxiv.org/abs/1609.04270)

## How the degree-three contribution cancels

Let $N=2^n$, $k=|A|$, $q=g(c)-I-B$, $V=4c(1-c)$ and $W_l=\sum_{|S|=l}\widehat f(S)^2$. Write $\nu=\sum_{l\ {\rm odd}} W_l$ and $D(c)=g(c)-2V$. Parseval gives $V=\sum_{l\ge1}W_l$. Since $I=\sum_l lW_l$, the following identity is exact:
$$
 I=2V+\nu-2W_1+H,\qquad H=\sum_{l\ge4}(l-2-\mathbf1_{l\ {\rm odd}})W_l\ge0. \tag{1}
$$
In particular, when $B=0$ the entire odd mass costs at least an extra $\nu$ in influence.

For $n\ge6$, add $n-6$ copies of (1), in the form $q=D-\nu+2W_1-B-H$, to the [reflection bound, equation (3)](../reflections.md). This gives
$$
 (2n-6)q\le (n-6)D(c)-(2n-8)(B-W_1)
       -(n-6)H-2\sum_{l\ge5,\,l\ {\rm odd}}(l-3)W_l . \tag{2}
$$
All three deductions from the scalar term are nonnegative, since $|\widehat f(\{i\})|\le1$. At $n=7$, (2) gives $8q\le D(c)$. In the balanced case one can see the cancellation directly. Reflection gives $7q\le W_3-3W_5-7W_7\le\nu$, whereas (1) gives $q\le D(c)-\nu$. Thus a large positive $W_3-3W_5-7W_7$ cannot escape both tests.

There is a useful refinement of (2). Let $d_i$ be the absolute imbalance between section sizes in direction $i$, so $|\widehat f(\{i\})|=2d_i/N$. Put $E(s)=\sum_{t<s}\operatorname{popcount}(t)$ for $t=0,\ldots,s-1$, $M(s)=E(s)-\min(s,N-s)/2$ and
$$
 R(k,d)=M(k+d)+M(k-d)-2M(k).
$$
The reflection proof bounds $R(k,d)\le2d$, or $R(k,d)\le d$ if $k+d\le N/2$. Keeping the exact value subtracts a further $(2/N)\sum_i(2d_i-R(k,d_i))$ from the right side of (2).

## A sharp scalar bound in every dimension

For every $0\le c\le1/2$, we have $0\le D(c)\le 2/9$. To prove it, let $T(y)=F(y)/2$ be the Takagi function, with $T(y)=\|y\|+T(\{2y\})/2$; $\|y\|$ means distance to the nearest integer. The binary profile recursion gives $D(c)=J(2c)$ for $J(y)=T(y)-2y(1-y)$ on $[0,1]$. Writing $t=\|y\|$ and $r(t)=t(1-2t)$ gives
$$
 J(y)=r(t)+\tfrac12 J(\{2y\}).
$$
The first two contributions total $r(t)+r(\|2t\|)/2$. For $0\le t\le1/4$ this is $2t-6t^2$, and for $1/4\le t\le1/2$ it is $4t-6t^2-1/2$. Each quadratic has maximum $1/6$. The remaining pair contributions are discounted by powers of $1/4$, so $J\le(1/6)/(1-1/4)=2/9$. Nonnegativity follows from $r\ge0$. At $c=1/3$ all folded iterates have $t=1/3$ and equality holds. For even $k$ on the seven-cube, $2c=k/64$ has denominator dividing 32. After four doublings its distance to the nearest integer is either zero or $1/2$, at both of which $r=0$. Only the first two pairs can contribute and $D(c)\le5/24$. [Binary profile in the density paper](../../frankl_density.tex) · [Allaart and Kawamura on the Takagi function](https://arxiv.org/abs/1110.1691)

## The edge-count gap and strictness

Let $e(A)$ be the internal edge count and $b=\sum_i d_i$. In raw units,
$$
 (N/2)q=k+2e(A)-2E(k)-b\equiv(n-1)k\pmod2,
$$
because every $d_i$ has the parity of $k$. On the seven-cube a positive deficit would therefore be at least $2/64=1/32$. But (2) gives $q\le(2/9)/8=1/36$. This proves the theorem.

For strictness suppose $q=0$, $k<64$. A nonzero imbalance $d$ costs $6d(64-d)/64^2$ in (2). At odd $k$ all seven are nonzero and the total cost is at least $7\cdot6\cdot63/64^2>2/9$. At even $k$, two nonzero imbalances cost at least $2\cdot6\cdot2\cdot62/64^2>2/9$. A single imbalance $4\le d\le60$ already costs at least $6\cdot4\cdot60/64^2>2/9$. A single $d=62$ forces $k=62$, where $D(62/128)=49/512$ is below its cost. The remaining possibility is a single $d=2$. Since $k+2\le64$, the refined reflection term adds at least $2/64$ to its cost, for a total of $109/512>5/24$. Each case contradicts $q=0$.

For a balanced equality case there is a further structural restriction. Let $s=|A\setminus(-A)|$, so $\nu=s/64$. By (1), $s/64\le D(c)\le5/24$ and parity makes $s$ even, hence $s\le12$. For each direction define $C_i$ as $e(A)$ minus the average of the two reflected internal edge counts. Both reflections have size $k$ and $e(A)=M(k)$, so $C_i\ge0$. Antipodal internal edges occur in pairs, making each $C_i$ an integer. The reflection identity gives $\sum_i C_i\le (128/4)\nu=s/2\le6$, since all odd Fourier weights start at three. At least one $C_i$ is zero. Both antipodal reflections in that direction must attain the extremal edge count. This is a necessary condition on ties; classification of all such sets is open here.

## What extends past seven

For $n\ge7$, (2) gives the uniform additive estimate
$$
 I+B\ge g(c)-\frac{n-6}{9(n-3)}
$$
and the exact inequality at any size with $D(c)=0$, including $c=1/4$ and $1/2$. The full expression (2) is stronger when first-level coefficients are nonzero or higher levels carry mass. The [parity pullback argument](pullbacks/) extends the exact result to functions of at most six independent binary linear forms on arbitrarily large cubes, including strictness below half when $B>0$. Rank seven also satisfies the weak inequality whenever $B>0$.

On the eight-cube **every odd cardinality gives strict inequality** below half density. Each of the eight imbalances is odd and lies in $[1,127]$. Hence $8(B-W_1)\ge 8\cdot8\cdot127/128^2>4/9\ge2D(c)$. For even $k$, the raw deficit would have to be at least two. Applying the refined version of (2) leaves just two possible patterns for a strict violation: all eight imbalances zero, or exactly one imbalance equal to two and all others zero. The scalar test leaves 58 sizes in the first pattern and 40 in the second. Its [exact output](replay.txt) lists the sizes; they are candidates of a necessary-condition test, not asserted examples.

The [graph residue calculation](eight-residues/) eliminates all 40 remaining sizes with one nonzero imbalance, proving the eight-cube inequality for **every set with $B>0$**. For $B=0$, combining the [affine Fourier bounds](affine/) with the same graph residues and [three-coordinate sections](joint/) excludes 49 of the 64 positive even sizes. Every remaining violation would have exactly one more internal edge than $E(k)-k/2$, with
$$
k\in\{38,40,42,44,46,\ 82,84,86,88,90,\ 102,104,106,108,110\}.
$$
No violating family is known from these checks. The full eight-cube and unrestricted inequalities remain open here.

To reproduce the scalar computation, run `python3 -IB check.py` and compare stdout with [replay.txt](replay.txt). The [checker](check.py) enumerates sorted integer imbalances of the correct parity, discards $b\ge k$ by Harper, and applies (2) with the exact $R(k,d)$ and the smallest positive integral deficit. As an independent check on the analytic constants, the maximum of $D(k/128)$ over all 65 sizes is $441/2048$, and its maximum over even sizes is $105/512$.
