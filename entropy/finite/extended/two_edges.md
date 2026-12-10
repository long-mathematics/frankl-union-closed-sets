# Structure when just two pairs survive

We give a further restriction under the same lexicographic minimality hypothesis as in the finite search. This section is independent of the numerical exclusion. Take $m=2t+1$ and write $f_j$ for the frequency of $j$, $f_{jk}$ for the joint count and $\delta_j=t-f_j$. The notation $r_i,s_i,M_i,E$ is as in the finite argument. The order on points is inclusion of incidence columns.

**Proposition.** If $s_i=2$, then $r_i=5$. There are two distinct points $z,w$ of frequency $t$, both different from $i$, and sets $B\subsetneq C$ omitting $i,z,w$ such that the complete list of lower endpoints of the $i$-pairs is
```math
B,\quad C,\quad T_z=M_z\setminus\{i\},\quad
 T_w=M_w\setminus\{i\},\quad M_i.
```
In this list $C$ is a proper subset of both $T_z,T_w$, which are incomparable. The projection deleting $i$ has exactly two points of frequency at least half, namely $z,w$. Every member $A$ omitting $i$ satisfies
```math
A\setminus B\ \in\ \{\varnothing, C\setminus B,T_z\setminus B,
                         T_w\setminus B,M_i\setminus B\}.
```
Every one of the five traces occurs. For every $y\in C\setminus B$,
```math
z\in A\text{ or }w\in A\quad\Longrightarrow\quad
 i\in A\text{ or }y\in A
 \qquad(A\in\mathcal F),
```
and
```math
f_{zw}\ge f_{iy}+3+\delta_i+\delta_y .
```

**Proof.** By Section 3 of *Entropy and coordinate deletion*, $5\le r_i$ and $\lfloor r_i/2\rfloor\le s_i$, so $r_i=5$. Let $\mathcal P$ be the lower endpoints and $j_i(u)$ the number containing $u$. The projected family $\mathcal G$ obtained by deleting $i$ has size $2(t-2)$, and the frequency of $u\ne i$ in it is $t-\delta_u-j_i(u)$. By the projection and deletion argument in that section, $\min_{u\ne i}(\delta_u+j_i(u))\ge2$ and each minimizer has $j_i(u)\ge2$. Minimality forces equality, so every point reaching half has $j_i(u)=2$ and $\delta_u=0$.

There must be at least two such points. If $z$ were the only one, delete an inclusion-minimal member containing $z$ from $\mathcal G$. Closure survives since any union producing this member would use a submember containing $z$. The remaining family has a nonempty member, and every frequency is at most $t-3$, a contradiction.

For each point $z$ attaining half, three pairs omit $z$. The distinguished pair starting at $M_i$ contains $z$, since $j_i(z)>0$. A nondistinguished pair has its lower endpoint in $E$ and an upper endpoint either in $E$ or of the form $M_u$. An upper endpoint $M_u$ omitting $z$ requires the column of $z$ to lie below $u$. Since $f_z=t$, separation forces $u=z$. Thus both residual pairs omit $z$, and a third ends at $M_z$. There are only two nondistinguished pairs outside the residual family. Hence there are exactly two winners $z,w$, with the indicated endpoints.

The two residual lower endpoints omit both winners. Their union is again a lower endpoint omitting both, and therefore is one of the two. This orders them as $B\subsetneq C$. As $C$ omits $i,z,w$, it lies in $T_z\cap T_w$. Each of $T_z,T_w$ contains the opposite winner by separation and equal frequency. For $A$ omitting $i$, taking unions with the pair at $B$ gives $A\cup B\in\mathcal P$. Since $B$ lies in all five lower endpoints, this proves the trace statement. All five traces are distinct.

In particular $B$ is the only possible value of $A\cup B$ omitting a fixed $y\in C\setminus B$. This proves the implication. Among the rows meeting $`\{i,y\}`$, at least $`B\cup\{i\}, C, C\cup\{i\}`$ miss both winners. Hence $f_i+f_y-f_{iy}\ge 2t-f_{zw}+3$, as required.

## A bound for any chosen prefix

Let $a$ maximal columns be the prefix, $P_J$ the residual counts by mask, and $D$ the full mask. Let $I$ consist of the prefix bits with full-family frequency $t$. Put $u=P_D$, $`v_j=P_{D\setminus\{j\}}`$, and let $h$ count directions outside the prefix with $s_i=2$. Then
```math
2h\le 2u+\sum_{j\in I}v_j,\qquad
 h\le 2u+\sum_{j\in I}v_j-\max_{j\in I}v_j
```
with maximum zero for the empty index set. For each such direction mark its two rows $T_z,T_w$. A mark for a prefix winner $j$ lies in its single-missing-bit cell and is unique there since $`M_j\setminus\{i\}`$ determines $i$. A mark for any other winner has full mask. Any full-mask row carries at most two marks. Indeed a collision $`M_z\setminus\{i\}=M_v\setminus\{k\}`$ of distinct marks has $z\ne v$ and $i\ne k$. Each winner belongs to the other winner's maximal avoiding row, forcing $k=z$ and $i=v$. This accounts for the first inequality. Omit one fixed prefix winner from the count and at least one mark per direction remains. Omitting a largest cell yields the second inequality.
