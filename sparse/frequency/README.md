# A frequency above two fifths through 30,000 members

For stronger bounds from a different argument, see [the weighted-pair estimates](../../entropy/README.md). The short two-coordinate proof below is independent of those interval checks.

**Proposition.** Let $\mathcal F$ be a finite union-closed family containing a nonempty set. Write $m=|\mathcal F|$ and let $p$ be the largest fraction of members containing one element. Then

```math
1\le m\le 30\,000 \quad\Longrightarrow\quad p>0.4001 .
```

The proof combines a lower bound on the entropy of an independent union with an upper bound obtained by ordering the sets using two elements. It requires no separation assumption. The size restriction is essential to this argument. The corresponding universal question remains open in this repository.

For $m\le 3$ the conclusion follows directly. The full union is a member, and for $m=3$ there is another nonempty member whose elements all occur in the union. Suppose the proposition fails and take a counterexample with as few members as possible. Then $m\ge4$, $p\le p_0=0.4001$ and every smaller union-closed family containing a nonempty member has a frequency greater than $p_0$. Use natural logarithms, write $h$ for binary entropy and put

$$
\Phi=\frac{1+\sqrt5}{2},\qquad t=1-p,\qquad c=0.38196 .
$$

Let $X,Y$ be independent uniform members of $\mathcal F$, and let $Z=X\cup Y$. The proof uses the scalar inequality of [Chase and Lovett, Corollary 3.2](https://arxiv.org/pdf/2211.11689),

$$
h(rs)\ge \frac{\Phi}{2}\big(rh(s)+sh(r)\big)
\qquad (0\le r,s\le 1).
$$

## 1. Entropy gained when a coordinate is always absent

Reveal coordinates in any fixed order. At a given coordinate condition on both input histories, meaning the two strings of already revealed bits. The two conditional absence probabilities $r,s$ are independent copies as the histories vary, and their common mean is at least $t$. The output bit has conditional entropy $h(rs)$. Conditioning on both histories gives a lower bound for its entropy given only the preceding output bits. Thus the chain rule and the scalar inequality give

$$
\log m \ge H(Z)\ge\Phi t H(X)=\Phi t\log m.
$$

In particular $p\ge1-1/\Phi>c$ and $0.5999\le t\le 0.61804$.

To retain some of the slack, let $k=mp$ and $q=m-k$. Just before a coordinate is revealed, partition the $m$ rows by their input histories and let $d$ be the number of parts split by this coordinate. Write $a$ for $m$ minus the current number of parts. Each split part contains at least one row with this coordinate present, so $d\le k$. Revealing the bit decreases $a$ by $d$. At most $a$ absent rows lie in split parts, since a split part of size $s$ has at most $s-1$ absent rows. At least $`(q-a)_+`$ rows therefore have a history forcing absence, where $`x_+=\max(x,0)`$.

Pair a history forcing absence with a split history of absence probability $r$. The scalar inequality has slack $(1-\Phi/2)h(r)$. For a split part of size $s$, the integer sizes of its two classes give $s h(r)\ge2\log 2$. Indeed, for positive class sizes $u,v$ the expression $(u+v)\log(u+v)-u\log u-v\log v$ is increasing in each variable, so its minimum over positive integers is at $(1,1)$. Counting both orders of the two histories adds at least

```math
b\,d(q-a)_+/m^2,\qquad b=4(1-\Phi/2)\log 2
```

at this coordinate.

Initially $a=m-1\ge q$ and finally $a=0$. Let $v_i$ denote the increase in $(q-a)_+$ at step $i$, using $a_i$ for the value of $a$ before the step. Then $0\le v_i\le d_i\le k$, $\sum_i v_i=q$ and

$$
\sum_i d_i(q-a_i)_+
\ge \sum_i v_i\sum_{j<i}v_j
=\frac{q^2-\sum_i v_i^2}{2}
\ge k(q-k).
$$

For the last inequality, $k\le q\le 2k$ follows from $c<p\le p_0$. Under the cap $v_i\le k$ the sum of squares increases when mass is moved from a smaller positive entry into a larger one until the former is zero or the latter is $k$. Its maximum is therefore $k^2+(q-k)^2$. This proves

```math
H(Z)\ge\Phi t\log m+b\,p(1-2p). \tag{1}
```

## 2. A rank estimate using two elements

Choose an element of frequency $p$. In the subfamily missing that element, choose a most frequent second element. This subfamily is union-closed and has $2\le mt<m$ distinct members, so it contains a nonempty member. Record the two membership bits in that order. Put

$$
u=\Pr(X\text{ has bits }01),\qquad
v=\Pr(X\text{ has bits }10),\qquad
R=t+v.
$$

Minimality of $m$ applied to that subfamily gives $u/t>p_0$, hence $u\ge p_0t$. Maximality of the first frequency gives $v\ge u$.

Order the sets first by $00,01,10,11$, then by increasing cardinality within each block, breaking ties arbitrarily. This is a linear extension of inclusion. The rank $J$ of $Z$ dominates the larger of the two input ranks. In addition, $mR$ is the last rank before the $11$ block. Both inputs must have rank at most $mR$ to have $J\le mR$, and pairs in the $01$ and $10$ blocks in either order give an output in $11$. Hence

$$
\Pr(J>mR)\ge 1-R^2+2uv. \tag{2}
$$

Give rank $j$ the positive weight

$$
w_j=\begin{cases}
\min(2j/m,1),&j\le mR,\\
5/2,&j>mR,
\end{cases}
\qquad W=\frac1m\sum_{j=1}^m w_j.
$$

Since $R>1/2$, $`\log w_J=\log\min(2J/m,1)+\mathbf1_{\{J>mR\}}\log(5/2)`$. Generate the two input ranks by rounding up two independent uniforms on $[0,m]$. Their normalized maximum dominates the maximum of two uniforms on $[0,1]$, with density $2x$. Therefore

```math
\mathbb E\log\min(2J/m,1)
\ge \int_0^{1/2} 2x\log(2x)\,dx=-\frac18 .
```

The sum of the first $mR$ weights divided by $m$ exceeds the integral of $\min(2x,1)$ on $[0,R]$ by at most $1/m$, by comparison of the right and left Riemann sums. Thus $W\le R-1/4+(5/2)(1-R)+1/m$.

Since $J$ determines $Z$, nonnegativity of relative entropy of the law of $J$ against the distribution $w_j/(mW)$ and $\log W\le W-1$ give

$$
\begin{aligned}
\log m-H(Z)
&\ge \mathbb E\log w_J-\log W\\
&\ge (1-R^2+2uv)\log(5/2)+\tfrac32 R-\tfrac{11}{8}-\frac1m.
\end{aligned} \tag{3}
$$

Replace $u$ by $p_0t$ for a lower bound. With $R=t+v$, the derivative of the resulting expression in $v$ is

$$
\tfrac32-2(t+v-p_0t)\log(5/2).
$$

This derivative is positive because $v\le p=1-t$, $p_0t\ge 0.4001\cdot0.5999$ and $\log(5/2)<0.92$. Hence replacing $v$ by $p_0t$ also gives a lower bound. With $A=1+p_0$ and $B=1+2p_0-p_0^2$, (3) yields

$$
\log m-H(Z)\ge (1-Bt^2)\log(5/2)+\tfrac32 At-\tfrac{11}{8}-\frac1m. \tag{4}
$$

## 3. The finite cutoff

Combine (1) and (4). The function $p(1-2p)$ decreases on $[c,p_0]$. The remaining expression in $t$ is concave, so it is bounded below by the smaller endpoint value on $[0.5999,0.61804]$. At each endpoint one has

```math
(1-Bt^2)\log(5/2)+\tfrac32 At-\tfrac{11}{8}
+b\,p_0(1-2p_0)>0.30266 .
```

Consequently

$$
0.029344\log m>(1-\Phi t)\log m>0.30266-\frac1m.
$$

But $0.30266-e^{-x}-0.029344x$ is concave in $x$ and positive at both $x=\log4$ and $`x=\log30\,000`$. This is the desired contradiction.

All decimal inequalities can be checked using $1.61803<\Phi<1.61804$, $\log 2>0.69314$, $0.91629<\log(5/2)<0.92$, $\log 4<1.4$ and $`\log30\,000<10.31`$. Run [check.py](check.py) with Python 3 to verify them in rational arithmetic. The script uses the odd-power series for $\log x$ in $(x-1)/(x+1)$ with a geometric tail bound.
