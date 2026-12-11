# An implication between incidence columns at density one third

Let $Q_n=\{0,1\}^n$ and let $d_i$ count the rows of $A\subseteq Q_n$ containing point $i$. For the sign indicator $f=2\mathbf1_A-1$, write $I_i=\Pr[f(X)\ne f(X\oplus e_i)]$ and $B_i=|\mathbb E[f(X)(2X_i-1)]|$ for uniform $X\in Q_n$. Set $I=\sum_i I_i$ and $B=\sum_i B_i$. Thus $B_i=2|2d_i-|A||/2^n$. Put $E(k)=\sum_{r=0}^{k-1}\operatorname{popcount}(r)$. For dyadic $x=k/2^n$, $F(x)=2(nk-2E(k))/2^n$ is the ordinary minimum influence, extended continuously to $[0,1]$. We use symmetry, $F(x)\ge4x$ on $[0,1/3]$, $F(x)+2x\ge2$ on $[1/3,1/2]$, and $F(x)\ge1$ on $[1/2,2/3]$. [Density manuscript, boundary estimates](../frankl_density.tex) · [Hart's edge theorem](https://doi.org/10.1016/0012-365X(76)90058-3) · [Ellis–Leader, Lemma 4](https://arxiv.org/pdf/1609.04270) · [Karpas, Theorem 1.3](https://arxiv.org/abs/1708.01434)

## A profile bound for three sections

Suppose $0\le b\le g\le1$, $s=b+g\le a\le1$ and $a+s\ge4/3$. Then
$$
8a-4b+F(a)+F(b)+F(g)\ge8, \tag{2}
$$
strictly if $s<a$.

The edge-count form of Hart's inequality gives $F(b)+F(g)\ge F(s)+4b$. On a common dyadic grid this follows from $E(x+y)\ge E(x)+E(y)+\min(x,y)$ and $F(x/2^n)=2(nx-2E(x))/2^n$. Continuity extends it to real inputs. Thus it suffices to show $F(u)+F(v)\ge8u$ for $u=1-a\le v=1-s$ with $u+v\le2/3$. First $F(u)\ge4u$. If $v\le1/3$, then $F(v)\ge4v\ge4u$, strictly when $v>u$. If $1/3<v\le2/3$, then $F(v)\ge2-2v$, using $F(v)+2v\ge2$ up to $1/2$ and $F(v)\ge1$ thereafter. Since $v>1/3$, $2-2v>4(2/3-v)\ge4u$.

## Boolean section bound and union closure

Suppose a set $A\subseteq Q_n$ has density at least $1/3$ and all coordinate frequencies below $1/2$ among its rows. Suppose one coordinate implies another: when the first flag (the center) is absent the second flag (the leaf) is absent. Write the possible sections as $(00,L),(10,M),(11,H)$ with tail densities $\alpha,\beta,\gamma$ on $Q_{n-2}$. Density gives $\alpha+\beta+\gamma\ge4/3$ and center rarity gives $\alpha>\beta+\gamma$. The proof allows arbitrary overlaps between the three sections.

On an axis where every point is coded 1 for presence, the sign-function singleton coefficient is $2(2d_i-|A|)/2^n$ with the $\{-1,1\}$ coordinate taking $+1$ on presence. Let $u_i$ be the number of upward edges leaving $A$ and $v_i$ the number entering. Because the point is rare, $u_i-v_i=|A|-2d_i>0$, and $I_i+B_i=4u_i/2^n$. Across the two flag axes these exits number exactly
$$
|L|+|L\setminus M|+|M\setminus H|.
$$
They occur in the three directions $00\to01$, $00\to10$, $10\to11$. Thus the flag contribution to $I+B$ is at least
$$
2\alpha-\beta+(\beta-\gamma)_+=2\alpha-\min(\beta,\gamma).
$$
Every tail edge stays in its flag section, so the total ordinary influence from those axes is exactly $[I(L)+I(M)+I(H)]/4$. Harper bounds it below by $[F(\alpha)+F(\beta)+F(\gamma)]/4$. Put $a=\alpha$, $b=\min(\beta,\gamma)$, $g=\max(\beta,\gamma)$. Dividing (2) by four now yields $I(A)+B(A)>2+\sum_{j\text{ tail}}B_j$ since the center is strictly rare.

For a strict counterexample to Frankl, Karpas's external upper-shadow bound gives $I+B\le2$, a contradiction. Indeed, union closure makes each upper endpoint of an exiting edge unique, so their total is the external upper shadow, of size at most $2^{n-1}$. Thus **a union-closed family of density at least one third with any implication between two distinct incidence columns has an abundant point**. The argument permits equal columns. For a putative counterexample of density at least one third, a witness containing $i$ but not $j$ must therefore exist for each ordered pair $i\ne j$. Its column-inclusion order is an antichain.

The arbitrary Boolean version with a weak inequality needs only weak rarity of the two flags. Strict rarity of the center makes the displayed inequality strict.

## Quantitative separation of every ordered column pair

Let $A$ be a strict counterexample of density $1/3\le c<1/2$, and $N=2^n$, $m=|A|$. For any distinct active points $i,j$, let $r_{ij}=|\{X\in A:i\notin X,\ j\in X\}|$. Then
$$
4r_{ij}\ >\sum_{\ell\notin\{i,j\}}(m-2d_\ell). \tag{3}
$$
In particular if $m$ is odd, $r_{ij}\ge1+\lfloor(n-2)/4\rfloor$, and if $m$ is even the bound is $1+\lfloor(n-2)/2\rfloor$. These are restrictions separately for both orders of the pair.

Set $t=1-2c$ and $a_i=|\widehat f(\{i\})|$. Parseval, $I+B\le2$ and the ordinary Fourier influence formula give $\sum_i a_i(1-a_i)\le2t^2$. Every $a_i\le1-t$ by conditioning on bit $i$. Thus $a_i<t$ for each $i$ when $n\ge2$: in the interval $[t,1-t]$ its contribution would be at least $t(1-t)\ge2t^2$, while every other coordinate contributes strictly positively. It follows that
$$
B\le 2t^2/(1-t)\le t\le1/3.
$$

Use all four sections $(00,L),(10,M),(01,P),(11,H)$, now with respective tail densities $\alpha,\beta,\rho,\gamma$, where $\rho=4r_{ij}/N$. Write $B_{\rm rest}=\sum_{\ell\notin\{i,j\}}a_\ell$. If $\rho>B_{\rm rest}/2$ we already have (3). Otherwise $\rho\le B/2\le1/6$. Point $i$ is rare, so $a=\alpha+\rho>\beta+\gamma$ and $a>2c\ge2/3$. In particular $\alpha>\rho$. The first flag has bias $a_i=(\alpha+\rho-\beta-\gamma)/2$, so $a=2c+a_i<2c+t=1$.

The four directed flag contributions are proportional to $|L\setminus M|+|L\setminus P|+|M\setminus H|+|P\setminus H|$, with proportionality factor $4/N$. Their sum in $I+B$ is at least $2\alpha-\min(\beta,\gamma)-\rho$. In the tail, Harper gives ordinary influence at least $[F(\alpha)+F(\rho)+F(\beta)+F(\gamma)]/4$. The edge-count form of Hart's inequality $E(x+y)\ge E(x)+E(y)+\min(x,y)$ implies
$$
 F(\alpha)+F(\rho)-F(\alpha+\rho)\ge4\min(\alpha,\rho)=4\rho
$$
when $\alpha+\rho\le1$. For these dyadic densities this follows immediately by counting in their common tail cube. Therefore the total $I+B$ is at least
$$
 2a-\min(\beta,\gamma)+[F(a)+F(\beta)+F(\gamma)]/4\ -2\rho+B_{\rm rest}.
$$
The first three-section expression exceeds two by (2), since $a>\beta+\gamma$. This contradiction to $I+B\le2$ proves $B_{\rm rest}<2\rho$. Substituting $a_\ell=2(m-2d_\ell)/N$ gives (3).


## Checks

Run `python3 -B check.py` and compare with `checked.txt`. At tail denominator 256 the checker tests all 637,905 admissible scalar triples, and the [triangular profile inequality](triangle-extension.md). The four-section check uses raw integer counts on all tail denominators 8, 16, 32 and 64. For each profile it imposes density at least one third and below one half, strict rarity on both flags, the necessary bound $B\le1-2c$ and the opposite of the proposed separation inequality. It then computes the flag and tail lower bounds directly. At denominator 64 the 6,480 surviving scalar profiles all force $I+B>2$. These are exact checks of the scalar argument; the proof applies in arbitrary dimension.
