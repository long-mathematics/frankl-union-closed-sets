# A 601-set bound with at least thirty distinct incidence columns

Computer-assisted research draft for independent review, 14 December 2026

**Proposed result.** Count the empty set when present. For a finite union-closed family of distinct sets with nonempty union in which every point occurs in strictly fewer than half the members, let $d$ be the number of distinct nonzero incidence columns. If $d\ge30$, the family has at least **601 members** and the third largest degree among those columns is at least **300**.

This leaves $15\le d\le29$ in the unrestricted 601-set problem. There is no hypothesis that the given family is a minimum.

## Three checks for the whole size interval

The [501-set calculation](https://github.com/long-mathematics/frankl-union-closed-sets/tree/9e1a276f876c5bf62be0746a54cedaa12193889a/research/finite501) excludes all sizes through 500. We assume its inputs and reductions. Merge equal nonzero columns. If a strict failure has even size at most 600, delete a minimal member. At odd size, if the empty set is absent, replace a minimal member by the empty set. These operations preserve union closure and strict failure. They also preserve all columns as distinct and nonzero. Indeed, the top survives. If removal of $A$ merged two columns $x,y$ with $x\in A$ and $y\notin A$, joining $A$ to any row missing $y$ would have to give $A$, the only row through $x$ missing $y$. Thus every row missing $y$ is contained in $A$, contradicting minimality of $A$ because more than half the rows miss $y$.

For the resulting odd size $m$ between 501 and 599, use the [401-set proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/9e1a276f876c5bf62be0746a54cedaa12193889a/research/finite401/README.md), Sections 2–4 up to formula (4). Use its quadratic tilt and the continuous comparisons of the 501-set proof, including the signed and Gram improvements. Use the basic gain of the initial bits. None of the checks uses final-coordinate gains, a five-edge condition or a minimality hypothesis.

In each stage choose the indicated number of distinct omission witnesses. These are the unions of all members missing a specified point. Each is proper and nonempty. Two equal witnesses would imply equal incidence columns since each of the two omitted points would be absent whenever the other is absent. The sum of their score deficits is at most one by the maximal-column support of the optimizing weights.

| Marks | Dimension bound used | Tested boxes | Empty boxes | Boxes using powers |
|---:|---:|---:|---:|---:|
| 34 | None | 1,543 | 57 | 0 |
| 31 | 33 | 1,559 | 63 | 209 |
| 30 | 30 | 1,662 | 73 | 567 |

The first stage works for any $d\ge34$, so every remaining case has $d\le33$. For the second stage pad to dimension 33 and apply the [avoidance moment calculation](https://github.com/long-mathematics/frankl-union-closed-sets/blob/9e1a276f876c5bf62be0746a54cedaa12193889a/research/finite501/stages/433/README.md) with denominator 32. This rules out $31\le d\le33$. The third uses denominator 29 and excludes $d=30$.

Each tree partitions the same region in the tilted marginal $p$, normalizer $h$ and second moment $W$. The third tree bisects all three coordinates of six boxes, giving 48 half-grid leaves. The verifier minimizes the size term on the full real interval, with the same directed bounds as the 501-set proof. In particular the first stage forbids power coefficients by checking vector length. All stages may use the empty-output divergence. Write $P$ for the price polynomial including the selected exponential or power terms. The empty output has rescaled mass $z=m\Pr(Z=\varnothing)=1/(mh^2)$ and reference value $v=\exp(P(0))$. For every $t\ge0$,
$$
 z\log(z/v)-z+v \ \ge\ (1-e^{-t})v-tz .
$$
Use a lower bound on $v$, bound $z$ above by $1/(501h_-^2)$, take the maximum for $t=0,.1,\ldots,3$, and divide by 599. This is a valid lower bound on the available entropy gain since the maximum is nonnegative. Of the three trees, respectively 2, 194 and 205 leaves use this option.

## Trimming without losing a column

Here is a strengthening of the [425-set trimming argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/9e1a276f876c5bf62be0746a54cedaa12193889a/research/finite501/stages/425/README.md#5-consequences-without-minimality).

In a separating family pick a point $z$ of maximum degree and a nonempty member $B$ missing it. Choose $x\in B$. There exists a member containing $z$ but missing $x$, since otherwise $x$ would have strictly greater degree. Choose an inclusion-minimal such $A$. This member is minimal among all members through $z$, so removing it preserves closure. It is proper, so the top survives.

If this deletion merges columns $u,v$, orient them so $u\in A$ and $v\notin A$. As above every member missing $v$ lies in $A$. Only $A$ can then contain $z$ without $v$, by minimality among members through $z$. Hence
$$
 \deg z\le\deg v+1=\deg u\le\deg z .
$$
Equality forces the entire column of $v$ to lie in the column of $z$. But then $B$ misses $v$ and must lie in $A$, contradicting $x\in B\setminus A$.

More generally, fix an integer $c\ge1$. If a separating family has $m$ members and
$$
 E=\sum_i(\deg i-c)_+\le m-2c-1,
$$
we can trim to a separating strict failure on the same ground with exactly $2c+1$ members. While $E>0$ a maximum-degree point has degree at most $c+E\le m-c-1$, so at least $c+1$ members miss it, including some nonempty one. The preceding deletion reduces $E$ by at least one, preserving the displayed inequality. Once the degrees are at most $c$, ordinary minimal deletions reach size $2c+1$ and preserve separation as in the first section.

Take $c$ equal to the third largest degree of a strict failure. The two largest degrees sum to at most $m-1$, giving precisely the required excess bound. When $d\ge30$, the trimmed family must have at least 601 members by the three stages, so $c\ge300$.

## Reproduction

Check the prerequisite [501-set verification](https://github.com/long-mathematics/frankl-union-closed-sets/blob/9e1a276f876c5bf62be0746a54cedaa12193889a/research/finite501/README.md#reproduce-the-calculation) separately. This extension pins the four inherited inputs. From this directory with Bash and Python 3.10 or later, leave assertions enabled and run

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py 12 | diff -u replay.txt -
python3 -IB trimming.py | diff -u trimming.txt -
~~~

The replay uses only the standard library. SciPy and HiGHS were used for discovery. The separate trimming test exhausts 23,208 choices in the deletion lemma across the 4,959 nonempty union-closed families on a fixed four-point ground, restricting to separating families with all four points used. The proof above gives the general result.
