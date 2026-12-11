# A large coordinate influence in a dense union-closed counterexample

A union-closed family of cube density at least $1/3$ satisfies Frankl's conjecture if every coordinate orbit under its automorphism group has size at least 13. In particular every **point-transitive** union-closed family of density at least $1/3$ satisfies the conjecture. The point-transitive conclusion holds down to $19/60$ using the [fourteen-point theorem and its replay](../../../entropy/finite/fourteen/README.md). Transitivity here concerns the ground points. No condition on the number of generator orbits is needed. The known result for unions of cyclic translates of a single set applies at arbitrary density. [Vučković and Živković, Theorem 2](https://ipsitransactions.org/journals/papers/tir/2017jan/p9.pdf) · [Aaronson, Ellis and Leader](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v28i2p3)

Using a bound of Lei Yu strengthens the orbit conclusion to at most eleven points in a counterexample and gives a projection of density greater than $5/12$. [Signed derivative and exact constants](level-one.md)

## Second-level mass and the boundary in one direction

Let $\beta=|A|/2^n$, $m=1-2\beta$, $f=2\boldsymbol1_A-1$, $W_j=\sum_{|S|=j}\widehat f(S)^2$, $a_i=|\widehat f(\{i\})|$, and $B=\sum_i a_i$. For a strict counterexample, Karpas's upper-shadow inequality gives $I+B\le2$, where $I=\sum_i p_i$ and $p_i=\Pr(f(x)\ne f(x^{\oplus i}))$. It follows by counting upward and downward exit edges in each direction. The strict rarity of every point makes all signs agree and each upward exit has its own distinct outside endpoint. Thus $I+B$ is four times the external upper-shadow density. Above half density Karpas already gives Frankl. [Karpas, Theorems 1.2–1.4](https://arxiv.org/abs/1708.01434)

By Parseval and $I=\sum_j j W_j$,

$$
\sum_{j\ge3}(j-2)W_j+\sum_i a_i(1-a_i)\le2m^2,\qquad
W_2\ge1-3m^2+\sum_i a_i(1-2a_i).\tag{1}
$$

If $1/3\le\beta<1/2$ then $0<m<1/3$, since a cube density is dyadic. Here all $a_i<1/2$. Indeed $a_i\le1-m$ by conditioning on a bit. On $[1/2,1-m]$, $a_i(1-a_i)\ge m(1-m)>2m^2$. Thus (1) implies $W_2>2/3$. For a transitive family $a_i=B/n\le2/n$, so (1) gives $W_2\ge1-3m^2$ even below one third when $n\ge4$.

For an arbitrary Boolean $f$, put $A_i^{(2)}=\sum_{j\ne i}\widehat f(\{i,j\})^2$, and assume $n\ge2$. Write $h_i=(f_{i=1}-f_{i=-1})/2$, which equals $1$ or $-1$ on an event $P$ of probability $p_i$ and vanishes elsewhere. Its linear coefficients are $\widehat f(\{i,j\})$. If the coefficient vector is nonzero, divide it by its Euclidean norm to get $v$ and put $Z=\sum_{j\ne i}v_jx_j$. Cauchy–Schwarz gives $A_i^{(2)}=(\mathbb E h_i Z)^2\le p_i\mathbb E[\boldsymbol1_P Z^2]$. Since $\mathbb EZ^2=1$ and $\operatorname{Var}(Z^2)=2(1-\sum_jv_j^4)\le2(n-2)/(n-1)$, the covariance inequality gives

$$
A_i^{(2)}\le p_i\left[p_i+\sqrt{\tfrac{2(n-2)}{n-1}p_i(1-p_i)}\right].\tag{2}
$$

Zero coefficient vectors also satisfy (2). Summing it counts each pair coefficient twice. The expression $p+\sqrt{2p(1-p)}$ increases on $[0,1/2]$. If every $p_i\le r=(5-\sqrt{13})/9$, the bracket is at most $2/3$, because $r+\sqrt{2r(1-r)}=2/3$. This would give $2W_2\le(2/3)I\le4/3$. Therefore some $p_i>r>2/13$ in any strict counterexample of density at least one third. Influences are constant on each coordinate orbit, and $I\le2$, so the coordinate in question lies in an orbit of at most twelve points. The conclusion also holds with transitivity replaced by equal coordinate influences. The maximum-influence conclusion concerns the cube boundary, not the element's incidence frequency.

There is an additional structural implication. On projecting away a coordinate of influence $p_i$, the image is union-closed and has cube density $\beta+p_i/2$ (each singleton fibre contributes one additional copy when viewed as a cylinder). Thus some one-coordinate projection of a density-one-third counterexample has density greater than $1/3+(5-\sqrt{13})/18>0.4108$. The [density-$17/48$ theorem](../../frankl_density.tex) supplies an abundant point in that projection. Restoring the double fibres can lower its frequency; this leaves the unrestricted problem open.

## Equal influences below one third

In a counterexample with all coordinate influences equal, $p_i=I/n\le2/n$. Even without equal singleton coefficients one has $a_i\le p_i$ by conditioning on the other coordinates. Hence $a_i\le2/n$ for every $i$ and (1) gives $W_2\ge1-3m^2$ for $n\ge4$. For $n\ge4$ substitute $p_i\le2/n$ into (2) and use $I\le2$. This yields the **necessary** inequality

$$
1-3(1-2\beta)^2\le W_2\le H_n:=\frac2n+\frac{2(n-2)}{n\sqrt{n-1}}.
$$

The right side decreases for $n\ge6$ because the logarithmic derivative of $(n-2)/(n\sqrt{n-1})$ has the sign of $-n^2+6n-4$. For $n\ge13$ and $21/64\le\beta\le1/2$, the left side is at least $661/1024>H_{13}$. For $n\ge15$ and $19/60\le\beta\le1/2$, the left side is at least $179/300>H_{15}$. These algebraic comparisons can be checked by one squaring. The second threshold throughout all dimensions uses the finite theorem through 14; the first uses only the twelve-point theorem. For a fixed $n$ the equality curve of these bounds is $\beta=(1-\sqrt{(1-H_n)/3})/2$ and the strict exclusion is above it. This curve approaches $(1-1/\sqrt3)/2$ as $n$ grows.

[Checker](check.py) · [Observed replay](replay.txt)
