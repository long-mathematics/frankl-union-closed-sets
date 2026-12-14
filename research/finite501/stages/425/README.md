# Two final coordinates and a proposed 425-set bound

[501-set proof and replay guide](../../README.md) · [Stage log](replay.txt)

Research draft for independent review, 13 December 2026

**Theorem.** Every finite union-closed family of distinct finite sets with nonempty union in which each point occurs in strictly fewer than half the members has at least **425 members**. The empty set counts if present.

**Further restrictions.** Suppose there is a failure of size at most 500. Minimize its size, then the number of points, and normalize to contain the empty set. The following are necessary conditions on that minimum.

| Odd size | Maximum number of points |
|---|---:|
| 425–429 | 15 |
| 431–439 | 16 |
| 441–449 | 17 |
| 451–459 | 18 |
| 461–469 | 19 |
| 471–479 | 20 |
| 481–499 | 21 |

Without minimality, every failure through size 500 has at most 25 distinct nonzero columns. The third-largest degree is at least 212 at every size, and at least 250 with 28 or more distinct nonzero columns. See §5. Neither statement excludes all families on fifteen points or proves the general 501-set bound.

The proof extends the [401-set calculation at commit 0627682](https://github.com/long-mathematics/frankl-union-closed-sets/tree/0627682bf65b690c6fbf98aa0209867e76c157a8/research/finite401). That proof, including its external inputs, is a prerequisite. Use its corrected weighted chord verifier and the definition of $D_J$ that subtracts $tE_U S$. The new argument controls the effect of hiding two coordinates together. When an edge only becomes visible after forgetting a second bit, one possible cause is a two-point fibre consisting of 00 and 11. Too many such fibres in different directions force genuine edges by union closure. This makes it possible to charge two directions to the same entropy estimate.

## 1. Setting and reduction

Use the normalization and notation of §§1–4 of the 401-set proof. Equal columns can be merged. Deletion reduces an even minimum, and replacing a minimal member by the empty set when necessary preserves failure and the top. Thus a minimum through 500 would have odd size $401\le m\le499$ and at least fifteen points by the fourteen-point theorem. The projection and deletion argument in §2 of the earlier proof gives at least five edges in every direction. This last assertion uses minimality over all sizes and grounds.

Recall the weights $w_i$ on points, supported on maximal columns and summing to one. A row's score is $s=\sum_{i\in A}w_i$. Under the tilted input law $\nu$ its mass is $F(s)/(mh)$, where $F(s)=\exp(-1.45s-3.5s^2)$ and $h$ is the uniform mean of $F$. Let $X,Y$ be independent inputs, $Z=X\cup Y$, $p=E_\nu s$, $q=1-p$, $W=E_\nu s^2$, and $\lambda=\phi q$ for the golden ratio $\phi$. Every bit has absence probability $q_i\ge q$, with equality at active bits of positive weight. Entropies use natural logarithms. Write
$$
 G=H(Z)-\lambda H(X),\qquad G_I=H(Z_I)-\lambda H(X_I).
$$
The first list $I$ consists of one to three active bits, with repetitions allowed. The task is to prove $G^\#\ge G_I+\gamma$ uniformly in $I$, where $G^\#=G+R+D_J$ includes the output divergence and unused price allowance from §4.1 of the earlier proof. The pair and triple comparisons then apply unchanged. The choice of the last coordinates may depend on $I$.

In any reveal order starting with $I$, let $b$ and $b'$ be the conditional entropies of a subsequent bit given its preceding input and output histories, respectively. Let $d$ be the input probability of histories on which absence is certain. By (7) of the earlier proof, the increment satisfies
$$
 \Delta=b'-\lambda b\ \ge\ (2-\phi)d b\ \ge\ .381d b. \tag{1}
$$
The same proof works at every position. Condition on the two independent input histories, apply the binary inequality of [Chase and Lovett, Corollary 3.2](https://arxiv.org/pdf/2211.11689), and retain the surplus on pairs of histories where absence is certain for one input. All increments are nonnegative.

## 2. Selecting two directions

For the new correction require $.370\le p\le.406$. On fifteen points also require $H(X)=\log(mh)+1.45p+3.5W\le5.878$. The checker imposes the latter condition whenever it uses just fifteen marks. With at least sixteen points it suffices that $m\le499$.

**Selection lemma.** For each $I$, either $G-G_I\ge.00561$ or two distinct bits outside $I$, each of weight at most $.285$, can be revealed in the final two positions with
$$
 d_{\rm penultimate}\ge.440,\qquad d_{\rm final}\ge.514.
$$
For final weight at most $.150$ the second bound improves to $.549$.

Assume $G-G_I<.00561$. Take twelve points outside $I$ if using fifteen marks, or thirteen when using at least sixteen marks. Write $b_i=H(X_i\mid X_{-i})$ for the input entropy with $i$ last. Call a chosen point low if $b_i+2.7w_i<.767$. Let $k$ be the number of low points and $U$ the sum of their weights. The chain rule gives
$$
 2.7U \le C_k=5.220+2.7-(12-k)\,.767. \tag{2}
$$
In fact one can add the joint entropy of any subset of low bits conditional on all other bits to the left. To see this, reveal $I$ first, then the other bits leaving that subset for the end. Each chosen non-low bit contributes at least $b_i$. Use total weight at most one and $H(X_I)\ge H_2(p)>.658$. For thirteen chosen bits the corresponding constant is at most $\log499-.658+2.7-(13-k)\,.767<C_k$. If all thirteen are low simply use twelve of them and $U\le1$ in the argument for $k=12$.

Define $\mathcal H(a,b)=(a+b)\log(a+b)-a\log a-b\log b$, and let
$$
 r(t)=e^{-8.45t+3.5t^2},\qquad f(t)=\mathcal H(1,r(t)),\qquad Q=.594 .
$$
For an increase in score by $t$ the tilted mass ratio is at least $r(t)$ since the final score is at most one. Thus a complete $i$-edge contributes at least $f(w_i)$ times its lower input mass to $b_i$. Write $e_i=b_i/f(w_i)$. With $i$ last we have $d_i\ge q_i-e_i$. Every low point has $w_i<.285$ and $b_i<.030$. Indeed $b_i\le H_2(p)<.678$ and on
$$
 .030\le b\le\min(.678,.767-2.7w)
$$
the checker verifies $.381 b(Q-b/f(w))>.00561$, contrary to (1). It partitions $w$ into 2,850 intervals of length $.0001$, uses the decreasing $f$ at the right and the upper bound on $b$ at the left, and tests the two endpoints by concavity in $b$. This also gives $d_i>.514$, or $>.549$ for $w_i\le.150$.

### 2.1. What a hidden coordinate can conceal

Suppose no ordered pair of distinct low points gives the desired conclusion. For any such pair $i,j$ let $i$ be penultimate, $j$ final, and let $D$ be the probability of input rows missing $i$ whose history outside $i,j$ also admits an $i$-present row. Thus $d=q_i-D<.440$. Let $L_{ij}$ be the set of base rows missing both bits for which exactly 00 and 11 occur in their two-bit fibre, and let $l_{ij}=\nu(L_{ij})$.

Every row counted by $D$ is either a base in $L_{ij}$ or a lower endpoint of an $i$- or $j$-edge. If $j$ is present, union with a witness through $i$ gives an $i$-edge. When both are absent, either single addition gives an edge, and in their absence the witness has both bits. Consequently
$$
 D\le l_{ij}+e_i+e_j,\qquad
 b_{i\mid -ij}:=H(X_i\mid X_{-ij})\ge b_i+l_{ij} f(w_i+w_j).
$$
The second statement follows by conditioning further on $j$ off the diagonal fibres. On the diagonal fibres the fully conditioned entropy vanishes and the projected entropy is bounded by the two-row ratio from below.

Set $t=w_i+w_j$. Since $f$ decreases, $b_{i\mid -ij}\ge (D-e_j) f(t)$. Adding the increments in (1), using $d_j>d$ and $b_j=e_j f(w_j)$, yields
$$
 .00561>G-G_I\ge .381\,dD f(t). \tag{3}
$$
Also $H(X_i,X_j\mid X_{-ij})\ge D f(t)$.

For each upper bound $t_+\le.410$ in thousandths the checker chooses $\epsilon(t_+)\le.154$ with
$$
 .381\epsilon(Q-\epsilon) f(t_+)>.00561 .
$$
The value $.154$ always works. Since $Q-.154=.440$, concavity excludes all $d$ between $\epsilon$ and $.440$ in (3). Hence
$$
 D\ge Q-\epsilon(t_+),\quad
 l_{ij}\ge q_i-\ell(x,y),\qquad
 \ell(x,y)=\epsilon(x+y)+.030/f(x)+.030/f(y), \tag{4}
$$
where $x,y$ are upper bounds for $w_i,w_j$ and $t_+=x+y$. If $x+y>.410$ use the trivial $\ell=1$ instead.

For $k\le1$ (2) is impossible. Starting with $U\le\min(1,C_k/2.7)$, the two lightest low points have combined weight at most $2U/k$. Round this upper bound up to a thousandth $t_+$, checked to be at most $.410$. Add their joint entropy lower bound $(Q-\epsilon(t_+)) f(t_+)$ to the left of (2) and update the upper bound on $U$, rounding up to a thousandth. Six iterations suffice. The case $k=2$ is impossible. The bounds for $k=3,4,5$ are $.238,.593,.896$ respectively. For $k\ge6$ the remaining argument needs only $U\le1$ and uses at most twelve points.

### 2.2. Intersections of diagonal fibres force edges

For distinct low points $i,j,k'$ consider $A\in L_{ij}\cap L_{ik'}$. Two present rows are $A+i+j$ and $A+i+k'$, where $+$ denotes adjoining points. Their union gives an edge in direction $k'$ with lower endpoint $A+i+j$. For fixed $i,k'$ these lower endpoints are disjoint as lists for different $j$. Otherwise the same lower endpoint $B$ would give two base rows $B\setminus\{i,j\}$ and $B\setminus\{i,j'\}$. Their union $B\setminus\{i\}$ is forbidden by the first diagonal. Within a fixed list the map is injective.

Let $x,y,z$ bound $w_i,w_j,w_{k'}$ from above and $z_0$ bound $w_{k'}$ from below. Both diagonal events require absence of $i$, so the intersection has probability at least $Q-\ell(x,y)-\ell(x,z)$. The score after adding $i,j$ is at most $1-w_{k'}$. The resulting contribution to $b_{k'}$ is at least
$$
 T(x,y;z_0,z)=
 [Q-\ell(x,y)-\ell(x,z)]_+
 r(x+y)\exp(7(x+y)z_0) f(z). \tag{5}
$$
Indeed the mass ratio at score increase $t$ is at least $r(t)\exp(7tw_{k'})$. This lower bound decreases with $t$ in the ranges used. Formula (5) may be summed over $j$ with $i,k'$ fixed.

Here is the entire weight check in forest.py. Number the $k$ low weights in increasing order. In units of $.001$, let $M$ be their total upper bound above. Take the first two weights in $[a,a+1]$ and $[b,b+1]$, where $0\le a\le M/k$ and $a\le b\le\min(285,(M-a)/(k-1))$. Weight number $s\ge3$ has upper bound
$$
 u_s=\min\left(285,\left\lceil\frac{M-a-(s-2)b}{k-s+1}\right\rceil\right).
$$
Convert arguments back to actual weights by dividing by 1,000. Test (5) with $i=1,j=2,k'=3$ and bounds $(a+1,b+1;b,u_3)$. If needed, test its sum for $i=1,k'=2,j=3,\ldots,k$ with bounds $(a+1,u_j;b,b+1)$. At least one lower bound is strictly greater than $.030$ in each box. This contradicts the low-point bound and proves the selection lemma. The reported minimum for each $k$ is the least successful lower estimate in the checker, in units of $10^{-16}$.

## 3. Using both directions without spending the divergence twice

Fix a box with $p\ge p_-$ and $h\le h_+$. For the selected order, use either the large gain $.00561$ or the two bounds $d\ge d_*$ from the lemma. Put
$$
 \alpha=\frac{9(.381)d_*-\phi(1-p_-)}{10}.
$$
By taking nine tenths of (1) and one tenth of the exact increment, we obtain $\Delta\ge\alpha b+b'/10$. Use this only with $\alpha>0$. Both input and output conditional entropies are bounded below by their versions conditioning on all other bits. Thus we can use genuine complete edges in both directions, including the penultimate direction.

Write $P$ for the output price of the earlier calculation and $Y(s)=e^{P(s)}$ in this section. For a single direction consider each complete edge with scores $s,s+w$ and output reference masses $u=Y(s)/m$, $v=Y(s+w)/m$. For output masses $a,b$, let $D(a,u)=a\log(a/u)-a+u$. The same two-variable minimization as in the 401-set proof gives
$$
 \frac{D(a,u)+D(b,v)}2+\frac{\mathcal H(a,b)}{10}
 \ \ge\ \mathcal B(u,v):=
 \frac{u+v-(u^{5/4}+v^{5/4})^{4/5}}{2}.
$$
At fixed total the minimizing proportions are $u^{5/4}:v^{5/4}$, and the minimizing total is the displayed norm. Complete edges are disjoint in a fixed direction. Each direction uses just half of $R$, so shared output rows are allowed.

Use $J,c_2,r$ in the notation of (4)–(5) of the 401-set proof, with $r$ here the nonnegative mark price. The chosen omission witnesses can include both $M_i$ and $M_j$. Since they are distinct, the unused allowance $mD_J$ includes the sum of their two nonnegative credits $c_2+rw-J(1-w)$. Define
$$
 C(s,w)=\mathcal B(Y(s),Y(s+w))+
 \alpha\mathcal H(F(s)/h_+,F(s+w)/h_+).
$$
Each direction has the edge at its omission witness and at least four others. Thus $m(G^\#-G_I)$ is bounded below by the sum over the two directions of
$$
 c_2+rw-J(1-w)+C(1-w,w)
       +4\min_{0\le s\le1-w}C(s,w). \tag{6}
$$
For the required gain $\gamma<.00561$, the checker requires (6) to cover at least $.46m_{\max}\gamma$ and $.54m_{\max}\gamma$ respectively. It verifies these separately for all weights up to $.285$. In the last direction the lower bound $.549$ replaces $.514$ on intervals wholly below or at $.150$.

The interval subdivision and chord interpolation are those of §5.1 of the 401-set proof. The new price $\mathcal B$ is symmetric, homogeneous, concave and nondecreasing in each coordinate by the norm formula. At $(1,t)$ the checker rounds up the fourth root for $t^{5/4}$, then rounds up the fifth root for the power $4/5$, and rounds the half difference down. The input term and unused mark credit use the same directed bounds as before.

## 4. Replay and conclusion

The ordinary, pair and triangle comparisons, envelope interpolation, tilt and size minimization are the ones in the 401-set proof. The files bounds.py, rates.json and lines.json are identical to those at commit 0627682. The extension checks their digests and takes the forty earlier continuous comparisons as inputs. For the one-coordinate alternative only the selection constants need changing. Since $\log499<6.213$ and $H_2(p)>.6589$ on $[.370,.410]$, some remaining point has $b_i+4.50w_i<.838$ by averaging over at least twelve. Thus $w_i<.187$. The 1,870-interval test in single.py verifies the same $.0044$ surplus for $b_i\ge.022$ and the same lower bound $.55$ for the old edge function. For smaller entropy the old proof applies with the larger weight interval and the actual upper size endpoint.

The checker uses one common parameter tree for all seven ranges in the second row below. At every leaf it minimizes the size term over every specified range with its indicated number of marks, and takes the least result. The last-coordinate tests use the largest endpoint across these ranges. The second row relies on the availability of at least sixteen points for the two-coordinate selection. The third row uses neither edge argument. The relevant numbers of marks never exceed the number of distinct columns being assumed.

| Tree | Ordinary or pair | Triangle without final correction | One final bit | Two final bits | Empty boxes |
|---|---:|---:|---:|---:|---:|
| 15 marks, 401–423 | 93 | 318 | 204 | 373 | 59 |
| 16–22 marks, 425–499 as in the table above, one more mark than its maximum | 95 | 339 | 229 | 359 | 61 |
| 26 marks, 401–499 | 88 | 1,455 | 0 | 0 | 57 |

The first tree contradicts the existence of a minimum through 424, proving the stated lower bound. The second contradicts a minimum with more points than the table allows. For the last tree, merge equal nonzero columns of a proposed odd failure containing the empty set. Each of its at least 26 distinct columns has a different nonempty proper omission witness, and the tilt and mark estimates need no minimality. The third tree therefore gives the separate conditional exclusion.

For the additional checks use Python 3.10 or later with assertions enabled. No solver is needed. Run in Bash from this directory.

~~~sh
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py 8 | diff -u replay.txt -
~~~

The optional argument is the number of workers. The [prerequisite verification](https://github.com/long-mathematics/frankl-union-closed-sets/tree/0627682bf65b690c6fbf98aa0209867e76c157a8/research/finite401) includes the continuous comparison checks. To check those from scratch run its full replay separately. The supplementary diagnostics here check 1,001 norm prices with decimal arithmetic and the combinatorial implications on all 4,959 nonempty union-closed families on a fixed four-point ground. They are separate from the proof by directed integer bounds.

## 5. Consequences without minimality

**Every failure through 500 members has at most 25 distinct nonzero columns.** Merge twins first. Deleting an inclusion-minimal member $A$ of a strict failure of size at least 425 preserves all distinct nonzero columns. The top survives, so none vanishes. If columns $x,y$ became equal with $x\in A$, $y\notin A$, then $A$ would be the only member containing $x$ without $y$. For every $B$ missing $y$, closure gives $A\cup B=A$. All such $B$ would be contained in $A$, contradicting minimality since more than half of the members miss $y$. Thus one may delete a minimal member at even size and, at odd size without the empty set, replace a minimal member by the empty set. Each operation preserves strict failure and closure. Apply the 26-mark exclusion to the resulting odd family.

**Degree feedback.** Write $d_1\ge d_2\ge\cdots$ for the degrees of distinct nonzero columns. Every failure has $d_3\ge212$. With at least 28 distinct nonzero columns one even has $d_3\ge250$.

To prove this, adapt the [trimming argument in the 401-set paper](https://github.com/long-mathematics/frankl-union-closed-sets/blob/0627682bf65b690c6fbf98aa0209867e76c157a8/research/finite401/manuscript/main.tex). Put $c=d_3$. While a point $z$ has degree greater than $c$, remove a member $A$ minimal among those containing it. Closure survives since any representation of $A$ as a union would use a proper subset containing $z$. The total excess above $c$ decreases at every deletion. Since $d_1+d_2<m$, at least $2c+1$ members remain when all degrees are at most $c$. Delete minimal members until exactly $2c+1$ remain. This gives a failure, so $2c+1\ge425$.

The columns initially of degree at most $c$ remain nonzero and distinct throughout. No step deletes the top. If two such columns $x,y$ first merged in a deletion through $z$, orient them so that $x$ belongs to $A$ and $y$ does not. As above, all members missing $y$ are contained in $A$. Hence only $A$ contains $z$ without $y$, by the choice of $A$. But at this step $\deg z\le\deg y+1=\deg x\le c$, a contradiction. During the remaining ordinary deletions, more than half the current members miss each point, so the preceding minimal-member argument applies. If the initial number of distinct columns is at least 28, at least 26 survive. The through-500 result forces $2c+1\ge501$.
