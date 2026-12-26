# Moving rows upwards across a split

Research draft for independent review · 23 December 2026 · [Simultaneous version](simultaneous.md) · [Checks](check.py) · [Research log](../../../../../research/ongoing.md)

Write $c$ for the infimum of the maximum frequency over finite union-closed families with nonempty union. Let $F$ have $m$ distinct members and maximum frequency $p$. We obtain a necessary condition for $p$ to be close to $c$. Use natural logs unless specified.

Split the family by whether a row hits a fixed set of points. Suppose a fraction $0<r\le1/2$ hits it. If $p\to c$, $m\to\infty$ and $r$ stays bounded below, then **one law of entropy $\ln m-o(\ln m)$ on the hitting side can be reached by moving uniform rows from either side upwards**. Consequently every increasing event of density bounded below meets the hitting side in $m^{1-o(1)}$ rows.

In §4 the ordinary product count detects no loss, yet the entropy loss from transport grows linearly in $\ln m$. A second example has maximum frequency approaching half from above. These are tests of the method. The unrestricted frequency bound is unchanged.

## 1. The cost

Take any partition into nonempty union-closed families $A,B$ such that $A\vee B\subseteq B$, where $\vee$ forms all unions of one member from each family. This includes a split by a hit as above. Put
$$
 r=|B|/m,\qquad q=1-r,\qquad M=q\ln |A|+r\ln|B|=\ln m-h(r).
$$
Here $h$ is binary entropy. Write $U_E$ for the uniform law on a family $E$. Define
$$
 K=\min_\lambda D_{\rm KL}(\lambda\Vert U_B)
$$
over laws on $A\vee B$ reachable from both $U_A$ and $U_B$ by moving mass upwards under inclusion. For each source require a coupling $X\subseteq Z$ almost surely, where $Z\sim\lambda$. Join the couplings conditionally independently given $Z$. The independent union gives feasibility and compactness gives a minimum.

For either input law $\mu$ the constraints are exactly $\lambda(G)\ge\mu(G)$ for all upper subsets $G$ of $F$, meaning subsets closed upwards within $F$. Indeed for any collection of sources the allowable destinations are its upward closure intersected with the output support. The upper inequalities give the fractional matching conditions, sufficient by max-flow min-cut. In particular
$$
 K\ge \ln\frac{|B|}{|A\vee B|},
$$
with equality precisely when uniform counting on $A\vee B$ is reachable from both sources.

## 2. A finite inequality

For $M>0$, $0<r\le1/2$ and any universal lower bound $0<d\le c$,
$$
 \boxed{\qquad rq\big(\ln(q/r)+2K\big)\le (p/d-1)M .\qquad}       \tag{1}
$$
One may use the largest frequency on any set of coordinates distinguishing the rows separately within each side. In particular the splitting bit itself can be dropped.

**Proof.** Apply the [product rate theorem](../../../../../research/full-conjecture/union-products/product-rates.md) to the two uniform laws. Use its upward closures of types on $N$ disjoint copies, denoted $A_N,B_N$. The normalized log sizes approach $\ln|A|,\ln|B|$ and the frequencies converge to the respective uniform marginals, identically at every copy. The normalized log size of $A_N\vee B_N$ approaches $\ln|B|-K$ by the joint coupling description above. The stated projections preserve the counts since the mixed product lies in $B^N$.

Choose $A_N,B_N$ with probabilities $q,r$. Any product of $s\ge2$ choices takes just three possible values by union closure of each factor. Its limiting normalized mean log size is
$$
 q^s\ln|A|+(1-q^s)\ln|B|+(1-q^s-r^s)(-K).
$$
Convergence is uniform in $s$ because only three counts occur. Subtraction from $M$ gives
$$
 (q-q^s)\ln(q/r)+(1-q^s-r^s)K .                                  \tag{2}
$$
This is smallest at $s=2$. For positive minimum the [descent lemma](../../README.md#1-turning-a-gap-for-independent-draws-into-a-finite-family) applied before the limit gives (1). For zero minimum mix with a whole-ground singleton with arbitrarily small fixed positive probability. The one-draw mean scales by its survival probability and all multiple products by at most its square. Apply descent for sufficiently large $N$ and then let the mixing probability decrease to zero.

For $r>1/2$ the same proof on the full ground gives
$$
 2rqK\le (p/d-1)M+q\ln(r/q)
$$
since the first term in (2) is bounded below by $-q\ln(r/q)$. If the resulting lower bound on (2) is negative, use $p\ge d$.

## 3. Expansion into the hitting side

Take $G$ upper in $F$ and set $t=|G|/m$, $x=|G\cap B|/m$. For $t>0$ also $x>0$ since both events contain the top. Put $a=(t-x)/q$ and $b=x/r$. If $a>b$ then
$$
                         K\ge D_2(a\Vert b),                       \tag{3}
$$
by binary data processing and $\lambda(G)\ge a$. This holds for all $G$ with the same law. For any collection $C\subseteq A$ one can take its upward closure, of conditional mass at least $|C|/|A|$ on the missing side.

For $r\le1/2$ a slightly weaker explicit result valid for all $t>0$ is
$$
 \boxed{\quad
 |G\cap B|\ \ge\
 r\exp\!\left(-\frac{q\ln 2+1/\mathrm e}{t}\right)
 m^{\,1-(p/d-1)/(2rt)} .\quad}                                    \tag{4}
$$
Indeed binary cross entropy gives $K\ge a\ln(r/x)-\ln2$ regardless of the ordering of $a,b$. Use (1), $M\le\ln m$ and $x\ln(r/x)\le r/\mathrm e$.

* With $d=c$, if $p\to c$, $m\to\infty$ and both densities stay bounded away from zero, then the intersection has log size $(1-o(1))\ln m$. The entropy statement follows from $H(\lambda)=\ln|B|-K$. Both conclusions hold also for $r>1/2$ bounded away from one.
* At $p\le.425$, $r,t\ge.4$, $r\le1/2$, the exponent in (4) exceeds $.81857$ using [the published bound](https://hexagonmath.org/2612.01607v1) and $.83927$ using the [newer draft](../../../../../research/frequency/core-margin/joint/bands/). The second exponent inherits the draft's review status. The prefactor in (4) matters at finite sizes.

### A finite test

In a hypothetical counterexample of size $m$, let a point have degree $k=\lfloor(m-1)/2\rfloor$. Take its rows as $B$ and let $G$ be **any upper event on at least $k$ rows**, for instance the rows containing another point of degree $k$. The table gives lower bounds for $|B\cap G|$ from (1) and (3).

| $m$ | $k$ | Using $d=.40168055558$ | Using draft $d=.40421009919$ |
|---:|---:|---:|---:|
| 521 | 260 | 13 | 14 |
| 523 | 261 | 13 | 14 |
| 1000 | 499 | 19 | 20 |

For a proposed lower bound $j$, test $a=(k-j+1)/(m-k)$ and $b=(j-1)/k$. Any smaller overlap forces the actual first argument at least this large and the second at most this large. Since $a>b$, the divergence can only increase. The checker verifies strict violation using rational logarithm enclosures. No existence assertion is made at any of these sizes.

## 4. A loss invisible to ordinary counts

On three points write subsets as binary masks with point weights $1,2,4$. Take
$$
 A_0=\{0,1,3,7\},\qquad B_0=\{4,5,6,7\}.
$$
Both are union-closed and $A_0\vee B_0=B_0$. Take $k$ copies of $A_0$ on disjoint blocks as the missing side. Take $k$ copies of $B_0$ and add a common new point to each row as the hitting side. Thus $r=1/2$ and the ordinary mixed product has all $4^k$ hitting rows.

In one block the entropy-maximizing destination on $4,5,6,7$ has masses $(1,2,1,4)/8$. The two transports are given in the [checker](check.py). The log mass in bits equals $-3$ plus the indicators of containing mask $1$ and containing mask $3$. Every feasible output must have expectations at least $3/4,1/2$ for these indicators by domination of $U_{A_0}$. Cross entropy therefore bounds its entropy by $7/4$ bits, attained by the displayed law. For $k$ blocks subadditivity gives the same bound per block, and independent transports attain it. Hence
$$
                  K=k(\ln 2)/4,\qquad 2rqK=k(\ln 2)/8 .
$$

**Near half.** For $n\ge3$ instead take all masks on $n$ points except $1,2$ for $A_0$ and all except $0,4$ for $B_0$. The excluded nonempty masks are singletons, so both are union-closed. The second is upper and the first contains zero, so again the product fills $B_0$. Put $N=2^n-2$. The point of weight $4$ has frequencies $1/2+1/N$ and $1/2$, respectively. Its one-block loss is at least $D_2(1/2+1/N\Vert1/2)\ge2/N^2$ by (3) and Pinsker. In the same $k$-block construction $K\ge2k/N^2$ while the maximum frequency is at most $1/2+1/N$. Taking $k=N^3$ gives both an unbounded loss and convergence to half from above.

## Checks

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The [output](checked.txt) covers all three-point families and binary splits as defined above, explicit rational transports, small products, the second block construction through eight points and the exponent arithmetic and the finite overlap exclusions. The upper cuts test feasibility of uniform counting on the hitting side when the product fills it. The program does not verify the asymptotic argument. See also the [simultaneous theorem](simultaneous.md).
