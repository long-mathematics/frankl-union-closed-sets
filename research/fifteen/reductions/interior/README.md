# At most 1,299 members in a normalized minimum on fifteen points

Computer-assisted research draft for independent review, 14 December 2026

**Conditional claim.** Suppose a strict Frankl counterexample exists on at most fifteen points. Minimize its number of members in that class and normalize as in the [six-pattern proof](../six-patterns/README.md). Such a minimum has odd size. The [ambient deletion proof](../host-deletion/README.md) places it at or below 1,379 members. Here a single integer certificate excludes the interval **1,301–1,379**. Together with the [511-member result](../../../finite511/README.md) this leaves 395 odd sizes from 511 through 1,299. There is no resulting upper bound on the minimum on unrestricted ground sets.

## Rank counts inside a member

Assume the hypotheses of the [ambient deletion argument](../host-deletion/README.md) and retain its notation. The ground has fifteen points. All averages below are over uniformly chosen subsets of fixed size, without conditioning on membership. For a present $r$-set $C$, put $N_a=N_a(C)$ for the number of members of rank $a$ contained in $C$, $d=d_C$ for its number of one-point extensions, and $t=N_{r-1}$ for its number of immediate predecessors. Put $s=15-r$. Set counts and class indicators to zero at an absent $C$. In particular, $1_{d=0}$ counts present sets with no extension.

For $0\le j\le s$, define
$$
 Q_j(a,b)=\binom ra\sum_i\binom ai\binom{r-a}{b-i}Z_{r,j}(a,b,i).
$$
This is the expectation of $N_aN_b$ times the indicator that $J(C\cup E)=C$, for $E$ a uniform $j$-set outside $C$. Indeed the factors count ordered pairs of subsets by their intersection. Therefore
$$
 P=Q_0(a,b)=E[N_aN_b],\qquad
 M=s(P-Q_1(a,b))=E[dN_aN_b].
$$
A single outside point changes the maximum precisely when it is marked.

For $5\le r\le13$, $3\le b\le a<r$, $0\le l\le s$ and $u\in\{-1,1\}$, use
$$
 u(M-lP)\le \sum_{j:\,u(j-l)>0} u(j-l)c_b(r)E[1_{d=j}N_a],
$$
and also its version exchanging $a,b$. Here $c_b(r)$ is the inherited rank cap. Drop the negative contributions and bound the other factor by its cap. These are the rows of `cond()`. The masked first moments are the marked partner counts with no outside points, as used in the ambient deletion argument.

## Carry the internal marks through extra deletions

Take $10\le r\le14$, $3\le a<r$ and $1\le j\le s$. In a nested pair of present sets $A\subset C$ of ranks $a,r$, write $v=|D_A\cap C|$ and $f=|D_A\setminus C|$. Count the choices of such a pair and an outside $j$-set $E$ preserving the maximum $J(C\cup E)=C$, for fixed $v$. With $H_p(a,v)$ the joint probability of deletion path $p$ and a present random $a$-subset with $v$ internal marks in its final member, the count is
$$
 \binom{15}r\binom sj\binom ra
 \frac{\sum_{p:\,\mathrm{last}(p)=r} W_{r+j}(p)H_p(a,v)}
 {(15!/(r+j)!)\binom{r+j}r}.
$$
The waiting-time argument applies to any statistic of the final member. The variable for $H_p(a,v)$ has tag 301. An extension of $A$ outside $C$ forces the same extension of $C$ by union closure. Thus $E$ avoids all $f$ such points. An upper bound for the count is
$$
 \binom{15}a\sum_{f=0}^{s-j}\binom{s-f}j\,
 Y(a,v+f,r-a-v,v,a).
$$
Here $Y$ denotes the joint mean per potential anchor in `Yentry`. The last three indices count unmarked additions, marked additions and retained points of $A$. This proves `tagged()`.

## Simultaneous second moments

For each $7\le r\le14$ form the vector of all $N_a$ for $3\le a\le r-2$, the indicators of $d=0,\ldots,s$, and the indicators of $t=1,\ldots,c_{r-1}(r)$. Average its outer product. The rank entries are $Q_0$, and the rank versus extension entries are the masked first moments above. For rank $a$ and predecessor count $v$, the entry is $\binom ra$ times the probability of a present $C$ with $v$ predecessors and a present uniform $a$-subset. This uses tag 321. The remaining entries are zero for incompatible classes or sums of joint class probabilities with tag 310. The result is positive semidefinite because every quadratic form is an average of squares. `interior()` multiplies each matrix by a positive common denominator.

The two linear constructions give 4,416 rows including zero rows. The new eight matrices and these inequalities need no extra variables. The example test independently counts all the matrix entries and evaluates every added inequality on six union-closed families of 100 to 286 members. These examples test the implementation. The counting arguments justify the general restrictions.

## Integer contradiction

Use the same system as in the ambient deletion proof with interval endpoints 1,301 and 1,379. Keep the upper bound of three triples, allowing zero triples in this entire interval. In particular the lower bound of one triple used above 1,379 is absent from the crossed products. All rank, face, pattern, edge and transfer lists are inherited. The additional constraints above bring the total to **380,103 inequalities and 7,858 matrices**.

Every linear row $a_i(x)$ must be nonpositive. Every matrix $G_b(x)$ must be positive semidefinite. The supplied nonnegative integer weights $w_i$ and integer vectors $v$ in the lists $D_b$ therefore imply
$$
 \sum_i w_i a_i(x) - \sum_b \sum_{v\in D_b} v^T G_b(x)v \le 0 .
$$
Expand the left side. The constant plus the sum of all negative nonconstant coefficients is a lower bound because all nonconstant variables are probabilities in $[0,1]$. The integer verifier checks that this lower bound is strictly positive. The calculation uses no objective term. MOSEK provided numerical directions for discovery. Its termination status is irrelevant to the contradiction.

The inherited reductions require separate review. To check the signed sum and both example tests in this directory with Bash and Python 3.10 or later, run

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
python3 -IB test_inside.py | diff -u test_inside.txt -
python3 -IB test_host.py | diff -u test_host.txt -
~~~

Only the Python standard library is required for replay.
