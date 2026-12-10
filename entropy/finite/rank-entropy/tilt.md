# A linear entropy test for nonuniform sampling by rank

Use the scaled counts of the interval proof. Here $P_a,Q_a$ are the raw counts of residual and marked rows, and $Y(a,b,u)$ counts ordered residual pairs divided by $L$. Allow any positive lower rank and any ground size $n$. Choose positive weights $w_a$ by rank. Put $z=L^{-1}\sum_a P_a w_a$ and sample two independent residual rows $X,X'$ with probability $w_{|A|}/(Lz)$ each. Write $Z=X\cup X'$, $p_i=\Pr(i\in X)$ and $q_i=1-p_i$.

For arbitrary real $c$ and $r>0$, the chain-rule argument with the binary Chase–Lovett inequality gives
```math
H(Z)\ge \varphi\sum_i q_i h_i
\ge \varphi\left(c H(X)-\frac{\log 2}{4r}\sum_i(p_i-1+c+r)^2\right),
```
where $h_i$ is the input conditional entropy in a fixed coordinate order. This uses $0\le h_i\le\log2$ and $x_+\le(x+r)^2/(4r)$. The same inequality holds with $\varphi$ replaced by $1.618$.

Set $t=1-c-r$ and $J_{abu}=a+b-u-t(a+b)+nt^2$. With $D_{abu}=w_aw_bY(a,b,u)$ we have
```math
\sum D_{abu}=Lz^2,\qquad
\sum J_{abu}D_{abu}=Lz^2\sum_i(p_i-t)^2,\qquad
Lz^2 H(X)=\sum D_{abu}\log(Lz/w_a).
```
All sums run over ordered rank pairs and their possible union sizes. Apply the tangent inequality $x\log x\ge x(1+\log(Ls_u))-Ls_u$ to the weighted multiplicity $x$ of each output of rank $u$, with freely chosen $s_u>0$. The entropy lower bound above then yields
```math
\sum_{a,b,u}D_{abu}\left[
\log s_u+1-(1-\gamma c)\log L
-(2-\gamma c)\log z-\gamma c\log w_a
-\frac{\gamma\log 2}{4r}J_{abu}
\right]\le\sum_u (P_u+Q_u)s_u,
\qquad \gamma=1.618 .
```

For $0\le c\le1$, replace $\log z$ by the secant upper bound $A+B/z$ of the convex function $-\log(1/z)$ in the variable $1/z$, using any two certified endpoints enclosing $1/z$. This makes the term linear since $\sum D_{abu}/z=Lz=\sum_a P_aw_a$. On a given interval for $L$, choose the endpoint for $\log L$ making the left side smaller. All remaining coefficients are fixed, so this is an additional linear constraint. For example, if $w_a=e^{-\alpha(a-d)}$ with $\alpha>0$ and all residual ranks at least $d$, then $e^{-\alpha(n/2-d)}\le z\le1$ by Jensen's inequality and the residual frequency cap.

This inequality is an optional refinement. Numerical trials with exponential weights alone did not exclude the minimum-five case.
