# A linear threshold using projections of words

Research draft for independent review · 11 December 2026 · [Previous exponential threshold](dense.md) · [Local question](transfer.md) · [Integer replay](shadow_checks.txt)

**Update.** When $W$ itself is union-closed, the [block rising map](rising.md) proves the incomplete-block bound for $k\le0.47n$ and $n\ge1000$, beyond the obstruction for arbitrary stable families below.

**Theorem.** Partition a finite ground into $n$ nonempty blocks. Let $W$ be any nonempty family of subsets. Suppose that filling any $k$ or more blocks of a member of $W$ gives another member of $W$. For $Y$ uniform in $W$, let $R(Y)$ count the blocks **not fully present**, including blocks completely absent. Then
$$
 \boxed{\qquad 2\,\mathbb E R(Y)\le\log_2 |W|
 \quad\text{if}\quad n\ge\lceil 16k/7\rceil+6 .\qquad} \tag{1}
$$
Here $k\ge1$. For small $k$ the same proof gives the following sufficient thresholds. Block sizes are arbitrary and $W$ need not be union-closed.

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sufficient $n$ | 1 | 7 | 9 | 12 | 14 | 16 | 18 | 21 | 23 | 25 |

**Application to Frankl.** Include the empty set. Restrict a union-closed family to all its members contained in a specified subground, retaining at least half the family. Suppose the restriction consists of unions of whole blocks, including every union of at least $k$ blocks, with $n$ as above. Then the entire family has an abundant point. Members outside this restriction may split any blocks.

In fact let $H$ denote the restriction. It has at most $2^n$ rows, and the mean number of full blocks in a uniform row is at least $n/2$, since the missing rows of the cube have size below $k$. This includes $k=1$. In the [local comparison](transfer.md#1-a-local-question-sufficient-for-frankl), if the pointwise frequency hypothesis holds then the mean probability of a full block in $W$ is strictly less than the omission probability of that block in $H$. This follows by considering any single point of the block. Summing and averaging (1) would give $\mathbb E\log_2|W|>n\ge\log_2 |H|$. The reduction applies to the whole restriction as one piece, or to individual components in conjunction with other tests.

The proof has two parts. A projection bound compares layers of words with arbitrary numbers of possible letters at each coordinate. A numerical criterion pairs each large layer with a smaller one. We give [examples](#5-why-union-closure-matters-beyond-the-threshold) where the unrestricted local comparison fails if its auxiliary families need only be stable. They do not disprove the original comparison or Frankl's conjecture.

## 1. Projections of a layer

Use base-two logarithms. Represent a set by a word with one coordinate per block. The letter 0 means full, and every possible proper subset of that block has its own nonzero letter. The support of a word consists of its nonzero positions. Projection onto a subset of the support sets the other letters to 0.

Let $M_r$ be the number of words of support size $r$ in $W$ and put $d=n-k$. Every projection of a word to at most $d$ positions belongs to $W$, since we can fill all blocks outside those positions. For $1\le s\le\min(r,d)$ and $M_r>0$,
$$
 \boxed{\qquad
 \frac{M_s}{\binom ns}\ \ge\
 \left(\frac{M_r}{\binom nr}\right)^{s/r}.
 \qquad} \tag{2}
$$
We include the entropy proof to account for the varying alphabets.

Draw a uniform word in layer $r$ and expose its $r$ nonzero position-letter pairs in a uniformly random order $Z_1,\ldots,Z_r$. Let $e_j$ be the conditional entropy of $Z_j$ given the preceding pairs. Then
$$
 e_j-\log(n-j+1)\quad\text{is nonincreasing in }j .
$$
Indeed $e_j-e_{j+1}$ is the conditional mutual information of the next two pairs given their past, by exchangeability. At any fixed past their position marginals agree and use at most $n-j+1$ positions. Under independent sampling from these marginals the probability of a repeated position is at least $1/(n-j+1)$ by Cauchy–Schwarz. The true pair never repeats a position. Its relative entropy from the product law is at least $\log((n-j+1)/(n-j))$, by grouping the outcomes according to whether the positions repeat. This proves the monotonicity.

The entropy of the entire list is $\log(M_r r!)$. The first $s$ entries have entropy at most $\log(M_s s!)$ since they give an ordered projection. Comparing the first $s$ adjusted terms with the full average proves (2). For $s=0$ simply use $M_0=1$.

## 2. A finite criterion

Assume $n\ge2k$. For $d\le j\le n$ put
$$
 t_j=\frac{d+j+1}{2n-d-j+1},\qquad
 P(t)=\sum_{s=0}^d\binom ns t^s.
$$
It suffices that
$$
 P(t_d)\ge 2\cdot4^d,\qquad
 P(t_j)\ge 4^j\quad(d<j\le n).
 \tag{3}
$$

**Small families.** A family closed under every projection satisfies (1) for all $n$. Indeed, conditional on the exterior of a position there are $b$ equiprobable choices including 0. The conditional entropy $\log b$ is at least $2(1-1/b)$ for every positive integer $b$. This holds at 1 and 2 and follows by differentiation for real $b\ge2$. Sum the conditional entropies over positions, using the chain rule to bound their sum by $\log |W|$. This proves the case $k=1$ as well.

If (1) fails and $M=|W|<4^d$, take any missing projection of a word in $W$. Its support size $s$ is at least $d+1$. Add this projection. Its projections to at most $d$ positions already belong to $W$, so the hypothesis is preserved. The quantity
$$
 2\sum_Y R(Y)-M\log M
$$
increases, because $(M+1)\log(M+1)-M\log M\le2d+\log_2 e<2(d+1)\le2s$. Repeat until the family has size at least $4^d$ or is closed under every projection. The latter cannot be a violation. Thus we may assume $L=\frac12\log M\ge d$, and $L<n$ since otherwise (1) holds.

**Pairing the layers.** Put $b=\lfloor L\rfloor+1$. Choose an integer $j$ as follows.
$$
 j=\begin{cases}
 d &\text{if }d\le L<d+1/2,\\
 b &\text{otherwise.}
 \end{cases}
$$
Then $d+j\le2L$ and $M<P(t_j)$ by (3). In particular when $b=d+1$ the first test in (3) handles the lower half of the interval separately.

For each $r\ge b$ set $s=d+j-r$. These are distinct indices with $0\le s\le d\le L<r$, since $2d\ge n$. We claim $M_s\ge M_r$. If $M_r>0$ set $z=(M_r/\binom nr)^{1/r}$. By (2) we have $M\ge P(z)$, and hence $z<t_j$. Also
$$
 \frac{\binom ns}{\binom nr}
 =\prod_{a=s+1}^{r}\frac{a}{n+1-a}\ \ge\
 \left(\frac{s+r+1}{2n-s-r+1}\right)^{r-s}
 =t_j^{r-s}.
 \tag{4}
$$
For the inequality, pair factors symmetrically about $c=(s+r+1)/2\ge(n+1)/2$. For distances $v$ from the center their product is $(c^2-v^2)/((n+1-c)^2-v^2)$, at least $(c/(n+1-c))^2$. An unpaired middle factor gives equality. This proves (4). Thus $M_s\ge\binom ns z^s\ge\binom nr z^r=M_r$. Each pair has mean support at most $(s+r)/2\le L$, and all unused layers are at or below $L$. This contradicts failure of (1).

**Monotonicity in the number of blocks.** If the theorem holds at $n_0$ for a fixed $k$, it holds for all $n\ge n_0$. Fix the exterior of any $n_0$ coordinates. The conditional family is uniform and the filling hypothesis still holds inside. Sum the resulting entropy bounds over all choices of $n_0$ coordinates and divide by $\binom{n-1}{n_0-1}$. Each coordinate is counted once on the support side. On the entropy side the sum after division is at most $\log |W|$, since each conditional entropy can be expanded in the same order of coordinates and each coordinate is conditioned on at least its full past.

## 3. A uniform bound on the number of blocks

For $2\le k\le58$ the [checker](check_shadows.py) finds an $n$ between $2k$ and $\lceil16k/7\rceil+6$ passing (3), using only integers after clearing the denominators. Its [output](shadow_checks.txt) gives the first passing value in that range for each $k$. We prove the claimed uniform threshold for $k\ge59$.

Set $n=\lceil16k/7\rceil+6$, $N=n+1$, $v=d/N$ and $u=(j+1)/N$. Then
$$
 9/16\le v\le29/50,\qquad
 N(v-9/16)\ge33/16,\qquad
 t_j=(v+u)/(2-v-u).
$$
Indeed $d=N-k-1$ and $16k/7+7\le N\le16k/7+8$. Write $h$ for binary entropy. Section 4 verifies the numerical estimate
$$
 G(v,u)=h(v)+v\log\frac{v+u}{2-v-u}-2u
 \ \ge\ \frac1{10000}+\frac{27}{10}(v-9/16).
 \tag{5}
$$

We use $\binom Nd\ge 2^{Nh(v)}/\sqrt{2N}$. To verify it, for positive integers $a,b$ put
$$
 T(a,b)=\sqrt{\frac{ab}{a+b}}\binom{a+b}a
 \frac{a^a b^b}{(a+b)^{a+b}}.
$$
The quotient $T(a+1,b)/T(a,b)$ is $f(a)/f(a+b)$ for $f(x)=(1+1/x)^{x+1/2}$. This is at least one since $f$ decreases. Indeed $\ln(1+1/x)$ is the integral of $1/t$ from $x$ to $x+1$, at most the trapezoidal estimate $(x+1/2)/(x(x+1))$. Thus $T(a,b)\ge T(1,1)=1/(2\sqrt2)$, giving the stated bound by $ab\le(a+b)^2/4$.

Since $\binom nd=(1-v)\binom Nd$, we obtain
$$
 \frac{\binom nd\,t_j^d}{4^j}
 \ \ge\ \frac{4(1-v)}{\sqrt{2N}}\,2^{N G(v,u)}>1 .
 \tag{6}
$$
For the last inequality, $4(1-v)\ge5/3>2^{7/10}$ and
$$
 2N\,2^{-N/5000}\le \frac{10000}{e\ln2}<2^{25/2}.
$$
The maximum follows by differentiation. For the numerical bound use $e>27/10$ and $\ln2>69/100$. Now $7/10+(27/10)(33/16)>25/4$ proves (6).

This proves the tests for $j>d$. For $j=d$, in $P(t_d)$ the ratios of the terms at $d-1$ and $d-2$ to the next higher terms are respectively
$$
 \frac{d}{k+1}\frac{2k+1}{2d+1},\qquad
 \frac{d-1}{k+2}\frac{2k+1}{2d+1}.
$$
Both exceed $4/5$ since $d\ge k\ge59$. The sum of the last three terms is therefore more than twice the last term, giving the remaining test in (3).

## 4. Verifying the numerical estimate

For fixed $v$ in the range of (5), use the variable $x=v+u$ with $1\le x<2$. The derivative of $G=h(v)+v\log(x/(2-x))-2(x-v)$ in $x$ is
$$
 \frac{2v}{x(2-x)\ln2}-2 .
$$
It is increasing. The minimum over $x$ occurs at $x_v=1+\sqrt{1-v/\ln2}$. At $v=9/16$, the value at $x=28683/20000$ is greater than $105/10^6$ and its derivative lies between zero and $1/100000$. The tangent-line lower bound loses at most $5/10^6$ on the entire interval, since $x-1<1/2$ at the chosen point.

As $v$ increases the derivative of the minimum value with respect to $v$ is
$$
 2+\log\left(\frac{1-v}{v}\frac{x_v}{2-x_v}\right)>27/10,
$$
using $x_v>7/5$ and $(42/58)(7/3)>2^{7/10}$. This proves (5). The [checker](check_shadows.py) verifies the constants by rational arithmetic. For $1\le y\le5$ it puts $t=(y-1)/(y+1)$ and uses $2\sum_{j=1,3,\ldots,99} t^j/j$ for $\ln y$, with remaining terms at most $2t^{101}/(101(1-t^2))$.

## 5. Why union closure matters beyond the threshold

Here we disprove the following **relaxation** of the [local comparison](transfer.md#1-a-local-question-sufficient-for-frankl). Allow arbitrary nonempty random families $W$ stable under adjoining $H$, dropping the requirement that each $W$ is union-closed. The two strict inequalities
$$
 \mathbb E p_i(W)<q_i(H)\quad\text{for every individual point }i,\qquad
 \mathbb E\log|W|<\log|H|
 \tag{7}
$$
can then hold simultaneously. This also shows that the filling argument cannot be extended to every density. The $H$ below has abundant points.

Let $n=5000$, $d=2750$, $r=3870$. Take $n$ blocks of $B=512$ points each. Let $H$ consist of the empty set and all unions of at least $n-d$ blocks. Equivalently the possible missing block sets have size at most $d$ or equal $n$. Write
$$
 \ell=1+\sum_{s=0}^d\binom ns,\qquad
 C=n+\sum_{s=0}^d s\binom ns.
$$
Then $|H|=\ell$ and $q_i(H)=C/(n\ell)$.

With probability $1-\tau$ take $W$ to be the singleton family consisting of the full ground. With probability $\tau=11/17$, mark a uniformly random point in each block and form the following family. Use the full block as letter 0. The two nonzero letters are the empty trace and the singleton marked point. Include every word whose support has size at most $d$ or exactly $r$. This family is stable under adjoining $H$, since filling at least $n-d$ blocks leaves at most $d$ incomplete blocks. It fails union closure. For example two supports of size $r$ differing by one exchange, with all nonzero traces empty, give a union of support size $r-1$.

For the nonsingleton outcome put
$$
 M=\sum_{s\in\{0,\ldots,d,r\}}\binom ns 2^s,\qquad
 V=\sum_{s\in\{0,\ldots,d,r\}}s\binom ns 2^s.
$$
The [exact check](shadow_checks.txt) verifies
$$
 M^{11}<\ell^{17},\qquad
 \frac{11}{17}\left(1-\frac1{2B}\right)\frac V{nM}>1-\frac{C}{n\ell}.
$$
These give (7). In the second comparison, a specified point is absent from a random incomplete block with probability $1-1/(2B)$, averaging over the mark. Randomization is used at the level of families, as allowed in the comparison. This calculation checks actual point frequencies.

**A limiting obstruction.** The same construction works for all sufficiently large multiples of 1000 with
$$
 d/n=554/1000,\quad r/n=773/1000,\quad
 \tau=6469/10000,\quad B=16384.
$$
Indeed with $a=d/n$, $b=r/n$ we have
$$
 h(a)+a<h(b)+b,\qquad
 \tau(h(b)+b)<1,\qquad
 \tau b(1-1/(2B))>1/2
$$
by the rational checks. The binomial bound of Section 3 and the elementary upper bound $\binom ns\le2^{nh(s/n)}$ show that $n^{-1}\log M\to h(b)+b$ and $V/(nM)\to b$, since $h(x)+x$ increases through $a<2/3$. Also $n^{-1}\log\ell\to1$ and $C/(n\ell)\to1/2$ since $a>1/2$ and the excluded binomial tail has exponentially small relative size. Thus the relaxation fails even with all unions of at least $0.446n$ blocks in $H$. The positive result covers $k/n$ below $7/16=0.4375$ for sufficiently large $n$ at any fixed smaller ratio.

Consequently a proof of the general comparison will need more than stability and uniform counting in each realized family. This example does not settle the question when $W$ is union-closed.

## Replay

Run `python3 -IB check_shadows.py | diff -u shadow_checks.txt -` with Python 3.10 or later. The program uses only the standard library. The proof and calculations were prepared with AI assistance for independent review.
