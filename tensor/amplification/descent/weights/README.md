# A common weighting for subfamilies and row laws at any frequency bound

[Arbitrary row laws](masks/) · [A bound for balanced separators](separators.md) · [Strict descent](../) · [Product rates](../../../../research/full-conjecture/union-products/product-rates.md) · [Overlaps](../../../../research/full-conjecture/union-products/upper/overlap.md) · [Arithmetic checks](check.py) · [Output](checked.txt) · [Research log](../../../../research/ongoing.md)

**Research draft for independent review, 13 December 2026.** Let $c$ denote the infimum of maximum frequencies over finite union-closed families of distinct sets with nonempty union. Let $0<d\le c$. In particular one can use $d=0.40168055558$ from the [ordered resampling calculation](../../../../research/frequency/resampling/mixture/ordered/), subject to review of that calculation. All logarithms are natural.

For any one finite union-closed family $F$ on its nonempty union $V$, there is a probability vector $w$ on $V$ such that **every probability law on $F$ increasing under inclusion** gives
$$
                  p_w(X):=\sum_i w_i\Pr(i\in X)\ \ge\ d .
$$
This includes uniform counting on every nonempty upper subfamily of $F$. These are the subfamilies containing every superset in $F$ of each of their members. In fact there is a positive correction depending on how the probabilities are distributed. At most one sorted probability list can be tight for this weighting. Section 3 treats even laws increasing only on a union-closed support inside $F$, with a correction of either sign.

The proof applies the same frequency bound to many families simultaneously. The [previous half-frequency formulation](../../../../research/full-conjecture/union-products/upper/) assumed Frankl in this direction, and treated uniform counting on upper sets. Taking $X$ uniform on $F$ shows that proving the common weighting assertion for all $F$ at a new value of $d$ would prove that universal bound. No increase of the unrestricted constant is claimed here.

## 1. A comparison for independent labels

Draw a label independently from a common finite law. For each label $j$ use a nonempty union-closed family $A_j$ on a common ground. Put
$$
 a_j=\ln|A_j|,\quad L=\mathbb E a_j>0,\qquad
 P=\max_i\mathbb E p_i(A_j)
$$
with uniform frequencies inside each family. Suppose a number $G$ bounds the mean log size of the union product of $s$ independent draws for **every** $s\ge2$. Then
$$
 \boxed{\qquad P\ \ge\ d+
       \min_{\lambda\in[d,1-d]}\lambda(1-G/L).\qquad}              \tag{1}
$$
The interval is nonempty because a power set realizes half.

* If $G<L$, the [descent lemma](../#1-turning-a-gap-for-independent-draws-into-a-finite-family) with gap $L-G$ gives $P\ge d(2-G/L)$ by mixing with the empty-only family.
* If $G\ge L$, keep the original draw with probability $r<L/G$, $r>0$, and otherwise take the one-row family consisting of the whole ground. This row absorbs every union. The new mean log size is $rL$ and every multiple draw has mean log size at most $r^2G<rL$. The same lemma with no further dilution yields $d\le 1-r+rP$. Let $r$ increase to $L/G$ to obtain $P\ge 1-(1-d)G/L$.

One may use (1) with all the log sizes divided by the same positive number. If taking limits, it suffices to have bounds uniform in $s$. For a fixed list of labels the product depends only on the subset of labels that occur, by union closure.

## 2. An upper bound that distinguishes probability lists

Call a probability law $\mu$ on $F$ admissible if its positive support $A$ is union-closed and $\mu$ is weakly increasing under inclusion within $A$. For example $A$ may be any nonempty union-closed subfamily with uniform counting, including a singleton. Put $a_\mu=H(\mu)$.

Let $v_\mu$ maximize entropy among laws on $F$ obtainable by moving mass of $\mu$ upward under inclusion. Write $C_\mu=H(v_\mu)$, so $a_\mu\le C_\mu\le H_0:=\ln |F|$. A joint law with source $X$ and destination $Z$ is allowed if $X\subseteq Z$ almost surely. The feasible set of laws is convex and compact and the entropy maximizer is unique.

**Level sets.** The probabilities $v_\mu(x)$ increase weakly under inclusion throughout $F$. Indeed, moving a small mass from a larger value to a smaller one above it would increase entropy. Also, in a maximizing transport the source and destination have equal $v_\mu$ values almost surely. If the destination had a larger value, returning part of the mass would improve entropy. This argument also works at zero. Thus on $U_t=\{x:v_\mu(x)>t\}$ we have $v_\mu(U_t)=\mu(U_t)$. If $\mu$ itself is increasing on all of $F$, then $v_\mu=\mu$ by the cross entropy inequality on its upper support. Define
$$
 M_v(t)=\sum_x\min(v(x),t),\qquad 0<t\le1 .
$$
Any law $z$ obtained by moving $\mu$ upward obeys
$$
 1-M_z(t)\ge z(U_t)-t|U_t|
 \ge\mu(U_t)-t|U_t|=1-M_{v_\mu}(t).                                \tag{2}
$$
Equivalently the destination probabilities majorize those of $v_\mu$. These minimum sums are another way to describe the Lorenz curve of a finite probability list.

**An inner product.** On $(0,1]\times[0,\infty)$ with measure $dt\,du/t$ let $e_\mu$ be the indicator of $0\le u<M_{v_\mu}(t)-t$. Then
$$
 \|e_\mu\|^2=C_\mu,\quad
 K(\mu,\nu)=\langle e_\mu,e_\nu\rangle
 =\int_0^1\frac{\min(M_{v_\mu}(t),M_{v_\nu}(t))-t}{t}\,dt .
$$
Indeed $\int_0^1\min(x,t)\,dt/t=x-x\ln x$, including zero by continuity. By (2), **any** law obtainable upward from both inputs has entropy at most $K(\mu,\nu)$. If $e_0$ denotes the vector of the uniform law on $F$, every $e_\mu$ is supported within $e_0$, since $M_v(t)\le\min(1,|F|t)$.

In fact $K$ is the entropy of the least common upper bound of the two sorted probability lists in the majorization order. To see this, the pointwise minimum of the two $M$ functions is increasing, piecewise linear and concave, with integer slopes from zero through $|F|$. Extend it constantly beyond one. A downward jump of the slope by $k$ at $t>0$ gives $k$ entries equal to $t$. Pad with zeros for missing initial slope. These entries sum to one since the function ends at one, and their $M$ function is the minimum. For completeness, if $s_k(v)$ sums the $k$ largest entries, then
$$
 1-M_v(t)=\max_k(s_k(v)-kt),\qquad s_k(v)=\min_{0\le t\le1}(1-M_v(t)+kt).
$$
These follow by cutting the list at value $t$, or cutting between its $k$th and next entries. Thus pointwise smaller $M$ is precisely larger in majorization.

For example the lists $(1/4,1/4,1/4,1/4,0)$ and $(1/2,1/8,1/8,1/8,1/8)$ on a five-row chain in reverse inclusion order both have entropy $\ln4$. Their least common upper bound is $(1/2,1/6,1/6,1/6,0)$, so $K=\tfrac12\ln12<\ln4$. On a chain the bound is attained by a common upward destination because its first $k$ entries have at least the mass of each input on the first $k$ rows. A common uniform random quantile gives the transports.

For any finite mixture of admissible laws take independent labels $\mu,\nu$ from it. Set $P=\max_i\mathbb E p_i(\mu)$ and $L=\mathbb E a_\mu>0$. Then (1) holds with
$$
       G=\mathbb E K(\mu,\nu)=\|\mathbb E e_\mu\|^2.                 \tag{3}
$$
In fact one can use the expected maximum entropy of a law on $F$ obtainable upward from both inputs for $G$. The inner product bound makes the optimization in §3 convex.

To justify this application, for each label take a type approaching $\mu$ on $N$ copies and all words above that type inside $A^N$. By the [product rate construction, §§2.1 and 3](../../../../research/full-conjecture/union-products/product-rates.md#21-achieving-the-rate), these are union-closed families with normalized log sizes tending to $a_\mu$ and uniform frequencies at every copy of $i$ tending to $p_i(\mu)$. Every word in a product with at least two factors lies coordinatewise above witnesses of both of the first two types. The empirical law of the output is therefore obtainable upward from both types. By compactness and continuity every limiting law is obtainable upward from both limiting inputs. The number of types is at most $(N+1)^{|F|}$ and a type of entropy $H$ contains at most $\exp(NH)$ words. This gives the required normalized upper bound $K(\mu,\nu)+o(1)$, uniformly over further factors, even when the first two labels coincide. Apply (1) and pass to the limit.

**Erasing points.** In (1) and (3) we may take the maximum over $V\setminus S$ if each label has a fixed trace on $S$. Different labels need not fix the same trace. The type families and their products have fixed traces determined by the contributing labels, so erasing all copies of $S$ preserves each count. The positive mean entropy ensures there is a remaining point.

## 3. One vector of point weights

There are $w_i\ge0$ with $\sum_i w_i=1$, a number $\lambda\in[d,1-d]$ and a single square-integrable function $h$ such that **simultaneously for every admissible law**
$$
 \boxed{\quad p_w(\mu)\ \ge\
       d+\lambda\big(1-2\langle h,e_\mu\rangle+a_\mu\|h\|^2\big).\quad}       \tag{4}
$$
For laws increasing on all of $F$ with positive entropy the term in parentheses is
$$
                   a_\mu\|h-e_\mu/a_\mu\|^2 .                        \tag{5}
$$
If the entropy is zero and the law is increasing on $F$, it is the point mass at the top and the term is one. When $|F|=1$ take $h=0$. For laws with positive entropy, equality at $p_w=d$ in (5) forces $e_\mu/a_\mu=h$. Two such laws would have identical entropies and identical $M$ functions, by continuity. The slopes of $M$ recover the sorted probability list. More quantitatively, any two laws increasing on $F$ with $a_\mu+a_\nu>0$ satisfy
$$
 p_w(\mu)+p_w(\nu)\ge 2d+
 \frac{d}{a_\mu+a_\nu}
       \int_0^1 |M_\mu(t)-M_\nu(t)|\,\frac{dt}{t}.                  \tag{6}
$$
Minimize the sum of the two parentheses in (4) over $h$ and use $\|e_\mu-e_\nu\|^2$ for the integral. For two uniform upper families of different sizes the integral is just the absolute log size difference.

**Proof of (4).** First take a finite list of laws indexed by $j$, with $a_j>0$. We can also include finite *mixtures* as single entries, using the means of $a_j,e_j,p_i(j)$, since drawing the component independently in each entry gives exactly (3). For $y_j\ge0$ with $\sum_j a_jy_j=1$, apply (1) with label probabilities proportional to $y_j$. Set
$$
 B_{ijr}=r(p_i(j)-d)-1,\qquad r\in\{1/d,1/(1-d)\}.
$$
After multiplying by the total mass this says
$$
 T(y)=\left\|\sum_j y_j e_j\right\|^2+
           \max_{i,r}\sum_j B_{ijr}y_j \ \ge\ 0.                    \tag{7}
$$
Indeed the maximum over $r$ selects the reciprocal of the endpoint of the interval in (1) giving the smaller requirement.

Minimize $T$ over this compact simplex at $y^*$. Put $h=\sum_j y^*_j e_j$. In every feasible direction $y-y^*$ the directional derivative is nonnegative,
$$
   \max_{(i,r)\text{ active at }y^*}
       \sum_j(2\langle h,e_j\rangle+B_{ijr})(y_j-y^*_j)\ge0.
$$
The finite minimax theorem gives a mixture of those active pairs working in the signed sum for all $y$ at once. Write $\lambda=1/\mathbb E r$ and $w_i=\lambda\mathbb E[r\,{\bf1}_{\{\text{chosen point}=i\}}]$. Testing the vertex of mass $1/a_j$ at $j$ yields
$$
 2\langle h,e_j\rangle + (p_w(j)-d)/\lambda-1
     \ge a_j(\|h\|^2+T(y^*)) \ge a_j\|h\|^2 .
$$
This is (4).

Include the uniform law on $F$ in every list. Its constraint gives
$$
           H_0\|h-e_0/H_0\|^2\le (b(F)-d)/\lambda ,                \tag{8}
$$
where $b(F)$ is the largest point frequency in $F$. For $H_0>0$ this bounds the norm uniformly. Replace any zero-entropy entries by mixtures with an arbitrarily small positive weight on the uniform law. Taking a limit gives the finite-list assertion with these entries included. Finally use the finite intersection property on the product of the probability simplex, the interval of allowed $\lambda$ and the closed bounded ball for $h$ with its weak topology. This ball is weakly compact in a Hilbert space and each constraint is closed there by weak lower semicontinuity of the squared norm. This proves (4) for the entire set of laws.

The erasing observation also applies to (4) for a collection of laws fixing their traces on $S$, with $w$ supported on the remaining points. For the compactness step use any positive-entropy entry of the collection in place of the uniform law. Its positive quadratic coefficient bounds the norm after completing the square. This version requires such an entry.

## 4. A restriction near the infimum

For $H_0>0$ set $u=a_\mu/H_0$, $v=C_\mu/H_0$ and $\eta=b(F)-d$. For one $w,\lambda$ as in (4), every admissible law satisfies
$$
 \boxed{\quad p_w(\mu)\ge d+\lambda(1-2v+u)
          -2\sqrt{\lambda\eta}\sqrt{v(1-v)+(v-u)^2}.\quad}          \tag{9}
$$
Substitute $h=e_0/H_0+k$ into (4), drop the nonnegative quadratic in $k$ and use (8) and
$\|e_\mu-u e_0\|^2=H_0(v-2uv+u^2)$. This is uniform over the laws, with no factor from the number of points. If $d=c$ and $b(F)$ approaches $c$, the loss in (9) tends uniformly to zero.

In particular, for a uniform subfamily $A$ put $\widehat A=\{B\in F:\exists X\in A,\ X\subseteq B\}$. Then $v\le\ln|\widehat A|/H_0$. For $A$ upper we have $u=v$. For general $A$ the upward entropy may be **strictly smaller** than $\ln|\widehat A|$, which improves the main term. The correction in (9) uses the actual $v$. Proving an incompatibility with (4) or (9) for every sequence tending to a hypothetical sub-half infimum remains open.

## 5. A version using the actual upper sets

For uniform counting on union-closed subfamilies one can instead use the [overlap vectors](../../../../research/full-conjecture/union-products/upper/overlap.md#1-a-matrix-between-the-intersection-and-the-smaller-size) of $\widehat A$. Their inner products are
$$
          K(A,B)=\ln\frac{|\widehat A|\,|\widehat B|}
                                {|\widehat A\cup\widehat B|}.
$$
The product is contained in $\widehat A\cap\widehat B$ even with additional factors. The log size of this intersection is at most the displayed inner product. Thus (1), (3) and (4) hold with these vectors, by the same finite proof, with possibly different weights. In (9) one now uses $v=\ln|\widehat A|/H_0$ exactly. On upper sets the inequality in (6) holds for this weighting with the integral replaced by $\ln(|A\cup B|^2/(|A||B|))$. In particular it distinguishes different sets of equal size. One can combine the two tests by using an orthogonal sum of the vectors scaled by the square roots of any two nonnegative coefficients summing to one.

## 6. Replay

Run the standard-library [checker](check.py) in this directory with Python 3.10 or later.

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The [output](checked.txt) includes 3,791 instances of admissible laws in ambient families on three labelled points. They include the uniform laws on all union-closed subfamilies and admissible laws of denominators through four. For each candidate upward optimizer the checker verifies all upper-set transport cuts and the tight level sets. It compares the two descriptions of the majorization join on 120,217 pairs of laws and checks (7)'s scalar reduction and the [finite separator bounds](separators.md) separately. These are local checks of the argument.
