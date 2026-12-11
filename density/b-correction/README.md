# Testing the first-level Fourier correction to Ellis–Leader

The proposed inequality holds for **every subset of the seven-cube**, with strictness below half density whenever the singleton correction is positive. Combining [antipodal reflection](reflections.md) with Parseval and edge-count parity proves the result; a further exact residue calculation covers all eight-cube sets with positive singleton correction. For balanced sets on eight coordinates the [joint certificate](seven/joint/) leaves fifteen possible sizes. [Seven-cube theorem and higher dimensions](seven/) · [Six independent binary linear forms in any dimension](seven/pullbacks/). A separate [direct proof](proof/) covers functions with an antipodal block and at most two exceptions to monotonicity outside the block. The unrestricted inequality and the threshold of one third for Frankl's conjecture remain open in this work. The current general theorem is [17/48](../frankl_density.tex).

Christopher D. Long supplied the proposed correction, the antipodal-lift observation and the suggested mean-rank and shadow tests from a research exchange with Claude. The proofs and executable checks below were developed in the subsequent Codex investigation.

## The candidate and its normalization

Write $A\subseteq Q_n$, $k=|A|$, $c=k/2^n\le1/2$, and $f=2\mathbf1_A-1$. Let $I$ count boundary edges divided by $2^{n-1}$, $B=\sum_j|\widehat f(\{j\})|$, and $F(c)$ be the influence of the binary initial segment. The conjectured inequality is
$$
 I+B\ge g(c),\qquad g(c)=F(c)+2c. \tag{1}
$$
With $d_j$ counting the members containing coordinate $j$, $e(A)$ the number of internal edges, and $E(k)=\sum_{s=0}^{k-1}\operatorname{popcount}(s)$, this is exactly
$$
 2(E(k)-e(A))+\sum_j |2d_j-k|\ge k. \tag{2}
$$
In particular the right hand side of (1), in edge counts, is $H_n(k)=(n+1)k-2E(k)$. Flipping axes to make all singleton coefficients nonnegative gives $I+B$ as twice the upward entering edge count divided by $2^{n-1}$. Harper's inequality suffices when $B\ge2c$. For monotone indicators $B=I$ and $F(c)\ge2c$.

Let $\nu=\Pr[f(x)\ne f(-x)]$. The antipodal lift has slices $A,-A$ on two successive levels. Within the slices it has influence $I$ and across them influence $\nu$. Its density is $c$. Conversely every antipodal family has this description. Thus Ellis–Leader gives $I+\nu\ge g(c)$ on arbitrary sets. The same argument gives (1) if $B\ge\nu$. [Ellis and Leader, Theorem 2](https://arxiv.org/abs/1609.04270)

## A five-dimensional test that applies on arbitrarily large cubes

First exhaust all $2^{32}$ five-cube sets by complement symmetry. Split into two labelled four-cubes. The first slice has 402 orbits under its cube isometries. Enumerate all 65,536 choices of the second slice for each representative. For every size the orbit weights sum to the binomial coefficient. At all positive even sizes through 16 the minimum equals $16g(k/32)$. At all odd sizes the minimum is exactly four higher in these integer units. At sizes below 16 every tie is antipodal and has $B=0$. At size 16 the ten signed dictators are also ties. [Five-cube table](five.txt)

For a stronger test, suppose $f(x)=h(Lx)$ over $\mathbb F_2$ for a surjective binary linear map to $r\le5$ bits. Equivalently the nonzero Fourier support spans a space of dimension at most five. Constants in affine forms can be absorbed in $h$. Choose $r$ independent input columns of $L$ as a basis; use their coordinates on the quotient. Smaller ranks can be padded to five with ignored, independent inputs. Let the remaining columns be $v$ and let $U$ be the union of their supports in that basis. With $I_v(h)=\Pr[h(y)\ne h(y+v)]$,
$$
 I(f)+B(f)=I(h)+\sum_v I_v(h)+\sum_{j\notin U}|\widehat h(\{j\})|. \tag{3}
$$
Each input flip translates the quotient by its column. A singleton coefficient on a basis input survives exactly when that bit's quotient character vanishes on every extra column. A nonbasis input has zero singleton coefficient because fixing it leaves the quotient uniform. This proves (3).

For fixed $h$ compute the cheapest sum of translation costs for each of the 32 possible covered masks $U$. Start with cost zero for the empty mask. For each of the 31 nonzero vectors either omit it or update the cost at $U\cup\operatorname{supp}(v)$ by adding $I_v(h)$. Repetitions can only increase the score. Formula (3) then covers arbitrarily many input columns and every binary map. Cube isometries used for the first-slice enumeration preserve the minimum over all masks. If $I(h)\ge g(c)$ the lower bound follows immediately, and equality forces zero residual bias. Every other base passes the exact dynamic program, with **zero positive-$B$ equalities below half density**. We also recorded the tests separately for every translation weight on six points. [Quotient results](linear.txt) · [Six-cube results](six.txt)

This covers Boolean functions depending on many individual coordinates, for example via five parities of arbitrarily long blocks. Its application to an actual Frankl counterexample is limited. Strict deficiency makes every singleton Fourier coefficient of its indicator nonzero, so the Fourier support already spans all $n$ directions. The [structural proof](proof/) treats some functions of unbounded Fourier rank.

A separate seeded local search used 60,000 proposed single-row exchanges per size on 19 size/dimension pairs in dimensions six through eight. It visited sets without any translation period and found no violation. The seven-cube theorem covers all search states through dimension seven. In dimension eight the subsequent theorem covers all states with positive singleton correction. The local search alone supplies no proof for the remaining balanced sets. [Search implementation](search.py) · [Observed gaps](search.txt)

## What follows at and below one third

The [published profile comparison](../frankl_density.tex) gives $g(c)\ge2$ for $1/3\le c\le1/2$. At interior dyadic densities where $g(c)=2$, the weak inequality (1) by itself only gives $I+B\ge2$. The exceptional densities are $c=1/3+1/(6\cdot4^j)$ for $j\ge1$. Indeed above $1/3$ iterate $g(x)-2=(g(4x-1)-2)/4$ up to $x\in[1/2,1]$. On that interval equality only occurs at $1/2$ or $1$, by the binary recursion. Extending the Boolean equality assertion of Theorem 2 would require an equality argument there.

For the **Frankl consequence**, deleting the empty row resolves the equality issue. Normalize a hypothetical counterexample by adjoining the empty set and using its actual union as ground. There is no singleton because union with a singleton would inject the rows omitting it into the rows containing it. Consequently the empty vertex has no internal neighbor. Each $2d_i-k$ is a negative integer, so deleting the empty vertex lowers the absolute imbalance sum by exactly $n$. It also lowers the boundary by $n$. Applying (1) to the remaining $k-1$ points of the cube gives
$$
 2^{n-1}(I+B)\ge H_n(k-1)+2n
       =H_n(k)+n-1+2\operatorname{popcount}(k-1). \tag{4}
$$
For $n\ge2$ this is strictly larger than $H_n(k)$. Karpas bounds its left side by $2^n$ in a counterexample, so (1) would give Frankl at every density at least $1/3$, using the existing proof above half density. [Karpas, Theorem 1.3](https://arxiv.org/abs/1708.01434) · [Application and conventions](../frankl_density.tex)

Equation (4) also excludes a finite strip **below** one third, conditionally on (1), with the same shadow estimate. For $c\le1/3$, $F(c)\ge4c$ gives $H_n(k)\ge3k$. It therefore suffices that $3k+n-1+2\operatorname{popcount}(k-1)>2^n$. For example the exact profile in (4) excludes the 16 consecutive sizes ending at $\lfloor2^{20}/3\rfloor$ on 20 points. This correction in member counts vanishes as a fraction of the cube. A dimension-independent shadow saving $\delta$ would instead yield exclusion where $g(c)>2-4\delta$, or at equality with the strict margin from (4). For example at $c=5/16$ one has $g(c)=15/8$, so the limiting shadow target for this argument is $15/32$ of the cube. A merely positive pointwise saving need not bridge the gap at a specified density. The [rooted-shadow audit](shadow/) gives the average-rank bound, an additional structural cut and examples testing which hypotheses are needed.

## The odd-mass route immediately past 7/24

Put $m=1-2c>0$ for the Boolean mean magnitude. Let $v_*(m)$ be the infimum of $v\ge0$ at which $g((1-m-v)/2)+g((1-m+v)/2)<4$, with both arguments in $[0,1/2]$. This concerns the scalar comparison alone. Its right limit at $m=7/24$ is **exactly $1/24$**. Indeed $v_*(m)\ge1/3-m$ whenever $7/24<m<1/3$, as both endpoints then stay above one third for smaller $v$. Taking $v=m-1/4$ makes the upper endpoint $3/8$ with $g=2$ and the lower endpoint strictly below $1/3$. There $g(x)<2$ since $F(x)\le4/3$. The last bound follows by grouping the binary distance series in pairs and using $2\operatorname{dist}(x,\mathbb Z)+\operatorname{dist}(2x,\mathbb Z)\le1$. These two bounds meet at $1/24$ in the limit. At $7/24$ the published proof still works up to $1/8$.

Moreover $v_*(m)\to0$ as $m\uparrow1/3$, and $v_*(1/3)=0$. Put $a=(1-m)/2-1/3>0$, and choose the smallest $b=1/(6\cdot4^j)>2a$ with integer $j\ge0$, for $a$ sufficiently small. Then $b\le8a$. Take endpoints $1/3+2a-b$ and $1/3+b$. Their profile sum is strictly less than four and their separation is at most $14a$. At $a=0$ the same construction works for arbitrarily large $j$. [Rational scalar replay](scalar.txt)

## Reproduction

Build [cube.cpp](cube.cpp) with [quotient.hpp](quotient.hpp) beside it. The tests use integer arithmetic and a single thread. The scalar check uses rational arithmetic.

```sh
g++ -O3 -std=c++17 -Wall -Wextra -pedantic cube.cpp -o /tmp/frankl-b-cube
/tmp/frankl-b-cube | diff - five.txt
/tmp/frankl-b-cube --linear | diff - linear.txt
for i in 1 2 3 4 5 6; do /tmp/frankl-b-cube "$i" || exit 1; done | diff - six.txt
python3 -IB scalar.py | diff - scalar.txt
python3 -IB reflections.py | diff - reflections.txt
python3 -IB search.py | diff - search.txt
```
