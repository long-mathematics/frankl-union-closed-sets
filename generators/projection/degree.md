## Layer allocation in arbitrary maximum degree

The preceding proof has a version for maximum degree $`D`$. Write $b=1-2^{1-D}$ and $c=b-1/2$. For sizes between $k$ and $K$ we obtain the following strict bounds on **every degree-$`D`$ point**. Unlike the shifted table in Chapter 1, these particular rows stand individually.

```math
\begin{array}{c|rr|r}
 D&k&K&\text{frequency exceeds}\\ \hline
 3&9&13&.5065\\[0pt]
 3&10&19&.5057\\[0pt]
 3&11&27&.5049\\[0pt]
 4&24&24&.5246\\[0pt]
 4&24&25&.5062\\[0pt]
 4&25&31&.5213\\[0pt]
 4&26&38&.5313\\[0pt]
 5&64&65&.5608\\[0pt]
 5&66&73&.6741\\[0pt]
 5&64&69&.5220\\[0pt]
 5&65&79&.5317
\end{array}
```

Combining this with Chapter 1 gives uniform thresholds $24$ for maximum degree four and $64$ for maximum degree five. At degree four, use $24$, then $25$ through $28$, then the shifted range starting at $29$. At degree five use $64$ through $73$ here, then the shifted bound starting at $74$.

### General coverage estimate

In the proof of (1) a point $z$ now has at most $D-1$ incident generators. A preimage is specified by a nonempty subset of them. When $`W\cup\{z\}`$ belongs, one generator is redundant as soon as any other one is added. Hence such a $W$ has at most $2^{D-2}$ preimages. With the same $H,L,C$ as before this gives
```math
H\le (2^{D-1}-1)L-(2^{D-2}-1)C
 \quad\Longrightarrow\quad H\le\tfrac12(L+H)+c(L+H-C).
```
Iterating gives (2) with $2^{-p-i}$ replaced by $2^{-(p-i)}c^i$. Use this new $F$ also in (3). The Lipschitz bound in $z$ is $b^p$. Monotonicity in $p$ holds when $c+1/(2A)\le1$, by the same one-step recurrence.

### Accounting for all incident generators

Define $a_s$ as before for sizes $[s,K]$, maximum degree $D$ and a point $y$ of degree $r\le D-1$ with incident sizes at least $s+1$. Take $a_0=1/2$. The crude loss bound is $q/(1+q)$ with $q=1-(1-b^s)^{D-1}$. To improve it when $A=a_{s-1}\ge1/(3-2b)$, use the following calculation for each $1\le r<D$.

Write $t$ for the average of the $r$ singleton projection ratios $t_i$ and keep $N,M,Y$ as above. Put $f_0(t)=0$ and
```math
f_h(t)=f_{h-1}(t)+F_{s,A}(t,1-f_{h-1}(t)).
```
Then $M/N\le f_r(t)$. Indeed inspect the $r$ exteriors in uniform random order. At step $h$ condition the count for the next exterior on avoiding all the preceding ones. For any fixed ordering, if their covered fraction so far is $u$, the new total is at most $u+F_{s,A}(t_i,1-u)$. Average by joint concavity. The average of $t_i$ at this step is $t$, even when $t_i$ is dependent on $u$. Monotonicity of the sum in $u$ proves the assertion by induction.

For a nonempty subset $I$ of the incident generators, let $T_I$ be the projected count as before. To bound $Y$ from below, start with $R_r=1$. For $j=r-1,\ldots,1$ set
```math
B_j=a_{\max(0,s-j-1)},\qquad
 R_j=\max\left\{0,1+(r-j)\min_{s\le p\lt K}J_{p,B_j}\left(\frac{R_{j+1}}{j+1}\right)\right\}.
```
In fact after $j$ exteriors are removed, projecting off the next exterior retains at least $B_j$ per step, by the size argument used for (6). For $|I|=j$ subtract the coverage upper bound for each extension $`I\cup\{i\}`$, adding back a share $1/(j+1)$ of its allocated count $`R_{j+1}T_{I\cup\{i\}}`$. The definition of $J$ bounds this net contribution from below for each extension. Each larger subset has exactly $j+1$ parents, so there is no duplicate charge. Nonnegativity permits clipping at zero. Summing the singleton contributions gives $Y/N\ge rR_1t$.

We may therefore use the maximum of $f_r(t)/(1+rR_1t)$ over $r$ and $0\le t\le1$ as a second loss bound. Subtract the smaller loss bound from one to get $a_s$. For the original target with minimum size $k$ use $r=D$, $s=k-1$ and **replace** $B_j$ by $a_{\max(0,s-j)}$, since the system now starts with minimum size $s+1$. With all $a$ values already computed, the final odds are at least $DR_1 a_{k-1}^{K-1}$.

### Integer implementation

The script `verify_degree.py` covers $[0,1]$ by 400 equal intervals. It evaluates the nondecreasing numerator at the upper endpoint and the denominator at the lower endpoint. For $F$, index terms by $j=p-i$ so each summand is a positive weight times $\min(z,t/A^j)$. For $A\le1$ the ratios $t/A^j$ are increasing in $j$, hence $F$ is the minimum over cuts of a prefix times $t$ plus a suffix times $z$. The verifier rounds both coefficients up on the $10^{-14}$ grid. The recursion for $f_h$ is increasing in its previous value before rounding. It therefore remains safe to substitute an upper bound and then round the new coverage term up. When evaluating $J$ at its possible minimizing knots $A^j$, round the linear payment down and the coverage argument up. All $R_j$, survival bounds and reported frequencies are rounded down.
