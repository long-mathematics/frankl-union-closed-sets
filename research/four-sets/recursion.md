# Propagating missing-top estimates through sets of different sizes

Research draft · 14 December 2026 · [Four-set application and definitions](README.md)

Suppose a list of union-closed tests has strictly negative pooled balances at every point. A set acts on the tests if adjoining it by union preserves each test. This covers any family of proposed generators in a non-FC witness. In an ordinary counterexample we may take the family itself as the only test, with every member acting.

For any nonempty direction $C$ use $H,L,Q,M$ from [Section 1](README.md#1-endpoints-and-missing-tops). In particular $Q(C)=H(C)-L(C)$ and $L(C)\le M(C)$. A missing top counts **once**, even if several rows in its fibre lack an extension. We give a recursive sufficient condition for FC. It can start from acting sets of arbitrary sizes and does not require a bound on the number of points.

## One step

Fix $C$ of size $c\ge2$. Choose distinct points $i$ outside $C$, writing $T_i=C\cup\{i\}$. Suppose we already have bounds
$$
 Q(T_i)\ge k_i M(T_i),\qquad k_i\ge b/2,\qquad b=2^c-2.
$$
An acting $T_i$ may use $k_i=\infty$, meaning simply $M(T_i)=0$. Define
$$
 a_i=\frac{2k_i-b}{2(b+1)k_i+b},\qquad
 h_i=\frac{b+2}{2(b+1)k_i+b},\qquad z_i=a_i+h_i.
$$
Use the limits $a_i=z_i=1/(b+1)$ and $h_i=0$ at infinity. For a nonempty selection,
$$
 \boxed{\displaystyle Q(C)>
 \frac{\sum_i a_i-1}{1+\sum_i h_i}\,M(C).} \tag{8}
$$
At a pair $C$, a sum of the $a_i$ at least one is impossible, since $Q(C)<0$. At a larger $C$ one may feed the resulting coefficient into the next step if it meets the next cutoff. Every choice of children gives a valid inequality. Subtrees may overlap since each bound is on the same pooled statistics.

## Proof

Suppress the index on $a,h,z$. For each row $X$ counted by $L(i)$ with $Y=X\cup T_i$ present, charge $a$ for the empty trace on $C$ and $z$ for a nonempty proper trace. Write $D_i$ for the total. We will use
$$
 D_i+(1+a)M(T_i)\ge z(L(i)-H(i))+2hQ(T_i)-hQ(C)+aM(C). \tag{9}
$$
Fix a fibre outside $T_i$. Let $E_-,A_-$ be the indicators of the empty and full $C$-traces without $i$, and $B_-$ the number of present nonempty proper traces. Use plus signs for the layer with $i$. Let $M_-,M_+$ indicate a nonempty layer missing its full trace. With $\Delta$ denoting minus layer less plus layer, the right side becomes
$$
 a(\Delta E+\Delta A+M_-+M_+)+z\Delta B.
$$
Indeed $Q(T_i)=A_+-E_-$ on this fibre. If $A_+=1$, then $M_+=0$ and $\Delta A+M_-\le0$. The remaining differences are bounded above by the charges to $D_i$. If $A_+=0$, use $E_-+A_-+M_-\le2$, $B_-\le b$ and $aM_+\le aE_++zB_+$. Thus the right side is at most $2a+bz=1+a$ on a nonempty fibre, and zero on an empty one. This proves (9) and strengthens (7) at $c=2$.

For finite $k_i$, the identity $2h_i k_i=1+a_i$ absorbs the missing tops. For an acting child the missing-top term vanishes. Strict negativity at $i$ gives
$$
 D_i>a_i M(C)-h_i Q(C).
$$
Each output $Y$ is an upper endpoint for $C$. For a fixed proper trace at most one singleton petal can charge, by union closure. If the empty trace charges, every charge at this output uses the same petal, as uniting the empty-trace input with one from another petal would supply a forbidden row. Its total cost is at most $a_i+bz_i=1$. Otherwise there are at most $b$ charges, each at most $1/b$. Hence $\sum D_i\le H(C)\le Q(C)+M(C)$. Rearranging proves (8).

## A five-uniform example and a limitation

Take a pair $C$ and eight choices of $i$. For each $i$ choose 63 different $j$ outside $C+i$, and for each such choice take 240 distinct points $x$ outside $C+i+j$. Suppose every $C+i+j+x$ acts. No disjointness across branches is required.

* At each four-set $C+i+j$, its 240 acting children give $k=240/15-1=15$.
* At each triple $C+i$, the 63 children have $a=1/9$ and $h=1/27$, giving $k=(63/9-1)/(1+63/27)=9/5$.
* At $C$, each child now gives $a=1/8$. Their sum is one, a contradiction.

Thus this five-uniform configuration is FC. All its sets may share the same pair, so the direct pair-load criterion of [Long, Theorem 2](../../generators/completeness/linear-frankl-completeness.tex) alone cannot certify it. Total capacity there is at most one.

The test loses strength at sparse branches. Even with arbitrarily many children of the same finite quality $k$, the parent coefficient stays below $a/h=(2k-b)/(b+2)$. To pass a target $u\ge0$ with finitely many such children one needs $2k>b+(b+2)u$. The recursion therefore gives no uniform exclusion for arbitrary generators. [Exact checks](recursion.py) cover the example and the fibre calculation through core size six. The general argument is by the inequalities above.
