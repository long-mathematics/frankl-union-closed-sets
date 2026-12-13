# A sharp lower bound for the information a union gives about its inputs

[Refinement at predictable coordinates](tail.md) · [Scalar proof and checks](scalar.md) · [Rational checker](check.py) · [Output](checked.txt) · [Projection counts](../../full-conjecture/union-products/conditional.md) · [Research log](../../ongoing.md)

**Research draft for independent review, 13 December 2026.** For two independent random sets we bound the sum of the two mutual informations with their union. This strengthens the golden-ratio union entropy bound by retaining the excess conditional entropy of the projections. It applies to different input laws and needs no closure hypothesis. The constant is sharp on a single bit. The proof includes a short computer-assisted scalar comparison.

Let $A,B$ be independent random subsets of the same finite ground set. Put $G=A\cup B$. Use natural logs. For a row $X$ let $X_i$ be its **omission** bit at point $i$. Write $q_i^X=\Pr(X_i=1)$, and in an arbitrary fixed order write $e_i^X=H(X_i\mid X_{<i})$. Set
$$
 T=\tfrac12\sum_i(q_i^A e_i^B+q_i^B e_i^A),\qquad
 K=\tfrac12(H(G\mid A)+H(G\mid B)),\qquad
 c=\frac{\sqrt5-1}{2},\quad \varphi=1+c .
$$

**Theorem.** We have
$$
 \boxed{\displaystyle
      \frac{I(A;G)+I(B;G)}2=H(G)-K\ \ge\ cT .}                       \tag{1}
$$
Consequently
$$
                       H(G)\ge\varphi T+(K-T),\qquad K\ge T.         \tag{2}
$$
In particular for iid inputs with common law $X$,
$$
         I(A;G)\ge c\sum_i q_i^X e_i^X .
$$

To see $K\ge T$, conditional on $A$ the union is equivalent to the projection of $B$ onto the points omitted by $A$. By the chain rule, on any fixed projection, each retained bit has at least its entropy given the entire earlier history. Apply this to both projections and average. The two terms in (1) are equal in the iid case. The proof below uses a common order when the laws differ.

For a single point omitted with probability $c$ by either input, the union omits with probability $c^2=1-c$. Thus $H(G)=h(c)$ and $K=T=c h(c)$, where $h$ is the binary entropy. This proves sharpness. For context, [Chase and Lovett](https://arxiv.org/abs/2211.11689) prove the sharp golden-ratio estimate for independent union entropy. The additional term in (2) measures the cost of not seeing earlier input bits in a projection. The bound on the full entropy alone need not be better than every other estimate based on the forecasts.

## 1. What changes in a family

For a row of any law $X$ supported on a union-closed family of size $m$, take iid inputs, use $q_i=q_i^X$ and let $P$ be the largest point probability. For $X_S$ the restriction to $S$,
$$
 \boxed{\displaystyle
 \sum_i q_i e_i^X\ \le\ \mathbb E_A H(X_{V\setminus A})
       \ \le\ \ln m-c\sum_i q_i e_i^X .}                            \tag{3}
$$
In the middle expression, the entropy of a fixed projection is evaluated before averaging over $A$. This is exactly $K$. The upper bound uses $H(G)\le\ln m$. Both ends improve when the sum is larger. One can maximize the sum by reading the largest omission probabilities first, since interchanging two consecutive bits puts the mutual information between them, conditional on earlier bits, at the weight of the first one.

For uniform counting, put $L=\ln m$. Then $K-(1-P)L\le(1-\varphi(1-P))L$. For instance at $P\le0.4$ this gives
$$
          0.6L\le K\le(1-0.6c)L<0.62918 L .
$$
The [lower correction for distinct incidence columns](../../full-conjecture/union-products/conditional.md#1-a-lower-bound-with-a-positive-correction-for-dependence) can be combined directly with (3). Another simultaneous consequence of (2) is
$$
      D(\mathcal L(G)\Vert\mathcal L(X))+(K-T)
                       \le L-\varphi T .                             \tag{4}
$$
Thus divergence of the union law from uniformity and the projection excess use the same allowance. This does not on its own improve the [universal frequency bound](../resampling/mixture/ordered/).

**Example of a positive excess.** Take independent rows with the same law, each equally likely to be the empty set, the first singleton or the second singleton. Each omission probability is $2/3$. Then $T=(2/3)\ln3$, and $K=(\ln3+2h(2/3))/3$. Their difference is $(\ln3-(4/3)\ln2)/3>0$. Here the input support is contained in the four-row cube.

## 2. A conditional comparison

At one index write $x,y$ for the respective omission forecasts given the two separate pasts. In this section condition on the union past $G_{<i}$, and let all expectations refer to that conditional law. The two pasts can be dependent in this law. Set
$$
 w=\mathbb E[xy],\quad v=\mathbb E[y\mid A_{<i},G_{<i}],\quad
 v'=\mathbb E[x\mid B_{<i},G_{<i}] .
$$
The contributions to $H(G)$ and $K$ after averaging over $G_{<i}$ are respectively $h(w)$ and $\mathbb E[x h(v)+y h(v')]/2$. Indeed each union omission bit is the product of the two omission bits. For $H(G\mid A)$, fixing the entire first input reveals the second input exactly at earlier positions omitted by the first. Independence means that the conditional law of the second input depends only on this earlier information. The new bit of the union has entropy $h(v)$ if $A_i=1$, and zero otherwise. Before that bit is read, conditional on $A_{<i},G_{<i}$, its multiplier $A_i$ has mean $x$. The other conditional entropy follows by exchange of inputs.

We claim that for **any** such joint forecast law
$$
 h(w)-\tfrac12\mathbb E[x h(v)+y h(v')]
 \ge \tfrac c2\mathbb E[x h(y)+y h(x)].                              \tag{5}
$$
After averaging over the union history, $x,y$ regain independence, giving (1) by summation. The cases $w=0,1$ of (5) are immediate since $xy$ is respectively zero or one almost surely.

For $0<w<1$ put $s=-\ln(1-w)>0$. For any positive function $\lambda$ predict $v$ by $1-\exp(-s\lambda(x))$, and use the corresponding rule for $v'$. Since $h(v)$ is bounded above by the cross entropy of this prediction, we obtain
$$
 h(w)-\tfrac12\mathbb E[x h(v)+y h(v')]
 \ge \mathbb E\left[
    D(x,y)s+\tfrac{xy}2\big(l_{\lambda(x)}(s)+l_{\lambda(y)}(s)\big)
 \right],                                                           \tag{6}
$$
where
$$
 D(x,y)=1-xy-\tfrac12(x(1-y)\lambda(x)+y(1-x)\lambda(y)),\qquad
 l_\lambda(s)=\ln\frac{1-\exp(-\lambda s)}{1-\exp(-s)} .
$$
In deriving (6) use $\mathbb E xy=w$ and replace $v$ by $y$ inside the expected cross entropy since the latter is affine in $v$ with coefficients known from $A_{<i},G_{<i}$. The same reasoning applies to $v'$.

Choose
$$
                  \lambda(x)=1/x+1-c\quad(x>0),\qquad \lambda(0)=1.
$$
Then $D(x,y)\ge c(x(1-y)+y(1-x))/2$, with equality for $x,y>0$. The following scalar inequality finishes the proof by applying it for $x,y$ separately and multiplying by $y/2,x/2$, respectively.
$$
 \boxed{\displaystyle c(1-x)s+x\,l_{\lambda(x)}(s)\ge c h(x)
   \qquad(0\le x\le1,\ s>0).}                                       \tag{7}
$$
The [proof of (7)](scalar.md) reduces to univariate convex minimization at rational endpoints and an analytic check around the equality point $x=c,\ s=-\ln c$.

### Choosing the next point from the union

More generally, at every step choose an unread point deterministically from the union bits seen so far, continuing until all have been read. Let $x,y$ now be the two forecasts at that point given the respective bits on the path, using the original marginal laws on those coordinates. Replace $T$ in (1) and (2) by
$$
 T_{\rm tree}=\tfrac12\mathbb E\sum_{\rm steps}(x h(y)+y h(x)).
$$
Indeed on fixing a union path and compatible histories of both parents, following that path imposes no further restriction. The two new bits have independent laws with parameters $x,y$. The same calculation for $K$ applies, since knowing the entire first parent and the union history specifies exactly the earlier constraints on the other parent. Use (5) directly at each node. Conditional Jensen gives $K\ge T_{\rm tree}$. The ordered union bits encode the full union bijectively, including when conditioning on either input.

Here is a strict improvement in a union-closed family. Use independent uniform **omission** words
$$
             000,\quad010,\quad100,\quad101,\quad111
$$
on points $a,b,d$. These words are closed under intersection. Their one-probabilities are $3/5,2/5,2/5$, so an optimal fixed order is $a,b,d$ with $T=(2\ln5+h(3/5))/5$. Start with $a$ and swap the last two queries exactly when the union omits $a$. This event has probability $9/25$. On it the two parents are independently uniform on the last three words, with conditional omission probabilities $1/3,2/3$ at $b,d$. Hence the gain is
$$
 T_{\rm tree}-T=\frac9{25}\cdot\frac13\big(2h(1/3)-\ln3\big)>0.0209 .
$$

One cannot simply substitute $K$ for $T$ in (1). For iid uniform singletons on a two-point set, $K=\ln2$ and $H(G)=\tfrac32\ln2<\varphi K$.

## 3. A kernel for other comparisons

The unspecialized form (6) can be preferable when the difficult forecasts lie in a narrow range. In particular take $1\le\lambda\le2$ constant and put
$$
 J_\lambda(x,y)=\inf_{s>0}
     \left\{\left(1-\lambda(x+y)/2+(\lambda-1)xy\right)s
                    +xy\,l_\lambda(s)\right\}.
$$
For each index one can choose a separate $\lambda$ and lower-bound its contribution to $H(G)-K$ by $\mathbb E J_\lambda(x,y)$ for **independent** forecasts. The kernel is nonnegative, separately concave and zero if $xy=0$. For the cases $w=0,1$ in the conditional comparison the bound follows by taking limits in the kernel. The same argument works for a function $\lambda(x)$ in (6) whenever $D(x,y)\ge0$ and the endpoint limits apply.

For $c\le a<1$ take $\lambda=\ln(1-a)/\ln(1-a^2)$, which lies in $[1,2]$. Then
$$
                     J_\lambda(a,a)=h(a^2)-a h(a).
$$
Indeed $s=-\ln(1-a^2)$ is a stationary point since the cross-entropy estimates are exact there for constant forecasts $x=y=a$, and $l_\lambda$ is convex as shown in the [scalar proof](scalar.md). Thus the kernel has the sharp value at the active pair for the two-valued forecasts $0,a$, even if the union history distinguishes the types. This does not assume that the two forecasts are independent conditional on that history.
