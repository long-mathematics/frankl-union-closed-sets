# Two intersecting triples force more than 141 members

**Proposition.** In a finite union-closed family let $m$ count all members, including the empty set if present. Let $q\ge15$ count distinct nonzero incidence columns. If every point has frequency strictly below $m/2$ and two distinct three-element members meet in $k$ points, then

$$
\begin{array}{ll}
87m\ge864q-625 & (k=1),\\
17m\ge196q-118 & (k=2).
\end{array}
$$

Thus for $m\le141$ all triples are pairwise disjoint. The proof is independent of any smaller-ground theorem.

The weights $a,b,z$ below are from [Project Zeta, Proposition A.1](https://github.com/ZetaAstra/frankl-strict-abundance/blob/main/sections/overlap.tex), which also credits Blok for the two-point overlap weights. The full-cube argument is attributed to [Pacheco, Theorem 4](https://mathdb.com/api/solution-artifacts/def79bfe-8155-411c-9fd5-b4d49ea3f540/media#page=11) in the [Asaka-Astronage thirteen-point proof](https://github.com/Asaka-Astronage/frankl-union-closed). We give the proof and local computation here.

## Reduction and cubes

A singleton is impossible since adjoining it injects members omitting its point into members containing it. A pair is impossible since adjoining it injects members containing neither point into those containing both. This would make the sum of the two frequencies at least $m$.

Identify equal columns, preserving closure, the number of rows, and the frequencies of the retained columns. Points within a triple have distinct columns, since otherwise the triple would shrink to a singleton or pair. Outside points differ from all its points on the triple itself. Thus both triples $S,T$ and their intersection survive. Work on the resulting $q$ points, with frequency cap $t=\lfloor(m-1)/2\rfloor$.

For $`S=\{u,v,w\}`$ group the rows by their part outside $S$. Every occupied group contains a row with trace $S$ by union with $S$. More rows omit both $u,v$ than contain both, since the difference is $m-f_u-f_v>0$. Some group therefore has both the empty trace and the singleton $`\{w\}`$. The union $M$ of all members disjoint from $S$ is a member, and union with $M$ now gives $`M\cup\{w\}`$. Repeat for each singleton and take unions to obtain all eight $M\cup A$ with $A\subseteq S$. Likewise there is a cube for $T$.

## Local computation

Put $V=S\cup T$, $I=S\cap T$, and let $R$ be the remaining $r=q-6+k$ points. Project the family onto $R$ to obtain a union-closed family $\mathcal P$ containing $\varnothing$. For each $K\in\mathcal P$ set
```math
H_K=\{A\subseteq V:K\cup A\in\mathcal F\},\qquad w_K=|H_K|.
```
Each such fiber is union-closed, contains $V$, and is closed under adjoining either $S$ or $T$. Call the index pure if $\varnothing\in H_K$, equivalently $K\in\mathcal F$. Say the fiber contains an $S$-cube if it contains every $J\cup A$ for $A\subseteq S$ and some fixed $J\subseteq V\setminus S$. Define a $T$-cube similarly.

Set
```math
D(H)=\sum_{A\in H}(a|A\cap I|+b|A\setminus I|-z),\qquad
g(H)=sD(H)+L(|H|-\ell),\qquad W=ak+b(6-2k).
```

| $k$ | $a$ | $b$ | $z$ | $W$ | $s$ | $L$ | $\ell$ | $d_0$ | $d_*$ | $G$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 41 | 25 | 69 | 141 | 5 | 72 | 6 | 47 | 69 | 1224 |
| 2 | 31 | 24 | 54 | 110 | 3 | 28 | 7 | 66 | 50 | 289 |

The local enumeration gives $D,g\ge0$ in all fibers, $D\ge d_*$ in impure fibers, and $D\ge d_0$ at the base $K=\varnothing$, where $S,T$ occur and singleton and pair traces are absent. The minima of $g$ for fibers exhibiting one or both cube types are as follows.

| $k$ | All labeled fibers | One type, pure | One type, impure | Both, pure | Both, impure |
|---|---:|---:|---:|---:|---:|
| 1 | 808154 | 432 | 1067 | 1224 | 1497 |
| 2 | 2216 | 84 | 340 | 289 | 423 |

The [checker](check_overlap.cpp) represents subsets by bit masks, with $S=7$ and $T=25$ or $11$. Start at the required top. Each recursive call tests the current family, then tries all possible next included masks in decreasing order below the last included mask. Add a mask only if all its unions with earlier masks and with $S,T$ are already present or equal to the new mask. Any strictly larger union has already been decided. This visits every allowed fiber exactly once, using at most five points. Run from this directory with assertions enabled.

```sh
g++ -std=c++17 -O2 check_overlap.cpp -o check_overlap
./check_overlap
```

## Counting the two cubes

The total of $D$ outside the base is at most $B=Wt-zm-d_0$ by summing frequencies. A maximal exterior point is one whose column in $\mathcal P$ is maximal under inclusion. All $r$ exterior columns remain distinct and nonzero, because restricting rows to $R$ preserves every distinction between these points.

For each $i\in R$ let $Q_i$ be the union of all projected rows omitting $i$. It belongs to $\mathcal P$ because the empty projection occurs. A point $j$ is absent from $Q_i$ exactly when its column is contained in that of $i$. Thus the $Q_i$ and the top $R$ are $r+1$ distinct rows. Each maximal exterior point occurs in all except its own omission row.

Suppose first $`B\lt rd_*`$. Each maximal exterior point occurs in a pure index, since otherwise its $`r`$ designated rows cost at least $`rd_*`$. The union $C$ of all pure indices is itself pure and contains every maximal exterior point. Unite all rows of each of the two cubes found above with $C\in\mathcal F$. The resulting cube indices contain $C$, so either index that is pure must equal $C$. Both indices are nonempty. If they coincide, that fiber has both types. Otherwise at least one is impure. The table shows in both cases that the distinct witness fibers contribute at least $G$ to the sum of $g$.

Fix a maximal exterior point $y$. Its indices include both witnesses. Summing $sD(H_K)+Lw_K=L\ell+g(H_K)$ over $K$ containing $y$ gives
```math
sB+Lt\ \ge\ L\ell r+G.
```
Thus $777t\ge345m+432r+1459$ for $k=1$, or $358t\ge162m+196r+487$ for $k=2$. Substituting $2t\le m-1$ and $r=q-6+k$ gives the stated inequalities.

If $B\ge rd_*$, direct substitution gives $3m\ge235+138r$ for $k=1$, or $m\ge121+50r$ for $k=2$. Both imply the stated inequalities for $q\ge15$. Finally, at $q=15$ the two right sides are 12335 and 2822, exceeding $87\cdot141=12267$ and $17\cdot141=2397$ respectively.
