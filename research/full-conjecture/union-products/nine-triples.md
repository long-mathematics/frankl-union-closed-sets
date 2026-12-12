# Larger rows from a repeated triple

Research draft for independent review · 11 December 2026 · [Nine-block theorem](nine-general.md) · [Original square count](triple-multiplicity.md)

Use the hypotheses and notation of the [triple multiplicity theorem](triple-multiplicity.md). In particular every nonempty row meets at least three blocks, filling is permitted and the three blocks of $S$ are each deficient. Write $t\ge2$ for the multiplicity of this triple as an exact support. Put
$$
 H_S=\prod_{i\in S}(f_i-1),
$$
where $f_i$ counts the possible contents of $i$ among rows meeting $S$ just in $i$. The construction in the [original proof](triple-multiplicity.md#1-trace-counts) gives at least $H_S$ **distinct classes** with partial blocks exactly $S$ and a row having at least two full exterior blocks. Indeed we can recover the three chosen partial contents. We prove
$$
 \boxed{H_S\ \ge\ 3(t-1)+30(t-6)_++30(t-8)_+,} \tag{1}
$$
where $x_+=\max(x,0)$. This statement allows any number of blocks.

## 1. A larger product

We will use $H_S\ge t^2$ for $2\le t\le5$, $H_S\ge2t^2$ for $6\le t\le9$, and $H_S\ge5t^2/2$ for $t\ge10$. The first is the [square count](triple-multiplicity.md#4-one-equality), including its two-equality case. For the rest assume $t\ge6$.

Let $b_i$ be the projection size on the other two blocks among the $t$ rows of support $S$. Then $f_i\ge b_i$ and $\prod b_i\ge t^2$. If some $f_i=b_i$, the [one-equality](triple-multiplicity.md#4-one-equality) and [two-equality](triple-multiplicity.md#5-two-equalities) estimates give respectively
$$
 H_S\ge 2(t-1)^2t,\qquad H_S\ge(t-1)^2t^2 .
$$
Both suffice. Assume henceforth that $f_i>b_i$ at all three indices.

Use $u_i$ for the number of rows meeting $S$ just in $i$, $v_i$ for those meeting $S$ in the other two blocks, $Z$ for those meeting all three and $d$ for those missing all three. By the degree caps and disjoint unions,
$$
 u_i-v_i\ge Z-d+1,\qquad Z\ge td .
$$
Group rows by exterior $L$ outside $S$, writing $u_i(L),v_i(L),Z(L)$ for the local counts. Within an exterior $v_i(L)\ge u_j(L)u_k(L)$ for the other indices $j,k$. Moreover $u_i(L)>0$ implies $Z(L)\ge b_i$. These are the counts in [Section 4 of the square proof](triple-multiplicity.md#4-one-equality).

For nonnegative integers $x,y,z$ the sum $x+y+z-xy-yz-zx$ is at most their maximum. For example if $x$ is a positive maximum then $xy+xz\ge y+z$. Consequently
$$
 \sum_i\big(u_i(L)-v_i(L)\big)
 \le \max_i u_i(L)
 \le Z(L)\max_i(f_i/b_i).
$$
Summing and using $Z>0$ gives an index $i$ with
$$
 f_i/b_i>3(1-1/t).
$$
Thus $f_i-1\ge\lfloor3(1-1/t)b_i\rfloor\ge 2b_i$. This gives $H_S\ge2t^2$.

## 2. A projection of size one

For $t\ge10$ and $b_i\ge2$ the preceding floor is at least $5b_i/2$. Indeed $\lfloor2.7b_i\rfloor$ suffices, by direct substitution at $2,3,4$ and losing at most one thereafter. Hence it remains only to treat $b_i=1$ with $f_i=3$, since $f_i\ge4$ already suffices.

The other projection counts are $b_j=b_k=t$ since the $t$ rows differ only at $i$. Let $Z_1$ count the rows in $Z$ whose exterior $L$ has $u_i(L)>0$. We have $3Z_1\ge u_i\ge Z-d+1>9Z/10$, since each such exterior permits at most three values at $i$. On these exteriors
$$
 u_j(L)+u_k(L)\le v_j(L)+v_k(L)
$$
by the pair products. Elsewhere the same left side is at most $(f_j+f_k)Z(L)/t$ by the projection counts. Therefore
$$
 \frac95 Z < 2(Z-d+1) \le u_j+u_k-v_j-v_k
 \le (f_j+f_k)(Z-Z_1)/t .
$$
It follows that $(f_j+f_k)/t>18/7$. The two numbers $(f_j-1)/t,(f_k-1)/t$ are each at least one. Their sum exceeds $18/7-1/5$, so their product is greater than $18/7-1/5-1>5/4$. As $f_i-1=2$, this proves $H_S\ge5t^2/2$ in the remaining case.

## 3. The required amounts

For $t=2,\ldots,9$ the right side of (1) is respectively
$$
 3,\ 6,\ 9,\ 12,\ 15,\ 48,\ 81,\ 144.
$$
These satisfy the bounds of Section 1. For $t\ge10$ the right side equals $63t-423$. The quadratic $5t^2-126t+846$ has negative discriminant and positive leading coefficient. This proves (1). The [exact tests](check_nine_general.py) include the numerical comparisons and local exterior inequalities.
