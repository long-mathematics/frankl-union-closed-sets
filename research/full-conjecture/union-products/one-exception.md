# Conditional entropy with one exceptional point

Research draft for independent review · 11 December 2026 · [The general question](conditional.md#3-the-proposed-upper-bound) · [Integer checks](exception_checks.txt)

All logarithms here are in bits unless written $\ln$. Let $F$ be a nonempty family, $X,Y$ independent uniform members, $p_i=\Pr(i\in X)$ and $q_i=1-p_i$. Order the points by nonincreasing $p_i$. Write $M_j$ for the number of distinct projections on the first $j$ points, $M_0=1$, and assign point $i$ in position $j$ weight $w_i=\log(M_j/M_{j-1})$. Thus $0\le w_i\le1$ and the weights sum to $L=\log |F|$. Put $G=\sum_i p_iw_i$ and $K=H(X\cup Y\mid Y)$.

**Theorem.** Suppose there is a point $z$ such that
$$
 X\in F,\quad i\ne z\quad\Longrightarrow\quad X\cup\{i\}\in F.
$$
Then $K\le G$. Equality holds precisely when deleting constant coordinates leaves a full cube.

Equivalently, the two families obtained by fixing the bit at $z$ may be arbitrary upward-closed families on the remaining points. Neither has to be included in the other. Their union with the bit restored is automatically union-closed, since the output bit is that of at least one input, and the other bits can only increase. The ordinary Frankl conclusion in this class already follows by pairing along a freely addable point. The theorem establishes the stronger [nested projection inequality](conditional.md#3-the-proposed-upper-bound) in arbitrarily large dimension.

## 1. Two general estimates

The following steps allow **any** nonempty family. Write $R=L-K=H(X\mid X\cup Y,Y)$, and let $e_i$ be the conditional entropy of bit $i$ given all other bits of $X$. For a uniform family $e_i$ is the fraction of members whose bit at $i$ can be flipped while staying in the family. Indeed every nontrivial conditional choice is fair.

For fixed $Y=y$, the unknown input bits after observing $X\cup y$ are precisely those in $y$, apart from information inferred from the others. Consequently
$$
 H(X\mid X\cup y)\ge\sum_{i\in y} e_i,\qquad
 H(X\cup y)\le\sum_{i\notin y}h(p_i), \tag{1}
$$
where $h$ is binary entropy. The first inequality reads the hidden bits in any order, conditioning each on at most all the others. The second is entropy subadditivity.

In particular for any chosen $z$, with $s=p_z$ strictly between zero and one, write $A,B$ for the two fibres at zero and one, erasing $z$. Let $q_i^A,q_i^B$ be the respective omission probabilities on the other points. Use the first estimate when $Y$ misses $z$, the second when $Y$ contains it. This gives
$$
 R\ge(1-s)\sum_{i\ne z} (1-q_i^A)e_i+
 s\left(L-\sum_{i\ne z}q_i^B h(p_i)\right). \tag{2}
$$
An upper bound of $\log |B|$ on $H(X\cup y)$ is also available in the second case when $F$ is union-closed. The bound can be chosen separately on each mask $y$.

## 2. Applying the estimates to the two upward-closed fibres

For a freely addable point, $e_i=2q_i\le1$ by pairing. If $z$ is constant we can delete it, preserving $G,K$. With every point freely addable, (1) gives $R\ge\sum_i 2p_iq_i\ge\sum_i q_iw_i=L-G$. Equality requires $p_i=1/2$ at every varying point, so every row there is paired. This gives a cube.

Assume $0<s<1$. All sums in this section are over $i\ne z$. Set
$$
 u_i=2q_i^A,\qquad v_i=2q_i^B,\qquad
 e_i=(1-s)u_i+sv_i,\qquad 0\le u_i,v_i\le1.
$$
Let $L_A=\log|A|,\ L_B=\log|B|$. Reading the bits in each fibre and conditioning on all other bits as in (1) gives
$$
 \delta_A=L_A-\sum_i u_i\ge0,\qquad
 \delta_B=L_B-\sum_i v_i\ge0.
$$
Use $h(p_i)\le1$ in (2), substitute $L=h(s)+(1-s)L_A+sL_B$ and collect terms. This gives
$$
 R-\sum_i q_i\ge
 s h(s)+s(1-s)\delta_A+s^2\delta_B+
 \frac{1-s}{2}\sum_i u_i(1-e_i). \tag{3}
$$
In particular, the right side is at least $s h(s)$. Also $1-e_i\ge s(1-v_i)$ and $u_i(1-v_i)\ge u_i-v_i$. Hence
$$
 R-\sum_i q_i
 \ge s h(s)+\frac{s(1-s)}2(L_A-L_B). \tag{4}
$$
Indeed, the terms left after this substitution include $s(1-s)\delta_A/2$ and $(s^2+s(1-s)/2)\delta_B$.

It suffices to bound $R-\sum_i q_i$ from below by $(1-s)w_z$. This uses $w_i\le1$ at all the other points.

* If $s\ge1/2$, (3) suffices since $h(s)\ge2(1-s)$ by concavity and $w_z\le1$. The comparison is strict for $s>1/2$.
* If $s<1/2$, the special point comes last since every other frequency is at least half. Thus $w_z=\log(|F|/|A\cup B|)\le-\log(1-s)$ and $L_A-L_B=\log((1-s)/s)$. Now (4) and the scalar estimate below give strict inequality.

At $s=1/2$, equality forces $\delta_A=\delta_B=0$ and $u_i(1-e_i)=0$ for every $i$. If $u_i>0$ then $u_i=v_i=1$. Since $L_A=L_B$, the sums of the $u_i$ and $v_i$ agree, forcing $v_i=0$ wherever $u_i=0$. Each varying point other than $z$ can therefore be flipped in either direction in both fibres. The remaining points are constant ones in both. This proves the asserted equality characterization, the converse following by independence of the fair bits.

## 3. Scalar estimate

For $0<s<1/2$,
$$
 s h(s)+\frac{s(1-s)}2\log\frac{1-s}s>-(1-s)\log(1-s).
$$
With $a=(1-s)/s>1$, multiply the difference by $(1+a)^2\ln 2$ to obtain
$$
 f(a)=(1+a/2)\ln a-(a^2-1)\ln(1+1/a).
$$
Here $f(1)=0$, $f'(1)=3/2-2\ln 2>0$, and
$$
 f''(a)=1/(2a)-2\ln(1+1/a)+2/(a+1),
 \qquad f'''(a)=-\frac{(a-1)^2}{2a^2(a+1)^2}.
$$
Thus $f''$ decreases to zero and $f$ is strictly increasing as needed.

## 4. A test when more points fail to be freely addable

For an arbitrary family take $z$ varying. In each fibre $C=A,B$ define
$$
 t_i^C=\Pr_{x\in C}(i\notin x,\ x\cup\{i\}\notin C)
$$
under the uniform law. Now set $u_i=2(q_i^A-t_i^A)$ and $v_i=2(q_i^B-t_i^B)$. These are still the fractions on complete edges, and $e_i=(1-s)u_i+sv_i$. Keep the definitions of $\delta_A,\delta_B$ in terms of $u_i,v_i$. Both are still nonnegative. Inequality (2) gives
$$
 \begin{aligned}
 G-K\ \ge{}&
 s h(s)+s(1-s)\delta_A+s^2\delta_B+
 \frac{1-s}{2}\sum_i u_i(1-e_i)-(1-s)w_z\\
 &+\sum_i q_i(1-w_i)+s\sum_i q_i^B(1-h(p_i))\\
 &-(1-s)\sum_i(1+e_i)t_i^A-2s\sum_i t_i^B .
 \end{aligned} \tag{5}
$$
Indeed in (2) replace $q_i^A$ by $u_i/2+t_i^A$ and $q_i^B$ by $v_i/2+t_i^B$. In subtracting $\sum_i q_i$ use $q_i=e_i/2+(1-s)t_i^A+st_i^B$. This gives exactly the two error terms in the last line and restores the two nonnegative savings in the second.

Every choice of $z$ in a strict counterexample must make this right side **negative**, since $K\ge (1-\max_i p_i)L>G$ by the projection lower bound. This is a necessary condition on the data, without an assumption of free additions. It can be weak when many edges are absent.

## 5. Checks

The [integer replay](check_exception.py) enumerates both upward-closed fibres independently on up to four base points. It checks the conclusion and equality characterization, and also (3) and (4) whenever both fibres are nonempty. The scalar estimate is separately checked for integer sizes $1\le |B|<|A|\le60$ by clearing denominators and comparing integer powers.

Run `python3 -IB check_exception.py | diff -u exception_checks.txt -` using Python 3.10 or later. These checks are examples of the argument, which does not depend on enumeration. All proofs and software were prepared with AI assistance for independent review. The [general nested projection bound](conditional-obstruction.md) is false. The unrestricted conjecture remains open.
