# Several erasures and missing lifts

Research draft for independent review, 23 December 2026.

The [one-erasure estimate](../jumps/README.md) cannot simply be iterated with the original mass ratios. Here we count lifts of the projected rows directly. The bound applies to an arbitrary block of erased bits. The [finite tests](replay.txt) below handle one through three erasures on the [same box](../empty-input/cell.json) over $579\le m\le599$. They do not close every branch of that box or change the size bound.

Use the [tilted input law](../README.md#scope-and-dependencies) on a union-closed family, with natural logarithms. Let $E$ be the $r$ erased coordinates and $K$ a set of $k$ other coordinates. Write $b_i$ for the input entropy of bit $i$ given every other bit, $b_i^{(-E)}$ for its entropy given all bits outside $E\cup\{i\}$, and $q_i$ for its omission probability. Set
$$
 L(a,d)=(a+d)\log(a+d)-a\log a-d\log d
$$
with the continuous convention at zero.

## Counting incoming directions

For a projected row $U$ outside $E$ let $Y$ be its nonempty family of lifts, namely the sets $s\subseteq E$ such that $U\cup s$ occurs. Write $d_s$ for the corresponding input masses, $d=\sum d_s$. For each $i\in U\cap K$ the lower row $U\setminus\{i\}$ has masses $a_s$, with total $a$. A missing lift has mass zero. For fixed $i$, summing $L(a,d)$ over these upper rows gives $b_i^{(-E)}$ and summing $\sum_s L(a_s,d_s)$ gives $b_i$.

Mark an incoming direction if some $s$ has $a_s>0$ and $d_s=0$. Choose one such witness per marked direction.

* $Y$ is union-closed. For each witness $s$, the union $s\cup y$ belongs to $Y$ for all $y\in Y$ by joining the lower and upper rows.
* Two witnesses from distinct directions have union in $Y$, since their two lower rows together cover $U$. Hence the witnesses are distinct.

Let $N(Y)$ be the largest possible number of witnesses satisfying these two tests with all witnesses outside $Y$. Any upper bound $B$ on $\sum_U d N(Y)$ bounds the total upper mass charged on marked directions.

For $r\le2$, $N(Y)\le\min_{y\in Y}|y|$. For $r=3$, the bound can fail, but by at most one. Whenever it fails, for each $y\in Y$ there are two other lifts $z$ with $|z\setminus y|\le1$. The [checker](verify.py) loops over all nonempty supports, discards those failing union closure, and enumerates every nonempty subset of possible witnesses satisfying the pair test. It verifies these statements even for supports that never arise in the search.

Suppose every weight in $E\cup K$ is at most $w$, and put $C\ge\exp(8.32w-3.27w^2)$ for $0\le w\le1$. Adding one bit of weight at most $w$ reduces the tilt by a factor of at most $C$, by maximizing the change of $1.78s+3.27s^2$ on the unit interval. Thus at an exceptional support a heaviest lift has two companions of mass at least $1/C$ times its own. The entropy conditional on $U$ is at least $\log(1+2/C)$ by the maximum atom bound. Averaging the minimum rank bound and this correction permits
$$
 B=\sum_{e\in E}(1-q_e)+
 \mathbf1_{r=3}\frac{H(X_E\mid X_{E^c})}{\log(1+2/C)}
 \qquad (1\le r\le3).
$$

## Paying for all other directions

Take $R=(1+C)^r$. On an unmarked direction with $a>0$, let $t=\sum_{s:a_s>0}d_s$. Then $d\le Rt$. Indeed, for any one matched lift $s$ the ratio $d_z/d_s$ is at most $C^{|s\setminus z|}$ by first removing bits and then adding bits. The estimate uses the tilt formula even if an intermediate row is absent. Summing over all subsets gives $(1+C)^{|s|}2^{r-|s|}\le R$.

Choose $u,v>0$, and take $\alpha=\log(1+v/u)$, $\beta=\log(1+u/v)$. The tangent bound $L(a,d)\le\alpha a+\beta d$ pays for every marked direction. On an unmarked one, take the tangent at $(C,R)$ to get
$$
 L(a,d)\le a\log(1+R/C)+Rt\log(1+C/R).
$$
Choose $\eta\ge0$ large enough that for $x=1,C$,
$$
 (\log(1+R/C)-\alpha)x+R\log(1+C/R)\le\eta L(x,1).
$$
Concavity gives the same bound for $1\le x\le C$. Apply it with $x=a_s/d_s$ for every matched lower lift, multiply by $d_s$ and sum. This gives $L(a,d)\le\alpha a+\eta\sum_s L(a_s,d_s)$. For $a=0$ it holds directly. Consequently
$$
 \sum_{i\in K} b_i^{(-E)}\le
 \alpha\sum_{i\in K} q_i+\beta B+\eta\sum_{i\in K} b_i. \tag{1}
$$

## Finite consequence

Use the [low and middle bit comparison](../seven-low/README.md#low-and-middle-bits) including its prerequisites and take all these bits outside the initial list. The middle range can extend from .400 to .440 while preserving the same payment. Indeed the line $(44,50)$ in the [scalar check](../newscalar.py) gives $599b(.044\cdot.594-.050b)>1.07363$ throughout that extension by concavity and the two endpoints. The payment is in units of $1/599$.

Assume the required gain has not already been obtained. If all $b_i^{(-E)}>.440$ then every $q_i\le.616$ for $i\in K$. Otherwise place that bit immediately before $E$. Its increment alone is at least $\phi(q_i-(1-p))b_i^{(-E)}>1.618\cdot.021\cdot.440>8.4214/599$ by the [fixed-entropy proof](../../finite501/Frankl-fixed-entropy.md), since $p\ge.405$.

Suppose every $b_i\le.018$ for $i\in K$. For $r=3$ also assume $H(X_E\mid X_{E^c})\le.054$, automatic for three successive low selections. No entropy cap on $E$ is needed for one or two erasures. Use $u=.616$ and $v=B/k$ with $.406$ per erased point and the indicated .054 allowance. Under the supposition that all projected entropies exceed .440, (1) gives the following contradictory bounds on their average.

| Erased | Other bits | Weight cap throughout | Average upper bound under supposition |
|---:|---:|---:|---:|
| 1 | 3 | .200 | .40597 |
| 2 | 5 | .070 | .43968 |
| 2 | 6 | .180 | .43266 |
| 2 | 7 | .200 | .40930 |
| 3 | 8 | .025 | .43727 |
| 3 | 9 | .095 | .43819 |

Thus if the low selection procedure stops under any of these conditions, at least one middle bit is available. This conclusion concerns the next selection only.

The rational check rounds $C$ upward, uses lower logarithm bounds for denominators and for the subtracted $\alpha$, and upper bounds elsewhere. After reducing to $[1,2]$, the first 20 terms of the inverse hyperbolic tangent series omit at most $2(1/3)^{41}/(41(1-1/9))$ per logarithm. The code allows up to twelve copies of $\log 2$. The exponential tail starting at degree 20 is bounded by twice its first term. The final column uses upward rounding in units of $10^{-5}$.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB verify.py | diff -u replay.txt -
```
