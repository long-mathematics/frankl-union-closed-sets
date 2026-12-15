# An entropy inequality for every union-preserving projection

[Frequency proof](README.md) · [Reimer correction](../../../tensor/decision-trees/stability/) · [Research log](../../ongoing.md)

This deduction assumes the labelled inequality (1) of the frequency proof. It keeps track of how much information a union contains about the two input labels, even after their combined label is known. All entropies are in nats.

## 1. Arbitrary pooled frequency

For random labelled families with the notation of the proof, define
$$
 f(P)=
 \begin{cases}
 (1+\delta)(1-P)/s,&0\le P\le p_0,\\
 2-P/b,&p_0\le P\le 1 .
 \end{cases}
$$
Then
$$
                  f(P)L\le (1-\nu)J+\nu Z .                          \tag{1}
$$
For $P\ge p_0$, use the original labelled draw with probability $t=p_0/P$ and an empty-row singleton otherwise. In (1) of the proof, $L$ becomes $tL$ and $J,Z$ become $t^2J+2t(1-t)L,t^2Z+2t(1-t)L$. Rearrange. For $P\le p_0$ use a singleton consisting of the full ground instead, taking $t=s/(1-P)$. The pooled frequencies are at most $p_0$, and $J,Z$ are multiplied by $t^2$ since the full row absorbs every input. This proves the other branch. Either branch applies to a given upper bound on the pooled frequencies by monotonicity.

## 2. Information about the inputs

Let $X,Y$ be independent uniform rows of a finite union-closed family $F$ of size $m$, $W=X\cup Y$, and $L_0=\ln m$. Let $\pi$ be a map on $F$ such that $\pi(W)$ is determined by $\pi(X),\pi(Y)$. Examples are the trace on any point set or the vector of indicators for meeting each of several possibly overlapping blocks. Put
$$
 A=\pi(X),\quad B'=\pi(Y),\quad C=\pi(W),\quad
 D_\pi=D_{\rm KL}({\cal L}(C)\Vert{\cal L}(A)),\qquad
 D_F=L_0-H(W).
$$
Retain any set of coordinates that distinguishes all rows **within each fibre** of $\pi$. Use $P$ as an upper bound for their original point frequencies. Then
$$
 \boxed{\displaystyle
 H(C)-H(A)+(1-\nu)D_\pi+
 \nu\big[D_F+I(W;A,B'\mid C)\big]
 \le (1-f(P))(L_0-H(A)).}                                            \tag{2}
$$

To see this, label a row by $A$ and project onto the retained coordinates. A fibre is union-closed by idempotence of union, and the projected law given its label is uniform by injectivity. Its mean entropy is $L_0-H(A)$. Given $A,B'$, every union comes from the fibre of $C$. Thus the product log size averages at most $L_0-H(C)-D_\pi$. The projected union entropy averages at most
$$
 H(W\mid A,B')=L_0-D_F-H(C)-I(W;A,B'\mid C).
$$
Substitute in (1). This argument permits choosing a smaller frequency cap after placing high-frequency coordinates in the label.

With constant $\pi$ and $P=p_*$ this gives
$$
 p_*\ge b\left(1+\nu D_F/L_0\right)
$$
when $m>1$. For $0<p_*<1$, data processing gives a positive correction by taking the relative entropy of a Bernoulli variable of mean $2p_*-p_*^2$ against one of mean $p_*$. The correction from that one bit tends to zero with increasing $m$.

## 3. The 0.425 target

For $m>1$ and $p_*\le.425$, necessarily
$$
 D_F<.0804 L_0,\qquad
 H(X\cap R)<.39536 L_0,\qquad R=\{i:\Pr(i\in X)\le1/3\}.
$$
Indeed put $\epsilon=.425/b-1$. The first bound follows from the constant label. For the second take $\pi$ to be the trace on $R$ and retain the complement. The fixed-entropy argument of [§4](README.md#4-charging-the-union-entropy-once) applied in any order on $R$ gives $H(C)\ge 1.07868 H(A)$ since $q\ge2/3$ and $1-e^{-t}\le1/3$ there. Dropping the nonnegative divergence and information terms of (2) gives
$$
 \frac{H(A)}{L_0}\le\frac{\epsilon}{\epsilon+.07868}<.39536 .
$$
[Exact comparisons](check.py) verify these numbers. More generally, along any sequence with $p_*\to b$, the divergence $D_F$ and this entire low-frequency trace entropy are $o(L_0)$. Such a sequence need not exist.

The [labelled Reimer correction](../../../tensor/decision-trees/stability/#4-a-frequency-cap-and-an-exterior-trace) can be applied to these same fibres. Here $J-L\le H(A)-H(C)-D_\pi\le0$. Retain this negative correction in equation (8) of that note with parameter $\ln 2$, converting bits to nats. Writing $k$ for the number of points outside $R$ gives
$$
 .829854\, k\ln 2\ \ge\ L_0-H(A)+
             \frac{\ln 2}{1+3\ln 2}\cdot .07868 H(A).
$$
In particular more than $0.73704\log_2 m$ points must have frequency above one third. This places no upper bound on their number. A uniform improvement to 0.425 still needs a mechanism forcing more entropy in the trace, a larger divergence, or a larger combined cost in (2).
