# A common order constraint for five and six edges

Computer-assisted research draft for independent review, 23 December 2026.

**Claim.** Suppose a strict counterexample with at most 600 members exists. Minimize its size and then its ground size. If this normalized minimum has sixteen columns, it has **597 or 599 members**. The [seventeen-column argument](../seventeen/README.md) excludes more columns and the [579-set proof](../six/README.md) gives the lower bound. On fifteen columns all eleven odd sizes from 579 through 599 remain open here.

We check $579\le m\le595$ with at least sixteen columns in one calculation. Use the [sixteen-column argument](../sixteen/README.md) including the same dimension adjustment, weight caps, high-bit tests, earlier mathematical reductions and directed rounding, with upper endpoint 595 throughout. We replace the patch and comparison list, starting from the same 1,302 boxes. Code 45 below is needed on 18 of the resulting 1,355 boxes.

## Four ordinary bases

Fix a point $i$. Write $P$ for the lower endpoints of complete edges in direction $i$, so $A\in P$ means $i\notin A$ and both $A,A+i$ occur. The maximum of $P$ is the omission mark $M_i$, the union of all members missing $i$. All other bases are ordinary rows by the [edge-price lemma](../../finite501/Frankl-edge-shape.md#two-extra-sources-of-information). Write $r=|P|\ge5$.

Put $D_0=(m-1)/2$, $\delta_x=D_0-\deg(x)$ and $j_x=|\{E\in P:x\in E\}|$ for $x\ne i$. Let $w=w_i$ and $s$ be the simplex score, so $s(M_i)=1-w$. Write
$$
 \sigma=\sum_x w_x\delta_x.
$$
If $r=5$ or $6$, there are four distinct ordinary bases $A,D,B,C$ such that
$$
  s(B)+s(C)-\tfrac12(s(A)+s(D))+\tfrac12\sigma \ \ge\ 1-w. \tag{1}
$$

Use [splitting the minimizers](../../full-conjecture/projection/five-edges.md#2-splitting-the-minimizers). Its projection hypothesis holds by minimality. For $d=\min_{x\ne i}(\delta_x+j_x)$ we have $2\le d$ and $2d+1\le r$, hence $d=2$. Every minimizer has $j_x=2$ and $\delta_x=0$. Take a minimizer $y$. Only $B=B_y$ and $M_i$ among the bases contain $y$. The splitting argument supplies a point $z\in M_i\setminus B$ with $\delta_z+j_z<r-2$ and every base missing $z$ contained in $B$. Since $j_z\le r-3$, at least three bases miss $z$.

Let $C_*$ be the union of the bases missing $y$. This is a base by closure, and all ordinary bases besides $B$ are contained in it.

* If $C_*$ contains $z$, set $C=C_*$. Choose two bases $A,D$ missing $z$ besides $B$. They lie in $B\cap C$, and $B\cup C=M_i$ since it is a base containing both $y,z$. Inclusion-exclusion gives (1) even without $\sigma$.
* If $C_*$ misses $z$, then $C_*\subseteq B$. Every point of $M_i\setminus B$ occurs on exactly one base. Thus it is not a minimizer and its deficit is at least two. In particular $\sigma\ge2(1-w-s(B))$. Among the ordinary bases besides $B$ choose $C$ of largest score and any two others $A,D$. Now $s(C)\ge(s(A)+s(D))/2$, proving (1).

## Using the degree deficit

The slack $mD_J$ in the [price calculation](../../finite521/manuscript/main.tex) contains $t\sigma$ in addition to the mark and ordinary-row allowances. Indeed, writing $U$ for the uniform law, the calculation uses $mt\mathbb E_U s\le tD_0$, with difference exactly $t\sigma$. Only the separate bounds on $J$ are used in the ordinary-row and mark charges. In code 45 we verify $t\ge9/4$. Thus each of at most six charged directions can use $3\sigma/8$, even when the same points supply the deficit in several directions.

Let $E$ denote the ordinary edge price in units of $m$ times the gain, including its share of ordinary-row slack. For a weight interval with upper endpoint $u$, let $A_0,A_+,A_-$ be lower bounds for $E,E+3s/8,E-3s/4$, respectively. In addition to the mark edge, use
$$
 \min\{6A_0,\ \max(4A_0,2A_++2A_-+3(1-u)/4)\}.
$$
For five or six edges apply (1) with multiplier $3/4$, using $A_+$ on $A,D$ and $A_-$ on $B,C$. Extra edges can be discarded since their actual prices are nonnegative. For at least seven edges use six ordinary bases.

## Selecting and pricing the low bits

Use the [six-bit proof](../six/README.md#selecting-the-bits-charged-to-edges) on the lightest twelve of thirteen points outside the initial list. Write $\gamma$ for the required gain after the empty correction and $H$ for the improved high-bit bound at threshold .018. With no low selection the same middle and two-witness tests on a lightest bit suffice. Otherwise build the suffix backwards, choosing a lightest eligible bit each time. Removing conditioning can only increase conditional entropy, so the weights in selection order are nondecreasing.

With exactly one low selection its target is $\max(H,\gamma-5H)$. With at least two, the first two each target $\max(H,(\gamma-4H)/2)$ and the rest target $H$. Round targets up on the integer grid. These payments and the unselected baselines sum to at least $\gamma$ in either case.

For a weight bin with upper endpoint $u$, use $\min((j+1)u,.858)$ for the total selected weight through this step, with $j=0$ for the first, $j=1$ for the second and $j=5$ thereafter. Indeed every previous selection weighs at most $u$ and the total is at most $6/7$. Use the same $j$ as the maximum number of earlier selections in the slope test. Each bit pays its target directly or has a verified slope $c$ with $\Delta\ge cb$.

For the latter bits use seven eighths of the slope estimate and one eighth of the definition of $\Delta$. This gives input coefficient $(7c-\lambda)/8>0$, checked with directed rounding. Apply the [joint output calculation](../../finite501/stages/451/README.md#2-joint-output-entropy) to the charged subset with entropy coefficient $1/8$. For output masses $a$ and reference masses $v$ in a fibre the divergence sum plus one eighth of the unnormalized entropy is at least
$$
 \sum_i v_i-\|v\|_{8/7}.
$$
This follows by normalizing the proportions of $a$ and comparing them to probabilities proportional to $v_i^{8/7}$, then minimizing over the total mass. The same telescoping over the bits gives a discount of at least $\sum_{j=0}^{k-1}.917^j/k$ since $2(.917)^8<1$. Use $k=1$ for the single selection and $k=6$ otherwise, also dividing ordinary-row slack by $k$. The [edge table](ordered.py) encloses the norm drop on the inherited grid with integer seventh and eighth roots and lower chords. All other rounding follows the preceding calculation.

## Replay

Use the prerequisites of the [sixteen-column calculation](../sixteen/README.md#replay). The [checker](run.py) reads its own [patch](patch.json) and verifies all seven [signed comparisons](extra.json), including the six previously used. Run from this directory with assertions enabled and Python 3.10 or newer.

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB run.py ../frontier 8 | diff -u replay.txt -
~~~
