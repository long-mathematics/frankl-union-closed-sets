# The first-level correction for binary pullbacks of ranks six and seven

**Theorem.** Let $f(x)=h(Mx)$ on arbitrarily many uniform binary input coordinates, where $M$ is a surjective binary matrix of rank at most six and $h$ takes values in $\{-1,1\}$. Write $c=\Pr(f=1)\le1/2$ and let $F(c)$ be the ordinary binary edge-isoperimetric profile. Then

$$
I(f)+B(f)\ge F(c)+2c.
$$

The inequality is strict when $c<1/2$ and $B(f)>0$. Constants in affine forms can be absorbed in $h$. This covers all Boolean functions whose nonzero Fourier characters span a space of dimension at most six. It makes no restriction on how many input bits occur in those characters.

## Merging two columns

Let $m$ be the number of columns, $r=\operatorname{rank}M$, and $v_i$ the $i$-th column. The map $y\mapsto M^Ty$ identifies quotient characters with the binary code $C=\operatorname{im}M^T$ in $m$ positions. The corresponding Fourier coefficients are exactly those of $h$. Hence $B(f)$ sums their absolute values over codewords of weight one. The influence is $\sum_i I_{v_i}(h)$, where $I_v(h)=\Pr[h(z)\ne h(z+v)]$ for uniform $z$. These formulas include zero and repeated columns.

Replace columns $v_i,v_j$ by their sum, thereby eliminating one input bit. Suppose that $C$ contains no word supported on exactly $\{i,j\}$ and at most one weight-three word containing both $i$ and $j$. The first hypothesis guarantees that the new matrix is surjective: a lost character would be zero outside $i,j$ and would take value one in both positions. The quotient $h$ and its density therefore remain the same. In the code, replace the two entries by their sum modulo two. Every old singleton remains a singleton. The only possible new singleton is the image of a weight-three word containing both merged positions.

Write $v=v_i$, $w=v_j$. The decrease in influence is

$$
\Delta=I_v(h)+I_w(h)-I_{v+w}(h)\ge0.
$$

For any quotient character $\chi$ taking sign $-1$ on both $v,w$, one has $|\widehat h(\chi)|\le\Delta$. Indeed let $a=h(z), b=h(z+v), c'=h(z+w), d=h(z+v+w)$. Averaging $\chi(z)(a-b-c'+d)/4$ gives $\widehat h(\chi)$. For Boolean signs,

$$
|a-b-c'+d|\le
|a-b|+|c'-d|+|a-c'|+|b-d|-|a-d|-|b-c'|.
$$

For one exceptional corner the two sides are both two. For two equal signs on one diagonal and the opposite signs on the other, the two sides are four and eight. In the constant and adjacent-pair cases both sides are zero. Averaging the right side and dividing by four gives exactly $\Delta$. This proof also covers repeated or zero columns. The possible new singleton costs at most the decrease in influence. **Each permitted merge weakly decreases $I+B$ and weakly increases $B$.**

## Why only two eight-bit cases remain

Choose a full-rank parity-check matrix $H$ with $C=\ker H$, and denote its columns by $p_i\in\mathbb F_2^t$, where $t=m-r$. The parity-check columns span $\mathbb F_2^t$. For distinct $p_i,p_j$, the word supported on $\{i,j\}$ is absent from $C$. A weight-three word containing $i,j$ has third position outside $\{i,j\}$ with column $p_i+p_j$. In particular a distinct nonzero pair with its sum occurring at most once permits the merge above.

Suppose $m\ge8$ and there is no permitted merge. Then $t\ge2$. The nonzero column labels together with zero are closed under addition: the sum of two distinct nonzero labels must be present, or those two columns could be merged. Since the labels span, **every** nonzero vector of $\mathbb F_2^t$ occurs. Each such vector is a sum of two distinct nonzero vectors when $t\ge2$, so every nonzero label must occur at least twice. Consequently

$$
2(2^t-1)\le m=t+r\le t+6.
$$

For $t=3$ this would demand $14\le9$, and the difference increases thereafter. Hence $t=2$, $m=8$, $r=6$. Each nonzero label occurs at least twice and there are at most two zero labels. Up to relabeling the three nonzero vectors, the multiplicities of the zero label and of the nonzero labels are $(0;2,2,4)$, $(0;2,3,3)$, $(1;2,2,3)$ and $(2;2,2,2)$.

If a zero label occurs, one of the nonzero classes has size two. Merge a zero position with one position of that class. The required third label is the same nonzero vector, but the selected position is ineligible as the third position. Exactly one other occurrence remains. This pair admits a merge, eliminating both apparent cases with a zero label.

In the two remaining cases the smallest nonzero class has size two, and there are no zero labels. The row space of $H$ is $C^\perp=\ker M$, the space of translations known to preserve $f$. A linear functional on the check labels can vanish on the smallest class and take value one on both others. Its corresponding period flips every coordinate except those two. The section theorem for an antipodal block with two unrestricted coordinates proves the corrected inequality. Also $B=0$, since a singleton in $C=\ker H$ would require a zero check column. [Section theorem](../../proof/README.md)

Starting from any $m$, perform a permitted merge whenever $m>7$. Each merge lowers $m$ by one and preserves the quotient rank. The process reaches seven or fewer coordinates, or one of the two cases just proved. If the original $B>0$, every reduced function still has positive $B$, so the process necessarily reaches seven coordinates or fewer. Strictness below half then follows from the seven-coordinate theorem. [Seven-coordinate bound](../README.md)

## Rank seven with positive singleton sum

**Corollary.** If $M$ has rank at most seven and $B(f)>0$, then $I(f)+B(f)\ge F(c)+2c$ throughout $c\le1/2$. This corollary establishes the weak inequality at rank seven. Its finite input is the eight-coordinate positive-$B$ bound. [Eight-coordinate result](../eight-residues/)

To prove it, merge as above while $m>8$. If no merge is possible there, $t=m-r\ge2$ and $2(2^t-1)\le m\le t+7$. At $t=3$ this would require $14\le10$, and the gap grows with $t$. Therefore $t=2$, $m=9$ and $r=7$. All three nonzero check labels occur at least twice. If there is a zero label, pair it with an occurrence of any nonzero label occurring exactly twice. There is exactly one eligible third occurrence for that pair, giving a permitted merge. To prevent every such merge would require at least three occurrences of each nonzero label and a zero label, hence at least ten positions. Thus an irreducible nine-position case has no zero label and $B=0$. Positive $B$ survives every merge, so the reduction must reach at most eight positions. Apply the eight-coordinate positive-$B$ bound, padding with ignored coordinates if necessary.

For inputs that start with $B=0$, the three irreducible multiplicity patterns above eight positions are $(2,2,5)$, $(2,3,4)$ and $(3,3,3)$, all without zero labels. In the first two patterns a period flips all but two positions and the section theorem applies. The $(3,3,3)$ pattern is the only irreducible nine-position case left by this argument. A reduction that reaches eight positions with $B=0$ also requires the appropriate balanced eight-coordinate case. [Section theorem](../../proof/README.md) · [Eight-coordinate results](../eight-residues/)

## Exact checks

Run `python3 -B check.py` and compare with [checks.txt](checks.txt). The [checker](check.py) tests the four-corner inequality on all signs, the merge on all Boolean functions of three quotient coordinates with two additional columns in every multiset of directions, and all spanning eight- and nine-position multisets of check columns in two dimensions. The dimension and rank bounds above are mathematical deductions.
