# A third final coordinate and a proposed 441-set bound

[501-set proof and replay guide](../../README.md) · [Stage log](replay.txt)

Computer-assisted research draft for independent review, 13 December 2026

**Theorem.** A union-closed family of distinct finite sets with nonempty union and each element in strictly fewer than half the members has at least **441 members**. We count the empty set when present.

Assume a failure of size at most 440. Minimize its size and then the size of its ground, normalizing to include the empty set. By the [433-set proof](../433/README.md) and the even-size deletion argument, the size $m$ is odd with $433\le m\le439$. The [425-set proof](../425/README.md), including its second tree and the fourteen-point theorem, bounds the number of points between fifteen and sixteen. Thus the moment comparison from the 433-set proof applies with dimension bound sixteen. We use the same tilt, fifteen omission witnesses, five edges per direction, and the comparisons from the [corrected 401-set proof](https://github.com/long-mathematics/frankl-union-closed-sets/tree/0627682bf65b690c6fbf98aa0209867e76c157a8/research/finite401). These earlier proofs and their inputs are prerequisites.

## 1. Two uses of the empty set

There is no singleton, since adjoining it injects the members omitting its point into the members containing it. There is no pair either. At each fixed exterior trace, the empty trace on that pair forces the full trace, so the sum of the two degrees is at least the family size.

Also, any fixed pair belongs to at most two triples. For a direct local check, suppose three triples share two points. Label the common points first, and use masks $7,11,19$ on these five points. Any occupied fibre over an exterior trace contains the full mask and is stable under adjoining each of these three masks. Assign weights $3,3,2,2,2$ respectively. The sum of twice the weight of a trace minus twelve over a fibre is nonnegative, contradicting strict failure after summation. The checker triple.py proves this by enumerating all 530,822 possible nonempty stable union-closed fibres. It decides masks in decreasing order, testing unions with included masks and the three generators. Strict supersets have already been decided. An unoccupied fibre contributes zero.

Write $s$ for the weighted score with the optimizing weights of the earlier proofs, $F(s)=\exp(-1.45s-3.5s^2)$, $h=E_U F(s)$ under the uniform law $U$, and $X,Y$ for independent inputs of mass $F(s)/(mh)$ per row. Write $Z=X\cup Y$, $p=E s(X)$ and $W=E s(X)^2$. The empty input has mass $1/(mh)$. We exploit this in two places.

* If the remaining unrevealed points form a set of size at most three that contains no nonempty member, the all-zero history forces the next bit to be absent. The probability of histories forcing absence is then at least $1/(mh)$. In particular, given any last two points and three possible choices for a third one, this works for at least one of the three.
* The empty output has probability $1/(mh)^2$. It belongs to no complete edge, by the absence of singletons, so its divergence can be retained in full even when charging edge contributions in several directions.

In detail, let $P$ be the output price of the 433-set proof. Put $z=1/(mh^2)$, $y=\exp P(0)$. The contribution of this one row to $mR$, in the notation of §4.1 of the 401-set proof, is
$$
 z\log(z/y)-z+y\ \ge\ (1-e^{-t})y-tz
$$
for every $t\ge0$, by nonnegativity of the divergence from $z$ to $ye^{-t}$. At the lower endpoint $h_->0$ of a box use $z\le1/(433h_-^2)$ and take the best of $t=0,.1,\ldots,3$. At $h_-=0$ use zero. Divide the resulting nonnegative lower bound by 439 and deduct it from the required gain, rounding the deduction down. From now on $R$ in the charge calculation omits this row.

## 2. Entropy in a reveal order

Fix any initial list $I$ of one to three active bits, allowing repetitions. Put $\lambda=\phi(1-p)$ with $\phi$ the golden ratio. Let $G=H(Z)-\lambda H(X)$ and let $G_I$ denote the same difference restricted to $I$. For each subsequent bit let $b,b'$ be its input and output entropies conditional on their respective preceding bits. Let $d$ be the probability of input histories on which absence is certain. By the scalar inequality and conditioning argument of the 425-set proof,
$$
 \Delta=b'-\lambda b\ge .381 d b. \tag{1}
$$
Write $b_i=H(X_i\mid X_{-i})$ for the entropy with bit $i$ last, a lower bound for its $b$ in every order. We seek a uniform lower bound $\gamma$ for $G-G_I+R+D_J$ after the empty contribution, with $D_J$ the unused price allowance of the 401-set calculation. All the increments and both allowances are nonnegative.

The one-coordinate test extends directly to $p\le.411$. In single.py replace the lower bound on absence probability by $.589$ in the selection check. The upper binary entropy estimate $.678$ and the threshold $.0044$ are checked with these endpoints. The earlier two-coordinate test is also retained.

For the new tests take $.370\le p\le.410$, $H(X)\le5.938$, and $0<\gamma<.00685$. Choose twelve points outside $I$. Call one **high** if $b_i\ge.420$. This definition is separate from the low-point test of the earlier selection lemmas. In proving the desired gain we may suppose $G-G_I+R+D_J<\gamma$.

### At least three high points

Consider any of the trials of a last bit or an ordered pair of last bits in the selection proofs of §§2–2.2 of the 425-set proof or §3 of the 433-set proof. Before a single trial bit we can insert a different high point. Before a trial pair containing no high point we can insert a high point that does not make a triple with the pair. Use §1 and (1) to get an additional increment of at least
$$
 \frac{.381\cdot.420}{mh_+}
$$
where $h_+$ is the upper endpoint of the box. The earlier selection proofs only need an upper bound on the sum of the increments of the trial bits themselves. Those increments depend on which points remain hidden, so inserting the extra bit immediately before them leaves them unchanged.

Specifically, let $M=439$ and $L=\max(0,M\gamma-.381\cdot.420/h_+)$. The verifier requires $L<M(.00561)$. If $L=0$ the extra increment already suffices. Otherwise each single trial increment is less than $\gamma-.381\cdot.420/(mh_+)\le L/M$. This proves the original small-entropy conclusion $b_i<.030$ for each point passing the earlier low-point test. Thus none of those low points is high. Every pair tested in the rest of that selection proof consists of low points, and its summed increments are likewise less than $.00561$. The weight and diagonal-intersection arguments therefore give the same two final bits. Use the threshold $.440$ and the final bound $.510$ with the improvement of $.035$ at weight at most $.150$. When $p\le.406$ and $H(X)\le5.878$ the original $.514$ is also available. Charge the two directions to cover $L$ in units of $m$ times the gain, with shares $.46,.54$. This suffices since $m\gamma\le M\gamma$.

### At most two high points

Order ten of the remaining non-high points by increasing weight. The first three weights are at most $.125$, and any two of the first three sum to at most $2/9<.223$. Indeed, weights two and three are the two smallest of the last nine. Define
$$
 \rho(t)=\exp(-8.45t+3.5t^2),\qquad
 f(t)=(1+\rho(t))\log(1+\rho(t))-\rho(t)\log\rho(t).
$$
As in the 425-set proof, two input rows whose scores differ by at most $t$ have smaller mass at least $\rho(t)$ times the larger.

Each of the first three has $b_i<.033$ and, when last, $d_i>.548$. For the first assertion apply (1) to $b_i$ with the edge estimate $d_i\ge Q-b_i/f(.125)$, where $Q=.590$. The concave lower bound $.381b(Q-b/f(.125))$ exceeds $.00685$ at $.033$ and $.420$. The second assertion follows by substituting $.033$.

Some ordered pair of these three can be placed last with penultimate $d\ge.521$. Otherwise apply (3) of the 425-set proof to each ordered pair. Its final $d_i$ exceeds the penultimate $d$. Since the two weights sum to at most $.223$, the bound $.381d(Q-d)f(.223)$ excludes the interval $[.074,.521]$ by concavity. Thus $d<.074$ for each penultimate trial. By the two-bit fibre argument there, the diagonal event for each pair starting with $i$ has probability at least $q_i-.074-2(.033)/f(.125)$, where $q_i$ is the probability that $X$ omits $i$. Two such events intersect with probability at least $Q-2(.074)-4(.033)/f(.125)$. Their intersection forces genuine edges of the third point by adjoining the two different pairs. The lower-endpoint map is injective. Hence the entropy of that point when last is at least
$$
 [Q-2(.074)-4(.033)/f(.125)]\,\rho(.223)f(.125)>.033 ,
$$
a contradiction. The scalar checks are in light.py.

We may immediately charge the two directions with bounds $.521,.548$ and shares $.49,.51$. When this does not suffice, choose a third point among the first five, excluding the selected pair, that makes no triple with the pair. Its weight is at most $1/6<.167$. The three weights sum to at most $1/3<.334$. Writing $a\le b\le c$ for weights two, three and five, the last nine sum to at least $a+2b+6c\ge3(a+b+c)$.

### The third bit

Reveal this third point immediately before the final pair. Its certain-absence probability $d$ is at least $d_0=1/(Mh_+)$. If $d\ge.390$ use the three-direction charge of §3. Otherwise let $B$ be the conditional joint entropy of the final pair given all preceding bits. By (1) and the lower bounds on their two $d$ values,
$$
 .381(.521) B<.00685,\qquad B<.035.
$$
The conditional joint entropy of the last three bits is at least $.305(Q-d)$. Indeed, in each history with both outcomes possible for the third bit, choose the heaviest row missing it, of mass $x$, and any row containing it, of mass $y$. Here masses are unconditional. The entropy of the two masses, $(x+y)\log(x+y)-x\log x-y\log y$, is at least $x f(.334)>.305x$. Add the other missing rows in any order. Each mass $v$ is at most the previous total, so increases the entropy by at least $2v\log2$. Any further rows only increase it. Summing over ambiguous histories proves the claim, since their total mass on rows missing the third bit is at least $Q-d$.

Subtract $B$ by the chain rule. The extra increment is thus at least
$$
 \eta=\min_{u\in\{d_0,.390\}} .381u\,[.305(.590-u)-.035]
$$
by concavity. Charge the final pair for $M(\gamma-\eta)$ with shares $.49,.51$. If this is nonpositive the third increment alone suffices.

## 3. Splitting the divergence

For $r=2$ or $3$ directions take one $r$th of the remaining divergence per direction. For a lower bound $d_*$ on the given certain-absence probability, combine (1) with the exact increment to get
$$
 \Delta\ge\alpha b+\frac{b'}{5r},\qquad
 \alpha=\frac{(5r-1)(.381)d_*-\phi(1-p_-)}{5r}>0 .
$$
Here $p_-$ is the lower endpoint of the box. Conditioning on all other bits can only decrease each conditional entropy. Apply §3 of the 425-set proof to complete edges. At reference masses $u,v$ the output contribution is now
$$
 \frac{u+v-(u^{5/4}+v^{5/4})^{4/5}}r.
$$
The exponent stays $5/4$ since the ratio of the output entropy and divergence coefficients stays $1/5$. Contribute also the input edge entropy times $\alpha$ and the separate unused price credit at the omission witness. Fifteen witnesses can include all chosen directions. Their credits are nonnegative and distinct. In each direction the omission edge and at least four other edges are available. As in the 425-set proof, the other four receive the uniform lower bound over all base scores. No empty output mass is used in this step.

For the three-direction case use bounds $.390,.521,.548$, weight limits $.167,.125,.125$, and shares $.30,.34,.36$ of $M\gamma$. For the two-direction cases the bounds and shares are given in §2. The routine previous in edge.py only attempts the direct two-direction extension below $.0061$. The routine extra requires both alternatives for the third bit and the case of at least three high points. The first list and the eventual choice of final bits may vary. Each successful check supplies the required gain uniformly for every initial list, so the original triangle arguments apply unchanged.

## 4. Replay

The tree covers the real interval $[433,439]$ at once. Its 1,427 accepted boxes consist of 93 direct or pair and 368 triangle checks without final corrections, 18 with the empty contribution alone, 234 with a single final direction, 653 using the two-direction tests, and 61 using the additional third-bit test. There are 64 skipped boxes outside $p^2\le W\le p$. The power prices of the 433-set proof occur in 519 boxes. The 184 half-grid boxes use its same scaling and outward enlargement for the corrections. Each accepted box yields a strict contradiction. This rules out the proposed minimum and proves the theorem. The trimming argument of §5 of the 425-set proof now gives third-largest degree at least **220** among distinct nonzero columns.

From this directory, run the following with Bash and Python 3.10 or later. Leave assertions enabled.

~~~sh
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py 8 | diff -u replay.txt -
~~~

The [reference log](replay.txt) includes the local obstruction and supplementary moment tests. This checks the extension using the three pinned inputs from the corrected 401-set proof. Replay the prerequisite [433-set calculation](../433/README.md), [425-set calculation](../425/README.md) and earlier inputs separately. The coefficient search used numerical linear programming. The verification uses the Python standard library with directed integer bounds. Independent review is needed for the mathematical reductions, inherited results and translation to code.
