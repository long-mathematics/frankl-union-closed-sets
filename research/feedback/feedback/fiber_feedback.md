# Local degree bounds, intersection moments, and entropy

The results below are transfer lemmas. They turn any certified bound on
family size under a degree cap into inequalities for every union-closed
fiber. They do not assert that the resulting hierarchy proves Frankl's
conjecture or gives a particular improvement before it is tested.

## A degree cap with an excess term

Fix an integer $c\ge1$ and a certified number $B(c)\ge2$ such that every
union-closed family with nonempty union and maximum degree at most $c$
has at most $B(c)$ members. For every finite union-closed family
$\mathcal G$, put $t=|\mathcal G|$ and
$d_i=|\{A\in\mathcal G:i\in A\}|$. Then
$$
t\le B(c)+\sum_i(d_i-c)_+. \tag{1}
$$

To prove this, whenever a point has degree greater than $c$, delete a
member minimal among those containing that point. Closure is preserved.
If the deleted member were the union of two retained proper subsets,
one of them would contain that point, contradicting minimality.
Every deletion decreases $\sum_i(d_i-c)_+$ by at least one, and no
degree increases. The nonempty top survives, since a point being reduced
has degree at least $c+1\ge2$. Thus at most the original excess is
deleted before the capped bound applies. Empty union causes no problem,
since there is at most one member and $B(c)\ge2$.

A previously certified capped bound therefore controls all families,
including families that have a few columns above the cap.

## An exact hierarchy of intersection inequalities

Choose $2\le r\le c+1$ and define
$$
q=\left\lfloor\frac{rc}{r-1}\right\rfloor,
\qquad
\kappa_{c,r}=\frac{\binom qr}{q-c}.
$$
For every nonnegative integer $d$,
$$
\kappa_{c,r}(d-c)_+\le\binom dr. \tag{2}
$$
Indeed, for $d>c$ set $a_d=\binom dr/(d-c)$. The ratio
$a_{d+1}/a_d$ is at most one exactly when
$(r-1)(d+1)\le rc$. Thus the minimum occurs at $q$. When
$rc/(r-1)$ is an integer, the preceding admissible integer also attains
it. The condition $r\le c+1$ ensures positive binomial coefficients
throughout the range $d>c$.

Combining (1) and (2) gives
$$
\boxed{\quad
\kappa_{c,r}\bigl(t-B(c)\bigr)
\le\sum_i\binom{d_i}{r}
=\sum_{\substack{\mathcal A\subseteq\mathcal G\\|\mathcal A|=r}}
\left|\bigcap_{A\in\mathcal A}A\right|.
\quad} \tag{3}
$$
The last equality counts a coordinate together with $r$ distinct rows
containing it. This is a linear inequality in the corresponding
intersection-count variables. Multiplying by $q-c$ clears the
rational denominator.

At $r=2$, $\kappa_{c,2}=2c-1$. There is also a short direct proof of
(2), since
$$
d(d-1)-(4c-2)(d-c)
=(d-(2c-1))(d-2c)\ge0
$$
for integer $d$. Thus
$$
(2c-1)(t-B(c))
\le\sum_i\binom{d_i}{2}.
\tag{4}
$$
For ordered pair variables that include the diagonal, the exact form is
$$
2(2c-1)(t-B(c))
\le\sum_{A,B\in\mathcal G}|A\cap B|
-\sum_{A\in\mathcal G}|A|. \tag{5}
$$
Subtracting the diagonal is essential. For example,
$\kappa_{5,3}=35/2$, giving
$35(t-B(5))\le2\sum_i\binom{d_i}{3}$.

Every improvement in $B(c)$ strengthens each of these inequalities.
For fixed $c,r$, reducing $B(c)$ by one increases their left side by
$\kappa_{c,r}$.

## Applying the inequalities to every fiber

Fix a coordinate set $S$. For each exterior pattern $R\subseteq U\setminus S$
that occurs in $\mathcal F$, define
$$
\mathcal G_R=\{A\cap S:A\in\mathcal F,\ A\setminus S=R\}.
$$
Each $\mathcal G_R$ is union-closed. Let $t_R=|\mathcal G_R|$,
$d_{R,i}=|\{T\in\mathcal G_R:i\in T\}|$, and let $z_S$ be the number
of occupied fibers. Summing (3) over the fibers gives
$$
\boxed{\quad
\kappa_{c,r}\bigl(m-B(c)z_S\bigr)
\le\sum_{R}\sum_{i\in S}\binom{d_{R,i}}r.
\quad} \tag{6}
$$
The right side counts $r$ distinct family members with identical exterior
patterns, weighted by the size of their common intersection inside $S$.
For $r=2$, it equals
$$
\sum_{\substack{A<B\text{ in }\mathcal F\\A\setminus S=B\setminus S}}
|A\cap B\cap S|.
$$
The order on rows is arbitrary and is only used to count each pair once.

When $S$ is a designated anchor, (6) is a constraint on pair profiles
relative to that anchor. If one averages over every anchor in the
unknown family, an anchor and two partners are involved, so the natural
encoding uses three-row profiles. The distinction determines the size
of the resulting model.

The number $z_S$ also equals the number of distinct members of the
projection onto $U\setminus S$. Thus any upper bound on this projection
size strengthens (6), while repeated fibers affect the conditional
entropy through the same populations $t_R$.

## The exact entropy accounting

Let $X,X'$ be independent uniform members of $\mathcal F$, and put
$R=X\setminus S$, $T=X'\setminus S$, $W=R\cup T$ and $Z=X\cup X'$.
For every occupied fiber, let $Y_R$ be uniform on $\mathcal G_R$.
Then $\Pr(R)=t_R/m$ and
$$
H(X\cap S\mid X\setminus S)
=\frac1m\sum_Rt_R\log t_R. \tag{7}
$$
The full decomposition for the union is
$$
\begin{aligned}
H(Z)={}&H(W)
+\sum_{R,T}\frac{t_Rt_T}{m^2}H(Y_R\cup Y_T)\\
&+I\bigl(Z\cap S;(R,T)\mid W\bigr).
\end{aligned} \tag{8}
$$
Here the two samples in $Y_R\cup Y_T$ are independent, including when
$R=T$. The last term is nonnegative. Equation (8) follows by expanding
$H(Z\cap S\mid W)$ and then conditioning additionally on the two parent
exterior patterns.

Consequently, if $L_{R,T}$ is any valid lower bound for the entropy of
that conditional union, then
$$
\sum_{R,T}t_Rt_T L_{R,T}
\le m^2\bigl(\log m-H(W)\bigr). \tag{9}
$$
This is an exact way for global entropy to restrict local profiles.
For instance, if a specified class of local profiles raises a known
lower bound by at least $\eta>0$, (9) bounds the total pair weight of
that class by the remaining entropy budget divided by $\eta$.
In a finite profile model those weights are count variables.

Conversely, the local moment inequalities (6) can remove distributions
of conditional degrees that would otherwise satisfy the entropy model.
The same fiber populations and intersection moments must satisfy both
sets of inequalities. A stronger resulting cap bound can then be fed
back through (1)–(6).

## Implementing the feedback

A practical next model can reserve one small anchor and count both input
rows by their traces inside the anchor and by whether their exterior
patterns coincide. It should impose (6) for several previously certified
caps, retain the exact diagonal subtraction in (5), and use (7)–(9) with
the same populations. Higher values of $r$ can be added only where the
pair model leaves an identifiable feasible configuration.

There are several important limits to this transfer.

- A fixed-exterior fiber of the full union-closed family is union-closed.
  A fiber of an arbitrary residual subfamily may fail this condition.
  Removed marked members must be restored in the local count or closure
  must be established separately.
- Minimum-counterexample edge floors do not automatically hold in a
  conditional fiber. Use actual local edge counts, or prove a local
  normalization theorem before using those floors.
- The expression $\sum_i(d_i-c)_+$ requires its actual value. Introducing
  only lower bounds on auxiliary excess variables would allow them to
  become arbitrarily large and would give no valid restriction.
  Equations (3)–(6) avoid this problem.
- Different entropy lower bounds on the same union law may be imposed
  simultaneously or averaged. Their improvements cannot be added
  without a proof that the contributions are separate.
- The moment counts in (3) use distinct rows, whereas entropy sampling
  uses replacement. Repeated-row terms must be accounted for exactly.

The transfer lemmas and the entropy identities are proved above. Their
integration into the existing rank model remains a research direction.
No stronger numerical cap or universal family-size bound is claimed
from this additional hierarchy yet.
