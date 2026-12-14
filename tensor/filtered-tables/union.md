# What the interpolation sees in a union

[Filtered tables](README.md) · [Checker](check.py) · [Output](checked.txt) · [Labelled frequency comparison](../../research/frequency/resampling/mixture/predictable/labels.md)

## 1. Pair table and output multiplicities

Take a union-closed family $F$ of $m\ge2$ distinct rows. On the index set $F^2$ use the three label channels for the first input, second input and union, each with functions of the label at level zero and all functions at level one. Products of union tables are union tables of Cartesian products with the corresponding initial label spaces. The higher levels of a product are those of the tensor filtration.

Interpolating just the three initial ranks gives exactly $m$, at all weights. Indeed each rank is $m$ and the diagonal pairs give $m$ indices simultaneously independent in all three channels. Thus the diagonal alone attains the Hölder bound in [formula (6)](README.md#4-joint-interpolation). This obstruction applies to the unweighted choice of the three initial ranks.

Let $Q$ be the union law of two iid uniform rows and $n_A=m^2Q(A)$ the multiplicity of output $A$. Interpolating count with the initial output rank using weights $1-t,t$ gives
$$
               \Phi_t=\sum_{A\in F} n_A^{1-t}.
$$
The count vector is all ones on pairs. Within each output class its unit of rank mass splits equally at the optimum by concavity. In particular
$$
    -\left.\frac{d}{dt}\ln\Phi_t\right|_{t=0}=2\ln m-H(Q).
$$
This operation keeps multiplicities. The derivative alone is an identity.

## 2. An entropy bound from several ranks

Now put filtrations directly on $F$. In each channel $j$ let $g_{j,A}^\pi$ be the pivot degree of row $A$ in the order $\pi$. Define
$$
 \tau_j(Q)=\min_\pi\sum_A Q(A) g_{j,A}^\pi.
$$
Decreasing probability order minimizes every such cost. Indeed it maximizes the sum of probabilities of the pivots up to every degree by greedy selection at that degree. This extends the calculation in [§9 of the preliminary note](../../research/weighted-projections-20261213/labelled-preliminary.txt).

Take $0<z_j\le1$, $\theta_j>0$, $\sum_j\theta_j=1$. With $X$ the table of rows, [formula (7)](README.md#4-joint-interpolation) gives
$$
 H(Q)\le B:=\ln\Phi_\theta(X)
             +\sum_j \theta_j\ln(1/z_j)\tau_j(Q).                   \tag{1}
$$
Indeed insert $Q$ in the outer maximum and the greedy vectors $z_j^{g_{j,A}^\pi}$ in the inner ones. This holds for arbitrary $Q$, including when only upper bounds on the $\tau_j$ are available. By Hölder, $B$ is at most the weighted mean of the individual rank bounds at these parameters. It can also beat the **minimum** of separately optimized bounds, as shown below.

For a uniform family with largest point frequency $p$, put $L=\ln m$. The [labelled baseline proof, §2](../../research/frequency/resampling/mixture/predictable/labels.md#2-equalization-and-empty-labels) with one family has $N=T=L$, $K=H(Q)$. Thus, subject to that computer-assisted proof,
$$
       p\ \ge\ b\left(1+\frac{799}{1299}
                            \max\{0,1-B/L\}\right),
       \qquad b=43495283/108247250.                                \tag{2}
$$
The same use of (1) inside the product of each pair of trace fibres bounds the conditional entropy term in [the trace inequality](../../research/frequency/resampling/mixture/predictable/labels.md#3-a-family-and-its-traces). Use the table of distinct outputs for each pair, with probabilities given by their multiplicities.

## 3. Strict improvement over every single two-level test on a chain

Let $F$ consist of the 20 initial segments of a 19-element ordered set, indexed by their lengths $i=0,\ldots,19$. Union takes the maximum, so $Q(i)=(2i+1)/400$. The point of largest frequency already has frequency $19/20$. We use this example to separate entropy bounds.

**One channel.** Allow *any* subspace containing constants at level zero and the full space at level one. Let its initial rank be $20-j$, $0\le j\le19$. The $j$ rows of degree one have total probability at least $j^2/400$, the sum of the $j$ smallest probabilities. Equality is attainable by the channel identifying indices $0$ through $j$ as one class and distinguishing all later indices. These labels also arise by erasing the first $j$ ground points. The degree-zero greedy choice within the large class is row $j$.

The least single-channel bound from (1), allowing all such subspaces and all prices, is exactly
$$
 \min_{0\le j\le19}\ \inf_{0<z\le1}
           \left[\ln(20-j+jz)-\frac{j^2}{400}\ln z\right].
$$
For $j>0$ the minimizer is $z=j/(20+j)$ by differentiation. The value for $j=0$ is $\ln20$. The minimum occurs at $j=8$ and exceeds $2.85970$ nats.

**Two channels.** Use the two erasures at $j=6,11$, parameters $z=3/13$, $w=11/31$ respectively and weights $1/2,1/2$. Then
$$
 \Phi=8+\sqrt{77/13}+\sqrt{375/31}.                                 \tag{3}
$$
To see this, the full-mass vectors for each channel put the respective price on every index of the large class, then distribute the remaining $1-z$ or $1-w$ arbitrarily within that class. All other entries are one. This is the convex hull of the greedy vectors.

The last eight indices contribute eight. On indices $0$ through $6$ the first vector has total $r=1+6z$. On indices $7$ through $11$ it has total five. The second vector has respective totals $a+t$ and $b'-t$ with $a=7w$, $b'=1+4w$, $0\le t\le1-w$. Cauchy–Schwarz bounds the sum of the remaining geometric means by
$$
                 \sqrt{r(a+t)}+\sqrt{5(b'-t)} .
$$
Since $a/r>b'/5$, the maximum occurs at zero. Both Cauchy bounds are attained by splitting the first extra mass equally among the first seven indices and the second extra mass equally among the next five. This proves (3).

The resulting bound
$$
  \ln\Phi+\frac{36}{800}\ln(13/3)+\frac{121}{800}\ln(31/11)
                       <2.85543
$$
saves more than $0.00427$ nats over the best single two-level test. The same certified saving per copy persists when the specified comparisons are tensored, since the interpolated value multiplies and product pivot orders give the sum of the costs. This last assertion compares the tensor powers of these tests. It does not optimize anew over all filtrations on a larger set.

The example makes no claim against arbitrary filtrations with more than two levels, or against direct evaluation of the union distribution. The resulting bound in (2) is family-dependent. No positive uniform deficit in $B/L$ is established.

## 4. Reproduction

Run from this directory with Python 3.10 or later

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The [replay](checked.txt) checks the multiplicities, stationary prices, all 20 single-rank possibilities and both blocks in (3). It uses integer square roots and rational logarithm intervals. The analytic interpolation is separate from these checks.
