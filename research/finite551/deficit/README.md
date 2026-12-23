# A quarter-bit improvement over Reimer for pure subfamilies

Research draft, 23 December 2026. Independent review is pending.

Let $\mathcal A$ be a union-closed family of $m\ge2$ distinct finite sets. Suppose that for every nonempty $J$ the number of rows contained in $J$ is at most $2\cdot 2^{|J|}/3$. Write $w$ for total set size and use base-two logarithms. Then
$$
 D=2w(\mathcal A)/m-\log m>1/4 .
$$
In particular this holds for every union-closed subfamily of a strict Frankl counterexample, by the [marked-set theorem](../../../density/marked/README.md). Its stronger density threshold $199/300$ suffices. Neither erasing a fixed nonempty trace nor projecting arbitrary rows automatically preserves the hypothesis.

The proof keeps track of the size of the cube chosen for the **witness downset**. It uses Sections 1 and 2 of the [cube-distance draft](../../../tensor/decision-trees/cube-distance/README.md) and the [downset rank comparison](../../../tensor/decision-trees/ranks/README.md#3-a-comparison-for-downsets). It is independent of the [551-member calculation](../README.md).

## The witness cube cannot be too small

Suppose $D\le1/4$. For the omission-witness downset $K$ put $D_K=\log m-2w(K)/m$. Section 1 gives $0\le D_K\le D$ and a cube $2^T$ with
$$
 |\mathcal A\triangle 2^T|/m\le |K\triangle 2^T|/m+D+D_K,\qquad
 |K\triangle 2^T|/m\le D_K/(3\log 3-4)<1/3.
$$
Here $3^{12}>2^{19}$. Set $N=2^{|T|}$ and $h=N/m$. Hence $2/3<h<4/3$, so $T$ is nonempty.

If $h\le9/10$, the first $m$ binary integers consist of a full cube followed by $m-N$ rows with a new high bit. Their total weight bounds $w(K)$ above by the downset comparison. The last $m-N$ rows after erasing that bit form a downset, of weight at most $(m-N)\log(m-N)/2$. Thus
$$
 2 w(K)\le N\log N+2(m-N)+(m-N)\log(m-N),\qquad
 D_K\ge H_2(h)-2(1-h).
$$
Here $H_2$ is binary entropy. The last expression is concave and exceeds $1/4$ at both $2/3$ and $9/10$. Therefore $h>9/10$.

## A joint concavity argument

Put $a=|\mathcal A\cap 2^T|$, $s=1-a/m$ and $t=h+s-1$. The density hypothesis and the transferred distance give
$$
 9/10\le h\le 4/3,\qquad 1-2h/3\le s\le(11/6-h)/2 .
$$
In particular $a>0$, $0<s<1/2$ and $t>0$. The first exterior estimate in Section 2 of the cube-distance draft applies to this cube. It needs no minimality of the distance to $\mathcal A$. Specifically, use (3) for the $a$ inside rows and (4) for each occupied nonempty exterior trace $x$. Its multiplicity is at most $ms$ and $|x|\ge1$. After division by $m$ and subtraction of $\log m$ this gives
$$
 D\ge f(h,s)=h\log h-t\log t-s\log s+2s\log(1-s)+2s-2t.
$$

The Hessian of $f$ multiplied by $\ln 2$ is
$$
 \begin{pmatrix}
 1/h-1/t & -1/t \\
 -1/t & -1/t-1/s-2/(1-s)-2/(1-s)^2
 \end{pmatrix}.
$$
Its first diagonal entry is negative because $h-t=1-s>0$. Its determinant is at least $(1-2s)/(hts)>0$, as seen by dropping the last two negative summands in the second diagonal entry. Hence the function is concave on the displayed trapezoid. At all four vertices it exceeds $1/4$, a contradiction.

## Exact checks and use

Run `python3 -IB verify.py | diff -u checked.txt -` here. The script verifies the two entropy endpoints and four vertices by clearing the denominators of all rational coefficients and comparing products of rational powers with integer exponents. These checks cover the arithmetic of the new argument. They assume the cited lemmas.

For any marked set $J$ in a strict failure, take the rows contained in $J$. If their number is $l\ge2$ and their total size is $v$, this gives the integer test $2^{8v}>2^l l^{4l}$. This is a constraint on principal ideals, including when $J$ itself is absent. It gives no new size exclusion on its own.
