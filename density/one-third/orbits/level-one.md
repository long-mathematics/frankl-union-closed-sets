# A projection above five twelfths

If a strict union-closed counterexample has cube density at least one third, some coordinate has influence **greater than $1/6$**. Deleting it gives a union-closed projection of density **greater than $5/12$**, and its automorphism orbit in the original family has at most eleven points. This strengthens the [elementary fourth-moment argument](README.md) using Lei Yu's bound for ordinary indicator functions of small mean. The latter is the external analytic input. [Yu, Theorem 6 and formulas (53)–(54), version 2](https://arxiv.org/pdf/2504.02593v2)

## Applying a level-one bound to a signed derivative

Let $h_i=(f_{i=1}-f_{i=-1})/2$ and $p_i=\Pr(h_i\ne0)$ as in the elementary argument. Put $G(x,b)=\boldsymbol1\{h_i(bx)=b\}$ for $b\in\{-1,1\}$ and $x\in\{-1,1\}^{n-1}$. The variables $y=bx$ and $b$ are independent and uniform. The density of $G$ is $p_i/2$. Its linear coefficient at $x_j$ equals $\frac12\mathbb E[h_i(y)y_j]=\widehat f(\{i,j\})/2$, and its coefficient at $b$ is $\widehat f(\{i\})/2$. Consequently, writing $W(a)$ for the dimension-free supremum of the sum of squared singleton coefficients of an indicator of mean $a$,

$$
\sum_{j\ne i}\widehat f(\{i,j\})^2+\widehat f(\{i\})^2\le4W(p_i/2).
$$

We verify below that $W(a)<a/3$ for $0<a\le1/12$. Were all $p_i\le1/6$, summing gives $2W_2+W_1\le (2/3)I\le4/3$. This contradicts $W_2>2/3$ from the elementary argument. The projection formula is $\beta+p_i/2$, and twelve equally influential coordinates would already use more than the total-influence budget of two.

## Certifying the constant in Yu's bound

Let $\phi(z)=e^{-z^2/2}/\sqrt{2\pi}$, $Q(z)=\int_z^\infty\phi(t)\,dt$ and $J_w(a)=w\phi(Q^{-1}(a/w))$. With $T=21/100$, Yu proves $W(a)\le J_{w_*}(a)^2$ for $a\le T$, where $J_{w_*}(T)=\sqrt{T/2}$. These are respectively the indicator normalization and the small-mean branch of his theorem. At fixed $a$, $J_w(a)$ increases with $w$: its derivative is $\phi(z)-zQ(z)=\int_z^\infty (t-z)\phi(t)\,dt>0$.

We use $w=7/5$. At $z_0=26/25$ the rational bounds $Q(z_0)<3/20=T/w$ and $w^2\phi(z_0)^2>T/2$ give $J_w(T)>\sqrt{T/2}$, so $w_*<w$. Here $0<Q^{-1}(T/w)<z_0$. At $z_1=389/250$, one has $Q(z_1)>5/84=(1/12)/w$ and $w\phi(z_1)<1/6$. Hence $Q^{-1}(a/w)\ge Q^{-1}((1/12)/w)>z_1>1$ for $a\le1/12$, and $J_w(1/12)<1/6$.

Finally $J_w(a)^2/a=w\phi(z)^2/Q(z)$ increases in $a$ on this range. Indeed integration by parts gives $Q(z)=\phi(z)/z-\int_z^\infty\phi(t)/t^2\,dt\ge\phi(z)z/(z^2+1)$. The logarithmic derivative of $\phi(z)^2/Q(z)$ in $z$ is $-2z+\phi(z)/Q(z)\le -z+1/z<0$ for $z>1$. Thus

$$
W(a)/a\le J_w(a)^2/a\le 12 J_w(1/12)^2<1/3.
$$

The four strict rational Gaussian comparisons use the degree-14/15 alternating Taylor bounds in $z^2/2$ and their integrals, together with $333/106<\pi<355/113$. The signed lift identity is checked on every $\{-1,0,1\}$-valued function of two or three bits. Run `python3 -IB level-one.py` and compare with [level-one.txt](level-one.txt). [Checker](level-one.py)
