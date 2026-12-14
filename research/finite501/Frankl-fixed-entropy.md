# A fixed-entropy gain for coordinates with forced absences

Research draft for independent review, 13 December 2026

This application builds on the fixed-entropy product inequality in the [weighted projections audit](https://github.com/long-mathematics/frankl-union-closed-sets/blob/c8bc797fa788bb191833f783c673404cdbe73dba/research/weighted-projections-20261213/README.md), in particular its size-biased proof. We give the argument needed here in full. The earlier [joint output calculation](stages/451/README.md) uses a separate gain from histories forcing a coordinate to be absent. We retain both contributions in one estimate.

Use natural logarithms and write $h$ for binary entropy, $\phi=(1+\sqrt5)/2$. Take independent identically distributed input rows. Reveal an input coordinate after a common list of earlier coordinates, with conditional probability of absence $Z$ given the earlier input. Let $q=E Z$, $d=\Pr(Z=1)$ and $b=E h(Z)$. Write $b'$ for the conditional entropy of this coordinate of the union given the earlier union coordinates. If $q\ge Q\ge d_0\ge0$ and $d\ge d_0$, then
$$
 b'-\phi Q b\ \ge\ .381d_0 b+
 \frac{b}{20(Q-d_0)}[1.06(Q-d_0)-b]_+^2. \tag{1}
$$
The second term is zero if $Q=d_0$. The first term alone is the old forced-absence estimate.

## Proof

Revealing both earlier inputs gives at least as much information as revealing their union, so $b'\ge E h(Z_1 Z_2)$ for independent copies. Terms with exactly one $Z_i=1$ give $2db$. On the remaining law conditioned on $Z<1$, write $v=q-d$. The case $v=0$ is immediate. Otherwise size-bias this conditional law by $Z$, meaning that we integrate against $Z\,d\Pr/v$ on $Z<1$. The resulting random variable $R$ is positive and
$$
 E a(R)=b/v,\qquad a(r)=h(r)/r.
$$
The contribution from two copies with $Z_i<1$ equals $v^2 E a(R_1 R_2)$.

For $0<c\le1$ the function $a(cr)$ is convex as a function of $a(r)$. Indeed $a'(r)=\log(1-r)/r^2$, so the derivative ratio is $\log(1-cr)/(c\log(1-r))$. This is a weighted average of $c^{j-1}$ with weights proportional to $r^j/j$ for $j\ge1$. Increasing $r$ tilts toward larger indices and decreases this average, while $a(r)$ decreases. Apply Jensen successively to the two arguments to get $E a(R_1R_2)\ge a(r^2)$ where $a(r)=b/v$. This also gives the product version for any number of copies by successive substitution.

We use the following scalar bound for $0<r<1$,
$$
 a(r^2)\ge \phi a(r)+a(r)[1.06-a(r)]_+^2/20. \tag{2}
$$
Combining gives (1) first with $Q=q,d_0=d$, since $2-\phi>.381$. The function $g(x)=[1.06x-b]_+^2/(20x)$ extended by zero at zero is increasing with derivative at most $1.06^2/20<.381$. Thus $.381 d+g(q-d)$ is nondecreasing in both $q$ and $d$. Reducing $q$ to $Q$ on the left only increases the available gain. To stay in the domain, first reduce $d$ to $d_0$, then $q$ to $Q$.

## Scalar verification

For $r\le .62$ the positive part vanishes, since $a(.62)>1.06$. Use the usual golden-ratio entropy inequality $h(r^2)\ge\phi r h(r)$ from the [finite proof](https://github.com/long-mathematics/frankl-union-closed-sets/tree/0627682bf65b690c6fbf98aa0209867e76c157a8/research/finite401). For $r\ge .99$ put $L=\log(1/(1-r))>4.6$. The bounds $1-x\le-\log x\le(1-x)/x$ give
$$
 \frac{h(r^2)}{r h(r)}\ge \frac{1+r}{r}\frac{L-\log 2+r^2}{L+1}
 > 2(1-.714/5.6)>\phi+1.06^2/20.
$$

On $[.62,.99]$ the [integer checker](Frankl-fixed-entropy.py) uses 9,637 intervals. On $[l,u]$ use $a(u^2)$ on the left of (2) and $a(l)$ for both positive factors on the right outside the square. Use $a(u)$ inside the positive part. All endpoints are rounded outwards. The logarithm routine first reduces to ratios in $[1,2]$, then uses the first 22 terms of the series for twice the inverse hyperbolic tangent. At argument at most $1/3$ the omitted tail is below $10^{-21}$. At scale $10^{18}$ the rounded argument loses less than one unit, its square less than two units, and each nested step loses less than one more unit from flooring. As the nested value stays below three scale units in real coordinates and the multiplier is at most $1/9$, the total error in the reduced logarithm is below 100 integer units. At most 60 doublings and two entropy terms are covered by the 100,000-unit allowance.

## Finite use

If a high point in §3 of the joint output calculation precedes a pair and the three do not form a member, the empty history forces absence. Therefore $d_0=1/(M h_+)$ is admissible, where $M$ is an upper bound on family size and $h_+$ an upper bound on the tilt normalizer. Also $b\ge.395$. For $M=469,Q=.611,h_+=.248$ the previous term alone gives .00129389 nats. Formula (1) gives **more than .00203795 nats** uniformly in $b$. For $M=499$ the same parameters still give **more than .00192030 nats**. The checker splits the possible entropy at increments of .0001 up to the vanishing point of the square. It uses the lower endpoint in positive factors and upper endpoint inside the positive part. Run `python3 -IB Frankl-fixed-entropy.py` and compare the [reference log](Frankl-fixed-entropy-replay.txt).

This is a gain on a specified branch. It does not alone resolve any new family size.
