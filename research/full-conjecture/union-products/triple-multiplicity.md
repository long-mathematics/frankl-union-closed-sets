# Counting all rows on a triple of blocks

Research draft for independent review · 11 December 2026 · [Eight blocks](eight-blocks.md) · [Replay](multiplicity_checks.txt)

The square count in the [eight-block proof](eight-blocks.md#2-extra-rows-forced-by-a-transversal-triple) has a version for **every** triple support, including those with disjoint partners. It works for any number of blocks.

Let $F$ be a finite union-closed family containing the empty row, partition its ground into $b$ blocks and require every nonempty row to meet at least three blocks. Write $m=|F|$. We may use the [support-preserving compression](eight-blocks.md#1-a-normal-form-preserving-the-support-counts), so every occupied block may be filled independently. For a triple $S$ of blocks let $t=m_S>0$ count rows whose support is exactly $S$. Suppose only that the three blocks in $S$ each meet strictly fewer than half the rows. Write $d$ for the number of rows missing $S$ entirely, including the empty row. We obtain
$$
 \boxed{m\ge 4t^2+6t^{4/3}+2t+1.} \tag{1}
$$

After compression, **if $t\ge2$ or $d\le t^2$**, at least $t^2$ rows have partial blocks exactly $S$ and at least two full blocks outside $S$. Thus the square count holds whenever a triple is repeated, even if it has arbitrarily many disjoint partners.

These counts can be summed across triples, since the partial blocks identify the triple. For example if $\mathcal T$ lists the triple supports with the stated frequency bounds, then even **before compression**
$$
 \#\{\text{rows meeting at least five blocks}\}
 \ \ge\ \sum_{S\in\mathcal T}
 \ m_S^2\,\mathbf1_{\{m_S\ge2\ \mathrm{or}\ d_S=1\}}.
 \tag{2}
$$
Here $d_S$ counts the disjoint rows for $S$. The total on the left is unchanged under compression. In a putative counterexample partitioned by maximal incidence columns, all the hypotheses hold after adjoining the empty row. In particular (1)–(2) are filters on support multiplicities alone.

## 1. Trace counts

Work after compression. Number the blocks of $S$ locally by $1,2,3$. Write $Z$ for the number of rows meeting all three. For $\{i,j,k\}=S$, let $A_i$ be the rows meeting $S$ only in $i$ and $C_i$ those meeting it exactly in $j,k$. Write $u_i=|A_i|$, $v_i=|C_i|$. The two degree caps at $j,k$ give
$$
 d+u_i\ge Z+v_i+1. \tag{3}
$$
We have $Z\ge td$ by joining rows of support $S$ to rows disjoint from $S$. In particular $u_i>0$.

Define the following positive counts.

* $e_i$ counts exterior traces of $A_i$, outside all three blocks of $S$.
* $f_i$ counts the different contents in block $i$ among $A_i$. One is full, so $a_i=f_i-1$ are partial.
* $b_i$ counts the joint traces on $j,k$ among the $t$ rows of support $S$.

Each exterior trace of $A_i$ gives at least $b_i$ rows counted by $Z$ by joining to those $t$ rows. An exterior trace of a disjoint row gives $t$ such rows. Allowing all possible overlap yields
$$
 Z\ge b_i e_i+(t-b_i)d,\qquad u_i\le f_i e_i . \tag{4}
$$
Using just $Z\ge b_i e_i$ and $d\le Z/t$ in (3) gives
$$
 f_i e_i>(1-1/t)Z\ge (b_i-b_i/t)e_i\ge(b_i-1)e_i.
$$
Thus $f_i\ge b_i$. If $b_i<t$, (3)–(4) give the strict improvement $f_i\ge b_i+1$.

Choose a row of $A_i$ for each of its $f_i$ contents and fill its occupied exterior blocks. As each support has size at least three, these rows have at least two exterior blocks. Uniting choices for $j,k$ gives $v_i\ge f_j f_k$. Uniting choices for all three gives $\prod_i f_i$ distinct rows counted by $Z$, each with at least two full exterior blocks. Among these $\prod_i a_i$ have partial blocks precisely $S$. The three-projection count in the [transversal proof](eight-blocks.md#2-extra-rows-forced-by-a-transversal-triple) gives
$$
 \prod_i f_i\ge\prod_i b_i\ge t^2,\qquad Z\ge t+\prod_i f_i\ge t+t^2. \tag{5}
$$
The $t$ original rows have empty exterior.

## 2. The total size

The eight traces on $S$ give, by (3),
$$
 m=d+Z+\sum_i(u_i+v_i)\ \ge\ 4Z-2d+2\sum_i v_i+3.
$$
By arithmetic-geometric mean $\sum_i v_i\ge3(\prod_i f_i)^{2/3}\ge3t^{4/3}$. Use $d\le Z/t$ and (5) to obtain (1).

## 3. Distinct partial blocks and the exceptional case

If every $f_i>b_i$ then $\prod_i a_i\ge t^2$. Otherwise choose an index with $f_i=b_i$. By (4) and the strict improvement following it, $b_i=t$. All the original $t$ rows are full on $i$, since a partial value could be filled while keeping the joint trace on $j,k$ fixed, contradicting injectivity there.

The $t e_i$ rows obtained from $A_i$ by adjoining the original rows are therefore full on $i$. The construction in Section 1 also gives $(t-1)f_j f_k$ rows in $Z$ partial on $i$. Thus
$$
 Z\ge t e_i+(t-1) f_j f_k.
$$
Inserting this in (3) with $u_i\le t e_i$ and $v_i\ge f_j f_k$ gives
$$
 \boxed{d\ge t f_j f_k+1\ge t^2+1.} \tag{6}
$$
The last step uses (5) and $f_i=t$. This proves the count for $d\le t^2$.

## 4. One equality

Assume $t\ge2$ and $f_i=b_i=t$. Group rows by their exact exterior $L$ outside $S$, and write $u_i(L),v_i(L),Z(L)$ for the contributions of this exterior. Within each exterior we have
$$
 v_i(L)\ge u_j(L)u_k(L),\qquad
 u_j(L)>0\ \Longrightarrow\ Z(L)\ge b_j. \tag{7}
$$
The first inequality joins rows whose traces on $S$ are supported in disjoint blocks. The second adjoins the $t$ original rows to a single row counted by $u_j(L)$.

Put $M=\max(f_j/b_j,f_k/b_k)\ge1$. Where $u_i(L)>0$, (7) gives $v_j(L)+v_k(L)\ge u_j(L)+u_k(L)$. At every other exterior,
$$
 u_j(L)+u_k(L)\le M Z(L)+v_i(L),
$$
since the larger term is at most $M Z(L)$ and the smaller is bounded by the product. On the $e_i$ exteriors with $u_i(L)>0$ we have $Z(L)\ge t$. By (3),
$$
 Z-t e_i+v_i\le d-1.
$$
Thus summing over the two types of exterior gives
$$
 2(t-1)d+2\le 2(Z-d+1)\le u_j+u_k-v_j-v_k
 \le M(Z-t e_i+v_i)\le M(d-1).
$$
In particular $M>2(t-1)$. Say $f_j/b_j=M$, giving $a_j\ge2(t-1)b_j$.

If $f_k>b_k$, then $a_k\ge b_k$ and
$$
 a_i a_j a_k\ge 2(t-1)^2 b_j b_k\ge 2(t-1)^2t\ge t^2,
$$
since $b_i=t$ and $\prod b_i\ge t^2$. This covers exactly one equality. Three equalities are impossible when $t\ge2$ by the strict bound on $M$.

## 5. Two equalities

It remains to treat $f_i=b_i=f_k=b_k=t$. We show $f_j>t^2$. Let $U$ consist of the exterior traces occurring among the disjoint rows or in $A_i$ or $A_k$. Put $w=|U|\ge d$. On each of these exteriors $Z(L)\ge t$. Set
$$
 R=Z-tw\ge0,\quad
 \delta_i=tw-u_i,\quad \delta_k=tw-u_k .
$$
Both deficits are nonnegative since each exterior admits at most $t$ choices in each of $A_i,A_k$. By (3),
$$
 \delta_i+v_i+\delta_k+v_k\le 2(d-1-R). \tag{8}
$$

Suppose $f_j\le t^2$. For $L\in U$ write $x=u_i(L)$ and $y=u_k(L)$. Then
$$
 u_j(L)-v_j(L)\le
 v_i(L)+v_k(L)-t^2+t((t-x)+(t-y)).
$$
When $x=y=0$ use $u_j(L)\le t^2$. Otherwise (7) gives $u_j(L)\le v_i(L)+v_k(L)$ and $v_j(L)\ge xy\ge t^2-t((t-x)+(t-y))$. Outside $U$ the sum of $u_j(L)$ is at most $t^2R$, since each exterior with positive $u_j(L)$ contributes at least one to $Z$.

Sum and apply (8). We obtain
$$
\begin{aligned}
 u_j-v_j
 &\le t^2 R-t^2 w+v_i+v_k+t(\delta_i+\delta_k)\\
 &\le t^2(R-d)+2t(d-1-R)
 = t(t-2)(R-d)-2t <0,
\end{aligned}
$$
since $R\le d-1$. This contradicts (3), which gives $u_j-v_j\ge Z-d+1>0$. Therefore $a_j\ge t^2$, so $a_i a_j a_k\ge(t-1)^2t^2\ge t^2$. This proves (2) in all cases.

## 6. Checks and limits

The [integer tests](check_multiplicity.py) exercise the inequalities on families with all three designated blocks deficient, including cases with disjoint rows and both one and two equalities $f_i=b_i$. In two examples with $t=1$ and $d>1$ there is no output at all with the three partial blocks. In fact the first block is always full when occupied in those examples. This explains the exception in (2) under these local hypotheses. Other blocks may be abundant. Run `python3 -IB check_multiplicity.py | diff -u multiplicity_checks.txt -` with Python 3.10 or later.

The [larger product estimate](nine-triples.md) strengthens these counts for use in the [nine-block theorem](nine-general.md). The unrestricted conjecture remains open. This AI-assisted proof and software need independent review.
