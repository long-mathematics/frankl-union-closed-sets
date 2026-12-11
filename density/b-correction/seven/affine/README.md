# Balanced eight-cube sets and integral Fourier projections

For $A\subseteq Q_8$ write $k=|A|\le128$ and let $e(A)$ count undirected internal edges. Suppose every coordinate is present in exactly $k/2$ members. Then $2e(A)\le 2E(k)-k$ holds at **40 of the 64 positive even sizes** by the finite calculation below, where $E(k)=\sum_{j=0}^{k-1}\operatorname{popcount}(j)$. This is the balanced specialization $I\ge F(c)+2c$. The empty set satisfies it as well. The 24 sizes still admitted by this calculation are

$$
18,20,\ldots,28;\quad 36,38,\ldots,46;\quad 82,84,\ldots,92;\quad 100,102,\ldots,110.
$$

An admitted spectrum satisfies necessary conditions. Its realization by a set is a separate question. The two prices below suffice for the stated result. [Scalar bound](../README.md) · [Reflection identity](../../reflections.md) · [Independent graph residue calculation](../eight-residues/README.md)

## A finite search over the higher Fourier levels

Let $N=256$, $a_v=\sum_{x\in A}(-1)^{v\cdot x}$, and $U_j=\sum_{|v|=j}a_v^2$. Write $D_i$ for the number of **ordered** pairs at Hamming distance $i$ and $d=D_1=2e(A)$. Thus $U_0=k^2$, $U_1=0$, $\sum U_j=Nk$ and $\sum jU_j=N(8k-d)/2$ by Parseval and the cube adjacency eigenvalues. With $p=2E(k)-k$, a violation has $d=p+\delta$, where $\delta$ is positive and even, and Harper gives $\delta\le k$.

The balanced antipodal reflection inequality gives $8N\delta\le 4U_3-4U_5-12U_7$. Substitute the two Parseval identities to obtain

$$
4U_4+8U_5+8U_6+16U_7+12U_8\le 2R-5N\delta,
\qquad R=(N/2)(9k-2E(k))-2k(N-k).
$$

This bounds the five integers $U_4,\ldots,U_8$. The first moment then determines $U_3$, and total mass determines $U_2$. For each $v$ of weight $j$, summing $(-1)^{v\cdot x}\equiv1-2\sum_{i\in v}x_i\pmod4$ over $A$ gives $a_v\equiv k(1-j)\pmod4$. Thus either $U_j\in16\mathbb Z_{\ge0}$ or $U_j\in4\binom8j+32\mathbb Z_{\ge0}$, according to the residue. Level eight consists of a single square.

The checker computes $N D_i=\sum_j K_i(j)U_j$, where $K_i(j)=\sum_t(-1)^t\binom jt\binom{8-j}{i-t}$. This follows by summing the characters over all shifts of weight $i$. For $i>0$, $D_i$ must be even and lie between $0$ and $k\binom8i$. Put $t=D_8=|A\cap(-A)|$, with $-A$ denoting antipodal reflection. Ellis and Leader's Theorem 3 gives $d+t\le2E(k)$. The antipodal families $A\cap(-A)$ and $A\cup(-A)$ have sizes $t$ and $2k-t$. The sum of their edge counts is at least $2e(A)$ by edgewise inclusion and exclusion. Hence $2d\le M(t)+M(2k-t)$ for $M(s)=2E(s)-\min(s,N-s)$, the upper bound on twice the antipodal edge count. The formula for $s>N/2$ follows by complementing. [Ellis and Leader, Theorems 2 and 3](https://arxiv.org/pdf/1609.04270)

## Integer occupancies of linear and affine projections

Put $G_H(u)=u^2+r(H-r)$ where $r=u\bmod H$, for integer $u$ and $H$ a power of two. For $H$ integers summing to $u$, their sum of squares is at least $G_H(u)/H$ by balancing. If $L\le\mathbb F_2^8$ has size $H$, orthogonality on its $H$ dual cosets gives

$$
\sum_{v\in w+L}a_v^2=H\sum_{C\in Q_8/L^\perp}\left(\sum_{x\in A\cap C}(-1)^{w\cdot x}\right)^2\ge G_H(a_w).
$$

For $w=0$, the constant-frequency contribution is $k^2$. Choose the seven-coordinate binary simplex code (one coordinate for each nonzero triple) together with an independent eighth bit. Its 16 words have weights $0,1,4,5$ with multiplicities $1,1,7,7$. Averaging its frequency subspace over all coordinate permutations, and using $U_1=0$, gives $4U_4+5U_5\ge40r(16-r)$, $r=k\bmod16$.

A sharper bound keeps track of one nonzero frequency $w\in L$. On the $H$ cosets of $L^\perp$, its character takes each sign on $H/2$ cosets. The total positive and negative occupancies there are $(k+a_w)/2$ and $(k-a_w)/2$. Applying integer balancing separately on the two parts yields

$$
\sum_{v\in L}a_v^2\ge P_H(k,|a_w|),\qquad
P_H(k,a)=2G_{H/2}((k+a)/2)+2G_{H/2}((k-a)/2).
$$

Use subspaces with a marked word of weight two. After averaging over all coordinate permutations and multiplying by 28, the right side sums $P_H(k,|a_w|)$ over the 28 pairs $w$. The left side becomes $28\sum_j h_jU_j/\binom8j$, where $h_j$ counts words of each weight in the subspace. The checker constructs these spaces from the listed binary coordinate masks. Every basis includes the first two unit vectors so their sum supplies a marked pair.

| $H$ | Basis masks | Nonzero weight enumerator, including its constant term |
|---:|---|---|
| 8 | 1, 2, 252 | $(1+z)^2(1+z^6)$ |
| 8 | 1, 2, 124 | $(1+z)^2(1+z^5)$ |
| 32 | 1, 2, 84, 152, 224 | $(1+z)^2(1+4z^3+3z^4)$ |

Denote these upper bounds on the aggregate costs by $Z_8,Z_{32}$, taking the smaller of the two bounds for $H=8$. For the coset of all frequencies **containing** a fixed pair $w$, the affine inequality with $H=64$ gives $\sum_{v\supseteq w}a_v^2\ge G_{64}(|a_w|)$. Summing over pairs bounds the aggregate of that cost by $Y=\sum_{j\ge2}\binom j2U_j$.

For either $(x,y,z,w)=(-4,1,0,3)$ or $(-16,1,12,3)$ define

$$
m(k)=\min_{0\le a\le k,\ a\equiv k\; (4)}\{x a^2+yG_{64}(a)+zP_8(k,a)+wP_{32}(k,a)\}.
$$

Every absolute pair coefficient is an allowed $a$. Summing the 28 pointwise inequalities and using the nonnegative cost multipliers gives the necessary test

$$
xU_2+yY+zZ_8+wZ_{32}\ge28m(k).
$$

The two integer price lists can be checked directly, without trusting a discovery solver. Their validity follows for any real $x$ and nonnegative $y,z,w$. The checker uses ten times the displayed upper bounds to clear all denominators.

## Replay

Run `python3 -IB check.py` here and compare with [replay.txt](replay.txt). Only the Python standard library is needed. The [checker](check.py) returns every surviving level tuple through `spectra(k)` for use in stronger tests. The reported partition only needs the first surviving tuple at each size.
