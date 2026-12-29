# Why the simultaneous-entry test needs a choice of coordinates

28 December 2026 · [Decoding and the sign test](README.md#2-signs-and-simultaneous-changes) · [Arithmetic](obstruction.py) · [Output](obstruction.txt)

The sign test (3) in the decoding note uses the best boundary-to-volume ratio $c_j$ on faces and pays the full surplus $R_i$ on edges with simultaneous changes. It still has the following limitation.

**Proposition.** For every integer $b\ge3$, there are arbitrarily large separating union-closed families with smallest nonempty member of size $b$ in which **all** points have frequency strictly above half, but for **every** coordinate order the right side of (3) is strictly positive whenever $S$ includes any point other than the first of its block. Conversely, every nonempty set of first points succeeds. Thus the largest successful test uses exactly a $1/b$ fraction of the coordinates. One example uses 48 points in 16 triples.

## Construction

Take $k$ disjoint blocks of size $b$ on $n=bk$ points. In the dual take $D_0$ to consist of all unions of blocks. Let $D$ be $D_0$ plus all $n$ singleton rows. This is intersection-closed. Its complements form the claimed union-closed family, with distinct columns thanks to the added rows. Each point occurs in $2^{k-1}+1$ dual rows out of $2^k+n$. Thus its unnormalized dual sign is $2-n$.

Throughout the proof multiply the signs, entry sums and masses in (1)–(3) by $2^n$. Use unit weights and fair coins, and put $w_j=\sum_y u(y)\mathbf1_{F_j}(y)$. Since the shadow is full there is equality in (2). Consequently the right side of (3) equals

$$
-|S|(n-2)+\sum_{j\in S}\left(\sum_{i\in S} B_{ij}-c_j w_j\right).
$$

Each parenthesis is nonnegative by the compression argument. We show that just one nonfirst point $j$ makes its parenthesis larger than $n(n-2)$.

## Behaviour on a block

For $D_0$, the decoder acts separately on each block, even in an interleaved order. On an empty block word no decision is free. On a nonempty word every point except possibly the first is free, since a preceding point of its block is present in the closure and no row can cover that point while omitting the tested point. The first decision in the coordinate order is free exactly when the word has a later one in its block. Thus the weight of a singleton word is $2^{1-b}$ for the first point and $2^{-b}$ for each other point. The total weight of all words on a block is two by the class identity.

On any word hitting at least two blocks, the closure and every free decision are unchanged by passing from $D_0$ to $D$. In fact, whenever the old test had no witness, its query included a point of the tested block. It also included a point of another hit block. Either that block has a point before the tested point, hence in the closure prefix, or its hit is in the suffix. A new singleton cannot be a witness. On a word missing a block, no decision in that block is free, since its closure omits the whole block.

Fix a nonfirst $j$ in block $A$ and put $a=2^{k-1}$ and $e=(n-b)/(2^{n-b}-1)$. Always $w_j\le a+1$ since a free decision requires $j$ in the closure. For each direction $i$ in $S\cap A$, count the edges from words missing $A$ and hitting the outside to words hitting $A$ only at $i$ and still hitting the outside. They enter $F_j$. Their upper-end weights factor as for $D_0$, and the outside factor sums to $a-1$.

* If $A\subseteq S$, the sum of the entry payments is at least $(a-1)(b+1)/2^b$. On a face with coordinates outside $S$ fixed, the increasing event that both $A$ and the outside are hit is contained in $F_j$. If possible fix an outside point to one. Otherwise use the event of a nonempty outside word on the unfixed outside bits. This gives $c_j\le b/(2^b-1)+e$, since the ratio for the nonempty words on $d$ bits is $d/(2^d-1)$ and ratios add on products.
* If $A\not\subseteq S$, count just direction $j$ for a payment of at least $(a-1)/2^b$. Fix one point of $A\setminus S$ to one. The same outside argument gives $c_j\le e$.

The respective lower bounds on the parenthesis are therefore

$$
(a-1)\frac{b+1}{2^b}-(a+1)\left(\frac b{2^b-1}+e\right),
\qquad
\frac{a-1}{2^b}-(a+1)e.
$$

Both eventually exceed $n(n-2)$ for each fixed $b$, since $(b+1)/2^b-b/(2^b-1)>0$ and $e\to0$. For $b=3,k=16$ they exceed or equal 2,339 and 4,095 respectively, against a cost of 2,208. This proves the obstruction.

## Exactly which tests succeed

Let $j$ be first in its block $A$ in the coordinate order. We claim $F_j$ holds exactly when the generator word hits $A\setminus\{j\}$ and either hits it at least twice or hits the outside. In the first case the query already contains two other points of $A$. In the second case it contains a point of $A$ and a point outside, as above. When the outside is empty and just one other point of $A$ is hit, that singleton witnesses the test. With no other hit in $A$, the union of all the other blocks witnesses it.

Thus $B_{jj}=0$. For a first point $i$ of a different block, an $i$-edge enters $F_j$ precisely when its lower end has one hit in $A\setminus\{j\}$, either value at $j$, and no outside hits. Each of these $2(b-1)$ upper ends has weight $2^{-b}2^{1-b}$, so

$$
B_{ij}=(b-1)2^{2-2b}.
$$

For $S$ consisting only of first points, drop the nonpositive terms $-c_jw_j$ from the exact expression under Construction. The right side of (3) in unnormalized units is at most

$$
|S|\left[-(bk-2)+(|S|-1)(b-1)2^{2-2b}\right]<0
$$

since $1\le |S|\le k$, $b\ge3$, and $k\ge2$. Hence choosing the representatives recovers a strict negative sign sum for every order.

## Scope

The obstruction concerns the compression step at the exact face constants in (3), with all its simultaneous-entry payments retained. In particular, taking an arbitrary large subset cannot be justified solely by distinct columns, absence of small sets and a negative total dual sign. Here exactly the nonempty subsets of the first representatives succeed. A successful universal choice would have to exploit more local information or retain more of the entry sums. Run `python3 -IBS obstruction.py | diff -u obstruction.txt -` to check the one-block weights and sample parameters. The proof handles arbitrary orders and unbounded block sizes.
