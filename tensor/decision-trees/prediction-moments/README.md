# Adaptive predictions, blocks and entropy

Research draft for independent review · 23 December 2026 · [Research log](../../../research/ongoing.md) · [Exact checks](check.py) · [Output](checked.txt)

A single inequality gives the [prediction bound](../), the [exponential size bound](../moments/) and an extension to arbitrary row laws. It also bounds predictions on one family in terms of the size of **any larger family** under whose unions the first family is stable. The key quantity is the full distribution of the largest row contained in a random set.

Let $F$ be a finite nonempty union-closed family of subsets of $V$. Unused points are allowed and $\varnothing$ is optional. Read the membership bits of a row in a decision tree. Query each point exactly once on every path, even if the answer is forced. Both the next point and a prediction of its bit may depend on all previous answers. Forced bits can be appended after the row is known. For a row $A$, write

* $e(A)$ for the number of mistaken predictions,
* $j(A)$ for the number of times we predict one,
* $k(A)$ for the number of times we predict zero and observe one.

Then $|A|+e(A)=j(A)+2k(A)$. With $m=|F|$ and $0<z<1$ we have
$$
 \boxed{\displaystyle
 \sum_{A\in F} z^{|A|+e(A)}
 \ \le\ \sum_{A\in F}\left(\frac{1+z^2}{2}\right)^{j(A)} z^{2k(A)}
 \ \le\ m^{\log_2(1+z^2)} .}                                           \tag{1}
$$
The middle sum achieves the last bound for **every** tree on a full cube. Predicting zero everywhere gives the exponential size bound with variable $z^2$. Throughout, logs and entropies are in bits.

## 1. A distributional inequality

Fix independent bits of probabilities $0<q_i<1$ and let $Y$ be their random set. Write $M_F(Y)$ for the largest row of $F$ contained in $Y$, with a failure symbol when none exists. Define $\rho_F(A)=\Pr(M_F(Y)=A)$ for $A\in F$. Each of these masses is positive since $Y=A$ is possible.

Take $0<\lambda<1$. For each query of $i$ multiply by the factor in the column of its observed bit.
$$
\begin{array}{c|cc}
 &0&1\\ \hline
 \text{predict zero}&1&(1-q_i)^\lambda+q_i^\lambda-1\\
 \text{predict one}&(1-q_i)^\lambda&q_i^\lambda
\end{array}
$$
Let $W(A)$ be the product on the path to $A$. The biases $q_i$ are fixed by point before starting. For every nonnegative weight $w$ on $F$ nondecreasing under inclusion,
$$
 \boxed{\displaystyle
 \sum_{A\in F} w(A)W(A)\ \le\ U(F,w):=\sum_{A\in F} w(A)\rho_F(A)^\lambda.} \tag{2}
$$

**Proof.** Split on the first query $i$, writing $F_0,F_1$ for the two sections with $i$ erased and $w_0,w_1$ for the corresponding weights. Use the same random set $Y'$ on the remaining points for $a=M_{F_0}(Y')$ and $b=M_{F_1}(Y')$. Empty sections are allowed, with potential zero. Write $\rho_j=\rho_{F_j}$.

Suppose the two maxima coexist. Then $a\subseteq b$ since adjoining any zero-row to a one-row preserves the one-section. In fact, **every** $Z$ giving the same maximum $b$ in the one-section gives the same $a$ in the zero-section. It contains $b$ and hence $a$. Any zero-row $c$ inside $Z$ satisfies $c\cup b\in F_1$, so $c\subseteq b\subseteq Y'$ and $c\subseteq a$. Consequently
$$
       \rho_1(b)\le\rho_0(a),\qquad w_0(a)\le w_1(b).                 \tag{3}
$$

Put $q=q_i$ and $r_x=\Pr(b\text{ exists}\mid a=x)$ for $x\in F_0$. Independence of bit $i$ gives
$$
 \rho_F(x)=\rho_0(x)(1-qr_x)\quad(x\in F_0),\qquad
 \rho_F(y\cup\{i\})=q\rho_1(y)\quad(y\in F_1).
$$
With $U_j=U(F_j,w_j)$ this immediately gives $U(F,w)\ge(1-q)^\lambda U_0+q^\lambda U_1$. For the other prediction use
$$
 (1-qr)^\lambda\ge 1-[1-(1-q)^\lambda]r\qquad(0\le r\le1).
$$
The term multiplying the loss in the zero-section satisfies
$$
 \begin{aligned}
 \sum_{x\in F_0} w_0(x)\rho_0(x)^\lambda r_x
 &=\mathbb E[{\bf1}_{a,b\ \mathrm{exist}}\,w_0(a)\rho_0(a)^{\lambda-1}]\\
 &\le\mathbb E[{\bf1}_{b\ \mathrm{exists}}\,w_1(b)\rho_1(b)^{\lambda-1}]
 = U_1 .
 \end{aligned}
$$
Terms under an indicator are evaluated only on its event. The inequality is (3) with $\lambda-1<0$. Hence $U(F,w)\ge U_0+[(1-q)^\lambda+q^\lambda-1]U_1$. Both recurrences have nonnegative coefficients. Induct on the remaining points, starting with a singleton on the empty ground or the empty family. This proves (2).

For (1) use $w=1$, $q_i=1/2$ and $\lambda=1-\log_2(1+z^2)$. The middle sum is the left side of (2), and $\sum\rho_F(A)^\lambda\le m^{1-\lambda}$ by Hölder. Also $(1+z^2)/2\ge z$. On a full cube $\rho_F$ is uniform and either prediction gives the same sum of factors at each node.

## 2. A family stable under more unions

Let $G$ be nonempty and union-closed. Let $K$ be any union-closed family on the same ground with $G\vee K\subseteq G$, where $\vee$ takes all pairwise unions. Put $F=G\cup K$, itself union-closed. Then $G$ is an upper subset of $F$. We may take $F$ as large as the stabilizer
$$
 \operatorname{Stab}(G)=\{B\subseteq V:\ \forall A\in G,\ A\cup B\in G\}.
$$
This family contains $G$ and is closed under unions. For a uniform random subset $Y$ of $V$ put $Q=\Pr(\exists A\in G:A\subseteq Y)$. Then
$$
 \boxed{\displaystyle
 \frac1{|G|}\sum_{A\in G}\left(\frac{1+z^2}{2}\right)^{j(A)}z^{2k(A)}
 \le \left(\frac{Q}{|G|}\right)^\lambda\le |F|^{-\lambda}.}          \tag{4}
$$
In particular, for a uniform row of $G$ the expected size plus the expected number of mistakes is at least $\log(|G|/Q)\ge\log|F|$. Take the left derivative at $z=1$, where the bounds agree.

Indeed, apply (2) with $w={\bf1}_G$ and Hölder on $G$. The tree can be extended arbitrarily on paths impossible for $G$. The largest row belongs to $G$ exactly when $Y$ contains some member of $G$. The comparison $Q\le |G|/|F|$ is the [uniform cube comparison](../../../research/full-conjecture/union-products/pivotal.md#2-comparing-a-uniform-cube-with-a-uniform-family). Here is a short proof. The number $d_A$ of sets with maximum $A$ decreases weakly with inclusion in $F$. For $A\subseteq B$, any extra points $T$ allowed above $B$ are allowed above $A$, since a row inside $A\cup T$ using a point of $T$ would also enlarge $B$ inside $B\cup T$. Thus the function $1/d_{M_F(Y)}$, set to zero on failure, is increasing on the cube. Its mean is $|F|/2^{|V|}$ and its mean times the indicator of coverage by $G$ is $|G|/2^{|V|}$. The two increasing functions have nonnegative covariance, by conditioning on the last bit and inducting. This proves the comparison.

**Why retain the distribution?** A scalar induction using just the stabilizer sizes would need a bound that already fails in the derivative problem. Take the two sections of $G$ at its first point, written as bit masks on the remaining four points,
$$
 G_0=\{1,6,7,9,11,13,15\},\qquad G_1=G_0\cup\{14\}.
$$
Here $G$ is union-closed, with stabilizer sizes $8,12,20$ for $G_0,G_1,G$. Predicting one at the root costs one unit of size plus mistakes. Substituting the two child lower bounds gives only
$$
       1+\tfrac7{15}\log 8+\tfrac8{15}\log12<\log20.
$$
The recurrence in Section 1 keeps the information that the scalar substitution loses.

## 3. The exact local test for a block

Take a finite product of finite join semilattices with $x\le y$ when $x\vee y=y$. Let $F$ be closed under coordinatewise joins. Use a fixed product reference law for $Y$, positive everywhere. Coordinates within one factor may be dependent. Query disjoint blocks of factors until all factors are read. Each block may depend on earlier answers. Use the corresponding marginal reference law when defining maxima and $\rho$ on a block.

For the next block $B$ (identified with its alphabet), choose a nonnegative function $t$ on $B$. It suffices to check
$$
 \sum_{x\in H}t(x)\le\sum_{x\in H}\rho_H(x)^\lambda
 \qquad\text{for each nonempty join-closed } H\subseteq B.              \tag{5}
$$
Then (2) holds with $W$ the product of the observed factors $t(x)$. Condition (5) is necessary for a rule valid for every family, by using one block, $F=H$ and constant weights.

**Proof.** Freeze the remaining reference input $Y'$. For every block value $x$ let $F_x$ be the section and $a_x=M_{F_x}(Y')$ when it exists. Put $T=\{x:a_x\text{ exists}\}$. This is join-closed by taking joins of rows below $Y'$ in their remaining coordinates. If $x\le y$ in $T$ then $a_x\le a_y$ since $a_x\vee a_y$ belongs to $F_y$ and lies below $Y'$. Moreover every remaining input giving $a_y$ in $F_y$ gives $a_x$ in $F_x$. It contains $a_x$, and joining any feasible $F_x$ row with $a_y$ shows that row lies below $a_y$, hence below $Y'$ and then $a_x$.

Write $\rho_x$ for the maximum law of the section. This inclusion gives $\rho_x(a_x)\ge \rho_y(a_y)$. Thus
$$
 b_x=w(x,a_x)\rho_x(a_x)^{\lambda-1}
$$
is increasing on $T$. Given $Y'$, the maximum in $F$ has first coordinate $x$ with probability $\rho_T(x)$ and then remaining coordinates $a_x$. In particular
$$
 \rho_F(x,a)=\rho_x(a)\mathbb E[\rho_T(x)\mid a_x=a].
$$
By concavity of the power,
$$
 U(F,w)\ge\mathbb E\sum_{x\in T} b_x\rho_T(x)^\lambda
          \ge\mathbb E\sum_{x\in T} b_x t(x)
          =\sum_x t(x)U(F_x,w_x).
$$
For the second inequality decompose $b$ into a nonnegative sum of indicators of upper subsets $H$ of $T$. Each is join-closed and $\rho_H(x)=\rho_T(x)$ on $H$, since a maximum in $T$ above a feasible member of $H$ belongs to $H$. Empty sums cause no problem. Induct on remaining factors.

If a known collection $P$ of block values preserves the current family by joining into that block alone, then $T$ and every such $H$ are stable under joining with $P$. Thus one may restrict (5) to those $H$. For Boolean blocks pure rows supported within the block always give such operations, even after conditioning on earlier bits. This is the stability condition for the admissible tests in the [uniform Frankl-completeness manuscript](../../../research/fc-leading/).

### Logarithmic costs and their dual

For a real cost $c$ use the local condition
$$
 \sum_{x\in H} c(x)\ge\sum_{x\in H}-\log\rho_H(x)=:L(H).               \tag{6}
$$
Then for increasing nonnegative $w$,
$$
 \sum_{A\in F} w(A)(-\log\rho_F(A))
 \le\sum_{A\in F}w(A)\sum_{\text{path of }A}c(x).
$$
Indeed use the conditional identity above, convexity of $-\log$ and (6) with increasing weights $w(x,a_x)/\rho_x(a_x)$. The $-\log\rho_x(a)$ terms pass to the children. The same single-block test gives necessity. If $w$ is a probability law, the left side equals its entropy plus its divergence from $\rho_F$ including the failure symbol.

For a block marginal $p$, minimizing $\sum p(x)c(x)$ under (6) is dual to maximizing $\sum_H \alpha_H L(H)$ with $\alpha_H\ge0$ and $\sum_{H\ni x}\alpha_H=p(x)$. This follows from finite linear programming duality with unrestricted cost variables. With all join-closed tests the primal is feasible by a large constant and the dual by singleton tests. With the stability restriction and an increasing law on the current family the marginal also has a feasible decomposition. It is the expectation of the upper level decompositions of $w(x,a_x)/\rho_x(a_x)$ on $T$.

For two fair bits in order $00,10,01,11$ two admissible vectors are
$$
 (1,1,1,5),\qquad (0,2+\tfrac12\log 3,2+\tfrac12\log 3,4-\log 3).
$$
The [integer and rational check](pairs.py) tests every one of the 13 nonempty union-closed subfamilies by exponentiating twice (6). Relative to charging two bits per occurrence, these save respectively
$$
 2(p_{10}+p_{01})-1,\qquad (\log 3)(p_{11}-(p_{10}+p_{01})/2).
$$
Use the largest positive saving or zero. Savings add over disjoint pairs, even when the pairs and the chosen rules depend on earlier answers, in which case the probabilities are conditional and the savings averaged over paths.

## 4. Nonmonotone row probabilities

Let $\mu$ be any law on $F$ and $v$ a positive increasing probability law there. Applying the log-sum inequality and (2) with $w=v^{1-\lambda}$ gives
$$
 \lambda H(\mu)\le\mathbb E_\mu[-\log W]+(1-\lambda)D(\mu\Vert v)
 +\log\sum_A v(A)^{1-\lambda}\rho_F(A)^\lambda .
$$
The last term is nonpositive by Hölder. With $\mu=v$ divide by $\lambda$ and let $\lambda$ decrease to zero in the single-bit version. The last term divided by $\lambda$ tends to $-D(\mu\Vert\rho_F)$, recovering the [prediction inequality](../#1-prediction-and-entropy) with the divergence retained.

For the fair single-bit version set
$$
 C=\inf_v\mathbb E_\mu[-\log v(A)],\qquad J=\mathbb E_\mu j(A),\qquad K=\mathbb E_\mu k(A).
$$
This $C$ is the [maximum entropy obtainable by moving probability upward](../../../research/full-conjecture/union-products/rate-equivalence.md#3-computing-a-one-input-capacity) when $\mu$ has full support. We have
$$
 H(\mu)\le J+(1-\lambda)(C-J)-K\log(2^{1-\lambda}-1).
$$
If $C>J$, minimizing over $\lambda$ yields
$$
 H(\mu)\le J+(C-J)h\left(\min\left\{\frac K{C-J},\frac12\right\}\right)
$$
with $h$ the binary entropy. Indeed set $u=1-2^{-(1-\lambda)}$ and minimize $-K\log u-(C-J-K)\log(1-u)$ over $0<u<1/2$, taking limits at the endpoints. For $C\le J$ retain $H(\mu)\le C$. For the projection of a uniform row onto a set of points the gap $C-H(\mu)$ is at most the conditional entropy of the exterior given that projection, by taking uniform $v$ on the projected support.

## Checks and scope

~~~sh
python3 -IB check.py | diff -u checked.txt -
python3 -IB pairs.py
~~~

The first check maximizes over all single-bit adaptive trees and predictions for $\lambda=1/2$, constant weights, and biases $9/25,1/2,16/25$ up to permutation on four points. It also tests the coverage comparison and the failure of scalar induction. The second reports tight counts 5 and 3 for the pair vectors. Neither checks every block size. The general argument is a research draft. It supplies additional entropy constraints and leaves the global frequency bound open.
