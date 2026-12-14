# Ordering coordinates after introducing labels

[Local comparison](README.md) · [Shifted means](shift.md) · [Projection argument](../ordered/projection.md) · [Label transfer](labels.md) · [Rational check](ordered.py) · [Output](ordered.txt)

**Computer-assisted research draft for independent review, 13 December 2026.** Every finite union-closed family of distinct finite sets with nonempty union has maximum uniform point frequency
$$
                  p>\frac{2609805312}{6494999995}>0.40181760030 .
$$
This gains about $1.1412\cdot10^{-7}$ on the [shifted bound](shift.md). The same improvement applies to the labelled inequality there for draws of uniform families. The added ingredient is a projection estimate for a common order chosen using conditional entropy averaged across labels.

## 1. One order across all labels

Let $J$ be the initial label and suppose that, given each label, $X$ is uniform on a nonempty union-closed family. Use the same order for every label. At each step choose a remaining coordinate of largest $H(X_i\mid J,X_{<i})$, averaging before choosing. Break ties deterministically. Let $x_i$ be the omission probability given the label and prefix and $e_i=\mathbb E h(x_i)$, with natural logarithms. The $e_i$ are nonincreasing.

For any consecutive stretch from $t$ through $u$ and $0<\rho<1$,
$$
        \sum_{i=t}^u(\mathbb E g_\rho(x_i)+e_i-e_t)
                 \le\rho\sum_{i>u}e_i,                              \tag{1}
$$
where $g_\rho$ is [the projection function](../ordered/projection.md). To see this, condition on both $J$ and $X_{<t}$. For each value, the family of completions is union-closed and uniform. Its projection to the stretch has log size at most the entropy of the full completion. Thus the average excess of this log size over the projected entropy is at most $\sum_{i>u} e_i$. Apply equation (2) of the projection argument conditionally, with $P_i=\mathbb E[1-x_i\mid J,X_{<t}]$. As there, convexity of the cost function $J_{\rm cost}-(1-\rho)^{-1}h$ gives
$$
 \mathbb E J_{\rm cost}(P_i)
 \le\mathbb E J_{\rm cost}(1-x_i)+(1-\rho)^{-1}(e_t-e_i),
$$
since $\mathbb E h(P_i)\le e_t$ by the common greedy choice. Substitution gives (1). No claim about greedy choice inside each label is required.

Put $l=0.620$, $r=0.625$, $\rho=1/16$ and $w=0.00000270$. For a piecewise linear lower bound $\phi\le g_\rho/\rho$ define
$$
 B_i=\begin{cases}
  0&e_i\ge r,\\
  w[(r-e_i)/\rho-\mathbb E\phi(x_i)]&l\le e_i<r,\\
  w e_i&e_i<l .
 \end{cases}
$$
Equation (1) on the middle stretch gives $\sum_i B_i\ge0$. This also holds when that stretch is empty.

## 2. Repricing the same table

Use the [same pointwise comparisons](shift.md) centred at $q_0=0.598196$ with actual pooled omission mean $q=0.59818240$ at every coordinate, and $\epsilon=10^{-9}$. For the local score and constants from [the base proof](README.md) the tests give
$$
             S_0+sS_1+t_{\!*} S_*\ge (D+\epsilon)e_i+B_i .
$$
Here $s=0.016$, $t_{\!*}=0.035$, $D=1.8636$ and $C=1.299$. At ties take the plane starting at the shared endpoint, with the last plane closed on the right. Use a consistent signal choice before sampling as in the base proof.

For $e_i\le0.366$ test the old inequalities with $\epsilon+w$ in place of $\epsilon$. On each higher plane, retain the polynomial $P(e)$, the correction $f_e$, the lower entropy interpolation $h_-$ and the affine support operator $M$ of [the shifted check](shift.md#2-recomputing-the-expected-polynomials). Use $u=0.0000457,0.0000441,0.000003$ on the planes starting at $0.615,0.620,0.625$, respectively, and zero elsewhere. At each endpoint check
$$
 P(e)+M(f_e+u h_-+\mathbf1_{\rm middle}w\phi)-u e
     \ge (D+\epsilon)e+
     \begin{cases}
        we&\text{plane below the stretch},\\
        w(r-e)/\rho&\text{middle plane},\\
        0&\text{plane above the stretch}.
     \end{cases}
$$
Use the formula of the plane being tested even at a boundary. Since $u$ is fixed on each plane, interpolation of the affine minorants and concavity of $P$ again suffice.

For the middle plane put $d=0.94$ and
$$
          V(x)=\sum_{j=2,4,\ldots,10}
                   \frac{(2x-1)_+^j}{j(j-1)} .
$$
Up to $d\le2^{-\rho}$ this convex function is at most $g_\rho/\rho$ by the series for $\ln2-h(x)$ above half. On each mesh cell up to $d$ use its tangent at the midpoint. Beyond $d$ use the line from $(d,V(d))$ to $(1,0)$. This lies below the increasing part through $2^{-\rho}$ and then below the concave part by the endpoints. The checker assigns each knot the minimum of $V$ and the incident line values. Linear interpolation therefore gives a valid $\phi$ throughout.

## 3. From conditional scores to counts

The [two-copy mask](labels.md#2-equalization-and-empty-labels) belongs to the label. At fixed mask at least one copy of each bit is unchanged, so the map is injective. It preserves unions, hence the conditional uniformity and closure required for (1). The empty and absorbing labels have these properties too. The order is fixed in advance for the entire experiment and depends only on the labelled input law. Thus the conditional entropy argument of [the label transfer](labels.md) applies unchanged after summing and using $\sum_i B_i\ge0$.

In particular for one uniform family with at least two members the labelled comparison gives $p>(1-q)C/(C-\epsilon)$, with strictness from the excess mass of the top row in an independent union. This is the displayed fraction. A singleton with nonempty union has $p=1$.

For verification first run the [base replay](README.md#3-replay) including its §3 integer tests. Then run the two Python scripts in this directory.

~~~sh
set -eu
tmp=$(mktemp -d)
python3 -IB shift.py > "$tmp/shift"
diff -u shifted.txt "$tmp/shift"
python3 -IB ordered.py > "$tmp/ordered"
diff -u ordered.txt "$tmp/ordered"
~~~

The base integer run checks the original centre. The second Python comparison checks the changed expectations with rational arithmetic, including 100 lower and 68 higher endpoints. Its smallest high surplus per unit after the charges is at least $9598\cdot10^{-12}$. The computation does not independently establish the underlying entropy arguments.
