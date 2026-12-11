# An upper bound on the distance between rare columns

In any union-closed family of density $c>0$, take two distinct points, both occurring in strictly fewer than half the members. Let $h$ be the proportion of members containing exactly one of them. Then
$$
h<\frac{2}{1+\sqrt{1+8c}}.
$$
At density at least one third this bounds the Hamming distance between their incidence columns by less than $0.687m$, where $m$ is the number of members. The result requires no assumption about the frequencies of the other points. It complements the [lower bounds on each directed distance](columns.md).

Let $a,b,e,d$ denote the densities of the tail families in pair sections $00,01,10,11$, measured on the same $(n-2)$-cube. Put $s=a+b+e+d=4c$, $q=b+e$, and $w=|b-e|$. The two strict rarity inequalities give $a-d>w$.

Every cross-union of a member of section $01$ with a member of section $10$ belongs to section $11$. The four-functions theorem, applied to these two section indicators with the indicator of section $11$ for their unions and the constant one for their intersections, yields $be\le d$. Hence
$$
 q^2-w^2=4be\le4d<2(s-q-w).
$$
Because $0\le w\le1$, we obtain $q^2+2q<2s$. As $q=sh$, solving this quadratic proves the bound. In integer counts, if $D$ is the column distance and $M=2^{n-2}$, this is the strict cut $D^2<2M(m-D)$. [Ahlswede and Daykin, An inequality for the weights of two families of sets, their unions and intersections](https://www.math.uni-bielefeld.de/ahlswede/homepage/public/30.pdf)

In a counterexample of density at least $1/3$ the two equal-bit cells also have lower bounds. The [total deficit inequality](separation.md) gives $\sum_i(m-2d_i)<m/2$. Write $x=b+d$ and $y=e+d$. Then $x,y<s/2$ and $x+y>3s/4$. If $d\le1/3$, both $x,y>s/4>d$. At fixed sum the concave product $(x-d)(y-d)$ is smallest at an endpoint of the permitted interval, so
$$
 d\ge be=(x-d)(y-d)>(s/4-d)(s/2-d)\ge(1/3-d)(2/3-d).
$$
Solving the quadratic gives $d>1-\sqrt7/3$. This also holds for $d>1/3$. Rarity gives $a>d$. Thus each of the $00$ and $11$ sections contains more than $(1-\sqrt7/3)2^{n-2}$ rows. Together with the directed bound, all four patterns on every pair would occur more than $2^n/384$ times.

The checker verifies the section-product bound on every pair of every labelled union-closed family through dimension four and the distance bound whenever both points are strictly rare. [Checker](check_distance.py) · [Replay](distance.txt)
