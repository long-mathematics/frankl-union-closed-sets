# Two unpaired omissions and a 557-set lower bound

Computer-assisted research draft, 23 December 2026. Independent review is pending.

**Claim.** Every finite union-closed family of distinct finite sets with nonempty union and all frequencies strictly below half has at least **557 members**. Count the empty member if present. In any such failure the third largest degree among distinct nonzero columns is at least 278, by [trimming](../../finite501/stages/425/README.md#5-consequences-without-minimality).

Assume a failure through 600. Minimize its size, then the number of points, and normalize as in the [551-set proof](../README.md), which we assume together with its prerequisites. The size $m$ is odd, $551\le m\le599$, and the number of points is between 15 and 299. The following four interval checks give the claim and narrow the remaining search.

| Minimum number $n$ of points in the check | Excluded sizes of this minimum from 551 through | Boxes | Boxes using two witnesses |
|---:|---:|---:|---:|
| 15 | 555 | 1169 | 147 |
| 16 | 569 | 1183 | 150 |
| 17 | 583 | 1207 | 159 |
| 18 | 599 | 1302 | 191 |

Thus the only sizes left for this normalized minimum are odd sizes through 599 starting at 557 for 15 points, 571 for 16 points or 585 for 17 points. The statement about dimension concerns the chosen minimum. It does not exclude every larger-dimensional failure through 600 in the presence of a smaller failure. Neither the 601-set nor the 16-point target follows.

## Dimension and suffix selection

Use the notation, master price bound and proof in the parent directory, with $a=551$ and $M$ given by the second column. In the dimension estimate from [finite521](../../finite521/README.md), take $n$ initial marks in the size minimum. Pay the extra dimension cost for $n-15$ points explicitly, retaining denominator 14 in the per-point bound. Use the worse endpoint for the remaining affine adjustment between zero and $299-n$ additional points, just as in the parent. This counts each mark once.

Choose the eight lightest of $n-3$ points outside the initial list. The free-five argument in the parent applies unchanged. For $1\le j\le5$, any $j$ of the eight weigh at most $j/(n-11+j)$, since each of the $n-11$ points left out weighs at least their average. Round these bounds up to thousandths for $t_j$ and use the corresponding $F_j$ of the parent. The edge table uses $t_1$ as the weight limit, allowing the final cell to overhang it.

## Controlling the entropy loss

As before, number the low bits in order of selection from the end. Write $b_j$ for the input entropy at that bit and $H_j$ for their cumulative sum, with $H_0=0$. We improve the bound on ambiguous omissions to
$$
 q_j-d_j\le b_j/F_j+H_{j-1}. \tag{1}
$$
Here $q_j$ is the input omission probability and $d_j$ is the probability of a history forcing omission. Entropies are in nats.

Fix the preceding history with both values possible. Write $u$ for the unnormalized input mass omitting this bit, $v$ for the positive mass, and $\alpha u$ for the largest individual negative row mass. The tilt comparison gives $v\ge\rho_j\alpha u$, where $\rho_j=\exp(-8.32t_j+3.27t_j^2)$. The bit contributes at least
$$
 \mathcal H(u,v)\ge u\mathcal H(1,\rho_j\alpha)\ge u\alpha F_j
$$
by monotonicity and concavity, using $F_j=\mathcal H(1,\rho_j)$. Within the negative branch the remaining suffix has entropy at least $-\log\alpha\ge1-\alpha$. Its weighted contribution $u(1-\alpha)$ comes from $H_{j-1}$ by the chain rule. Summing over the ambiguous histories proves (1).

In equation (3) of the parent replace the loss $\sum b_j H_j/F_j$ by
$$
 \sum_j(b_j^2/F_j+b_j H_{j-1})
 =H_r^2/2+\sum_j(1/F_j-1/2)b_j^2.
$$
The coefficients on the right are positive and nondecreasing since $F_j\le2\log2<2$ and $F_j$ decreases. With fixed sum and the common cap $\theta$, fill the last slots first as in the parent. This maximizes both losses by convexity and rearrangement. Each resulting loss is convex between successive multiples of $\theta$. The endpoint checks, joint entropy collapse and edge charges now apply unchanged. The code uses the first expression with upward rounding for the losses.

## Two witnesses for the last high bit

Fix a point $i$, put $m=2D+1$, and denote the negative section by $N$ and the positive section with $i$ erased by $P$. Put $U=N\setminus P$, $V=P\setminus N$, $W=N\cap P$. The empty row is in $U$ because there are no singletons. The difference $|U|-|V|$ is positive and odd.

* If $|U|=1$, then $V$ is empty, $|N|=D+1$ and all degrees in $N$ are at most $\lfloor D/2\rfloor$. This is a smaller failure.
* If $|U|=2$, then $|V|=1$, $|N|=D+1$ and $|W|=D-1$. Each degree in $N$ is at most $\lfloor(D+1)/2\rfloor$, since the original degree is at least twice that degree minus one. For even $D$ this contradicts minimality. For odd $D$ use the union-closed family $W\cup\{\varnothing\}$ of size $D$ instead. Its degrees are at most $\lfloor D/2\rfloor$ by doubling in the original family.

All the smaller families have nonempty union by their sizes. Thus $U$ has at least two nonempty rows. Take its first two nonempty rows $A_1,A_2$ in order of increasing size. Every subrow in $N$ of a row in $U$ lies in $U$, since otherwise union with its partner supplies the missing partner. Consequently $A_j$ has at most $j$ proper subrows including the empty row. A union producing $A_j$ must use $A_j$, since at most one proper subrow is nonempty.

In the all-high case, with $i$ last, put $f_j=F(s(A_j))$ for the tilt, distinct from the entropy factors above. We have
$$
 d\ge d_0+(f_1+f_2)/(mh_+),\qquad
 m\Pr(Z=A_j)\le (2j f_j+f_j^2)/(mh^2).
$$
The proposed lower bound on $d$ is at most $3/(551\cdot .070)<Q$. For $b\ge .350$ apply the parent's derivative bound and divergence credit separately to the two distinct nonempty rows. Neither row has already been charged, as there are no low bits. The verifier takes a separate minimum over score bins for each $j$. For $b\le .350$ it uses the parent's middle range check. The threshold is chosen to preserve the high-bit bound and, if needed, cover this middle range.

## Integer verification

Use the [parent proof and replay at 3e047dd](https://github.com/long-mathematics/frankl-union-closed-sets/tree/3e047dd1a278929213b73add3c7b4d756e2746a0/research/finite551) including its scalar and fibre lemmas and the previous comparisons. From this directory run the following with Python 3.10 or later and assertions enabled. The worker count 7 can be reduced.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
for n in 15 16 17 18
do
    python3 -IB frontier.py .. 7 "$n"
done | diff -u replay.txt -
```

Run all four checks. The last verifies the ten additional [Gram comparisons](../../finite501/Frankl-gram-triangles.md) for the entire batch, including spare comparisons. The maximum allowed upper endpoint for these checks increases from .449 to .452, still below half as required for the variance estimate. All other Gram hypotheses are checked as before.

The verifier checks the prerequisite manifests and applies explicit replacements to the pinned routines in memory. It refines the 1,153 parent leaves with one patch per interval. Codes 0 and 1 denote direct and comparison passes, 4 uses empty credit, 11 uses the five-bit estimate, and 12 also needs the two-witness estimate. Numerical price selection is outside the proof. The [log](replay.txt) contains the directed integer checks.
