# Predicting bits of a union-closed family

[Ongoing research](../../research/ongoing.md) · [Conditioned union counts](../../research/full-conjecture/conditioned-counts.md) · [Exact checks](check.py) · [Output](checked.txt)

Research draft for independent review · 12 December 2026

A decision tree for recognizing a row also gives a collection of disjoint intervals in the Boolean cube. The cost of specifying a missing point in those intervals is at most the error probability of predicting its bit at the time it is queried. This gives an entropy inequality for **every** tree, with a separate parameter for each point. The inequality also has a proof by a tensor Gram determinant.

The new bound rules out the [53,315-row test data](../../research/full-conjecture/conditioned-counts.md) without first conditioning on any coordinates. The earlier overlap test needed four marked coordinates. A different example shows why the resulting whole-family entropy bound alone is insufficient for Frankl.

## 1. Prediction and entropy

Use base-two logs. Let $X$ have law $\mu$ on a finite nonempty union-closed family $F$ of subsets of $V$. We allow the empty row to be absent. Assume that $\mu(A)\le\mu(B)$ whenever $A\subseteq B$ in $F$. This includes the uniform law. Let $p_i=\Pr(i\in X)$.

Use a binary decision tree querying membership of one point at a time until the row is known. Query only varying coordinates. Choices may depend on all answers so far. At each node predict the more probable answer, and write
$$
 c_i=\sum_{\text{nodes querying }i}
       \min\{\Pr(\text{left child}),\Pr(\text{right child})\}.
$$
These are unconditional probabilities. In particular $c_i\le\min(p_i,1-p_i)$. Write
$$
 f(x,y)=(x+y)\log(x+y)-x\log x-y\log y
$$
with $0\log0=0$.

**Theorem.** For every such tree,
$$
 H(X)\ \le\ \sum_i f(p_i,c_i)\ \le\ \sum_i(p_i+c_i)\ \le\ 2\mathbb E|X|. \tag{1}
$$

In fact for any $0<q_i<1$, draw a random subset $Y$ by including points independently with probabilities $q_i$. Let $M(Y)$ be the largest row of $F$ contained in $Y$, using a special failure symbol if there is no such row. With $\rho$ its law,
$$
 H(X)+D(\mu\Vert\rho)
 \ \le\ -\sum_i[p_i\log q_i+c_i\log(1-q_i)]. \tag{2}
$$
The divergence uses zero mass on the failure symbol for $\mu$. It is always nonnegative. Dropping it and optimizing separately at $q_i=p_i/(p_i+c_i)$ gives the first inequality of (1), using limits for boundary cases. The choice $q_i=1/2$ gives the second by comparison with the optimum.

There is another finite-size consequence. For a uniform law on $m$ rows let $S=\sum_{A\in F}|A|$ and $W(m)=\sum_{j=0}^{m-1}\operatorname{popcount}(j)$. Then
$$
 m\log m\le f(S,W(m))\le S+W(m).
$$
Indeed $m\sum_i c_i\le W(m)$ by tree induction using $W(a+b)\ge W(a)+W(b)+\min(a,b)$. This last inequality follows by the left derivative at $t=1$ of [the binary polynomial inequality](../marked-omissions/forest/README.md#1-forest-rank-in-a-cube), where equality holds at one. Use a common $q$ in (2) and optimize. The binary entropy bound on each split also gives $2\sum_i c_i\le H(X)$ for any input law.

The last bound in (1) recovers [Reimer's average size theorem](https://doi.org/10.1017/S0963548302005230) for uniform rows. [Balla, Bollobás and Eccles](https://www.igorballa.com/nov-30-UC.pdf) determined the exact minimum total size at fixed cardinality and ground size. Our interest here is the dependence on the tree and the distribution, including conditional distributions.

## 2. Matching omissions to larger rows

For each $A\in F$ we construct $S_A\subseteq V\setminus A$ with
$$
 B\in F,\quad B\cap S_A=\varnothing\quad\Longrightarrow\quad B\subseteq A .
$$
For each $i$ the rows $A$ with $i\in S_A$ will be matched injectively to strict supersets containing $i$ across the very nodes where they answered zero to $i$.

Construct the witnesses from the leaves up, requiring the implication only within the current node. A singleton needs no marks. At a split on $i$, keep the children's marks for now. A one-row $A$ still satisfies the implication. If a zero-row $B$ avoids its marks, $A\cup B$ is a one-row avoiding them too, so $B\subseteq A$.

For a zero-row $A$ add $i$ to its marks precisely if a one-row avoids the old marks. In this case we can choose such a one-row $B$ **containing** $A$, by taking a union. Match $A$ to $B$. The row $B$ determines $A$ uniquely as the largest zero-row contained in $B$. Indeed every such zero-row avoids the old marks of $A$ and so lies in $A$. Hence the match is injective, and the enlarged marks establish the implication at the parent. Here every node is union-closed since its prefix is fixed.

At a split the mass of the newly marked rows is bounded by the zero-child mass, and also by the one-child mass since each match goes upwards. Thus $\Pr(i\in S_X)\le c_i$ simultaneously for every $i$. The entire interval $[A,V\setminus S_A]$ has largest contained row $A$. In particular
$$
 \rho(A)\ge \prod_{i\in A}q_i\prod_{i\in S_A}(1-q_i).
$$
Take negative logs and average to prove (2). The matching also allows the smaller bound from a maximum matching between comparable rows across each split, with each matched edge weighted by the mass of its lower endpoint.

## 3. An independent determinant proof

For a row $A$, take the tensor product of unit vectors $e_0$ at absent coordinates and $\sqrt{q_i}e_0+\sqrt{1-q_i}e_1$ at present ones. Write $q(A)=\prod_{i\in A}q_i$. The Gram matrix is
$$
 G_{AB}=\prod_{i\in A\triangle B}\sqrt{q_i}
       =\frac{q(A\cup B)}{\sqrt{q(A)q(B)}}.
$$
For any upper subset $U$ of the poset $F$, its principal determinant is
$$
                 \det G_U=\prod_{A\in U}\rho(A)/q(A). \tag{3}
$$
Indeed $q(A\cup B)=\sum_{D\in F:D\supseteq A\cup B}\rho(D)$. For $A,B\in U$ the sum uses only $D\in U$. The numerator matrix factors as the unit triangular containment matrix on $U$, the diagonal of masses, and the transposed containment matrix.

For **any** binary row set, splitting on $i$ into children of sizes $a,b$ gives
$$
 \det G\ge(1-q_i)^{\min(a,b)}\det G_0\det G_1,
$$
where the children use the remaining factors. Orthogonalize the larger group first. For the smaller group, the component in the queried factor perpendicular to the common vector of the larger group survives projection away from its span. This part alone contributes $(1-q_i)G_{\rm small}$ to the residual Gram matrix. The rest is positive semidefinite. Monotonicity of the determinant on positive definite matrices gives the claim, also immediate for an empty child.

Restrict the tree to $U_t=\{A:\mu(A)\ge t\}$ for $t>0$. Iterate the split inequality and take logs in (3), with empty determinant one. Integrate in $t$. Each row contributes with weight $\mu(A)$. At a node, the integral of the minimum of the two child counts is at most the minimum of their integrated counts. Its coefficient $\log(1-q_i)$ is negative. This gives
$$
 \sum_A\mu(A)\log(\rho(A)/q(A))\ \ge\ \sum_i c_i\log(1-q_i),
$$
which is (2). This proof uses only finite-dimensional tensor products and the triangular containment factorization.

## 4. Local tests and limitations

Fix a point set $T$. To predict the bits in $T$, a tree may ignore the other bits, or first read some or all of them for free. Query until the trace on $T$ is known. Using only the errors charged in $T$ gives
$$
 H(X\cap T\mid X\setminus T)\ \le\ \sum_{i\in T} f(p_i,c_i). \tag{4}
$$
Indeed condition on each full exterior. The remaining family is union-closed and its conditional weights are increasing. The tree restricts to one there, skipping constant answers. Apply (2) at the same $q_i$ for all exteriors, discard the divergences and average. The weighted errors can only decrease on splitting nodes by exterior. Now optimize.

In the [conditioned overlap test](../../research/full-conjecture/conditioned-counts.md) let $X$ be uniform on the $w$ rows of a specified trace on $K$, let $B$ be a member and set $T=B\setminus K$. Joining with $B$ conveys exactly the exterior information on this trace. If at most $u$ target rows are available then
$$
            \log(w/u)\le \sum_{i\in T} f(p_i,c_i).
$$
This is never weaker than the previous $2\sum_{i\in T}p_i$. It can use any available upper bounds on the prediction errors since $f$ is increasing in each argument.

**Example caught by the test.** On 18 points take the rows of sizes $0,8,13,15,16,17,18$. They fail union closure and have $m=53{,}315$ and common degree $d=26{,}470$. In the old overlap test every choice of up to three marked coordinates passed. Here take $B$ to be the top and $K$ empty. With $N(k,j)$ the number of rows having any given prefix of length $k$ with $j$ ones, use
$$
 N(k,j)=\sum_{r}\binom{18-k}{r-j},\qquad
 C_{k+1}=\sum_{j=0}^k\binom kj\min\{N(k+1,j),N(k+1,j+1)\}
$$
over the stated ranks, with out-of-range terms zero. Query in a fixed order, so $c_i=C_i/m$. The [integer check](check.py) gives
$$
       \sum_i f(d,C_i)<m(\log m-2/5),\qquad
       f(18d,\textstyle\sum_i C_i)\ge m\log m.
$$
Thus the entropy inequality fails by over $2/5$ bit per row even though one common bias in the right side of (2) cannot detect this using only the entropy term on the left.

**Example missed by (1).** Write a 12-bit row as two 6-bit integers. Include every row in which either integer is 0 or 63, then add $(1,1),(2,2),(4,4)$. There are 255 rows. The degrees are 126 or 127. Yet $(3,3)$ is missing. Each direction has at least 64 pairs differing just in that direction. Every tree must query the differing point on the two paths before separating them, so $255c_i\ge64$. These disjoint pairs themselves provide comparable matches. The check gives
$$
                 12 f(126,64)>255\log255.
$$
Thus every tree passes the first inequality of (1) for the uniform law, even with the matching refinement. This only limits the whole-family entropy test with the divergence discarded. It says nothing against Frankl for union-closed families.

## 5. Replay

With Python 3.10 or later run

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The replay also constructs witnesses on every nonempty union-closed family on four labelled points for three tree rules and two increasing weight choices. All comparisons use integers. For the large strict gap it bounds $\log_2(x^x)$ by the adjacent integers given by the bit length of $x^x$.
