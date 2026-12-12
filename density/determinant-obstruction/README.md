# A point-transitive counterexample to the determinant bound

[Ongoing research](../../research/ongoing.md) · [Original target](../frankl_determinants_and_union_roots.md#a-proposed-lower-bound) · [Checker](check.py) · [Transcript](checked.txt)

Research draft for independent review · 12 December 2026

**The proposed bound $\Delta\ge N^{N-2d}$ is false**, even for separating families with a transitive action on their points. The example below has 14,400 points. A sequence of examples has maximum frequency tending to half from above while its normalized determinant loss tends to a constant greater than 0.14. These families have abundant points. Frankl's conjecture remains open.

## 1. Statement and motivation

Take a finite union-closed family $F$ with empty member and nonempty union. Write $N=|F|$, let $d$ be the largest number of rows containing any one point, and put $p=d/N$. Use bits throughout. For $X\subseteq Y$ in $F$ write $\mu_F(X,Y)$ for the inclusion-poset Möbius function. Recall
$$
 m_X(Y)=|\{Z\in F:X\cup Z=Y\}|,\qquad
 K_F(X)=\sum_{Y\supseteq X}\frac{\mu_F(X,Y)^2}{m_X(Y)},\qquad
 \Delta(F)=\prod_{X\in F}K_F(X).
$$
The [determinant identity and Hadamard bound](../frankl_determinants_and_union_roots.md#2-the-determinant-and-its-optimal-row-normalization) give $\Delta\le1$. Define
$$
 \gamma(F)=\frac{-\log_2\Delta(F)}{N\log_2 N}.
$$
The proposed lower bound (4) in that note is equivalent to $\gamma(F)\le 2p-1$.

**Transfer theorem.** For every fixed such family $A$ there are union-closed families $F_j$ with empty member for which every point frequency tends uniformly to $1/2$ and
$$
 \lim_{j\to\infty}\gamma(F_j)=\gamma(A).
$$
If $A$ is separating and point-transitive, so are the $F_j$. In particular, no bound $\gamma(F)\le f(p)$ with $f(p)\to0$ as $p\downarrow1/2$ can hold even in this symmetric class.

The motivation is to distinguish a label shared among many factors from the independent choices within a factor. See OpenAI's [Euclidean prices](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex), [comparison of independent and shared labels](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/words.tex) and [arithmetic extension](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex). Our [earlier tensor analysis](../../tensor/frankl_tensor_methods.md) shows why the unmarked union multiplication tensor loses the frequencies. Here the shared label is an element of a binary vector space. An affine span controls how much independent choice survives union. This replaces permutation blocks and extra label points in the [earlier entropy construction](../../research/full-conjecture/union-products/conditional-obstruction.md) and allows a transitive example. The proof below is elementary and uses no theorem from the linked tensor preprints.

## 2. A product for each label

Let $V=\mathbb F_2^k$, $t=2^k$ with $k\ge2$. Fix an integer $L\ge1$. Write $m=|A|$ and $n_0=|\bigcup A|$. Use disjoint copies of the ground of $A$ indexed by
$$
 (i,\alpha,c),\qquad i\in V,\quad 0\ne\alpha\in V^*,\quad 1\le c\le L .
$$
Call $i$ the owner of the block. There are $B=(t-1)L$ blocks per owner, hence $n=n_0 tB$ points.

For each label $j\in V$, form a product family $P_j$ according to this table.

| Condition at block $(i,\alpha,c)$ | Allowed trace in $P_j$ |
| --- | --- |
| $i=j$ | Any row of $A$, independently |
| $\alpha(j-i)=1$ | The whole block |
| $i\ne j$ and $\alpha(j-i)=0$ | The empty trace |

Each $P_j$ is union-closed with $m^B$ members. Take $F$ to consist of the empty set and all unions using one or more of the products. Repeated uses of the same label merge. Call unions involving at least two distinct labels mixed.

For distinct labels $j,h$ some block is empty throughout $P_j$ and full throughout $P_h$. Indeed take an owner $i$ distinct from both. The vectors $j-i,h-i$ are linearly independent over $\mathbb F_2$. Prescribe values 0 and 1 on them. In particular no member of $P_h$ is contained in a member of $P_j$. Thus the products are pairwise disjoint and disjoint from the mixed rows, even if mixed rows have several representations. The empty row is separate as well. There are
$$
 M=t m^B
$$
rows using just one label. For a point with base frequency $p_a$ in $A$, its frequency on these $M$ rows is
$$
 \frac12+\frac{p_a}{t}. \tag{1}
$$
Exactly $t/2$ labels force the block full, and its owner contributes $p_a$.

The affine group on $V$ acts by sending $i$ to $g i+b$ and $\alpha$ to $\alpha\circ g^{-1}$, with $g$ invertible. It is transitive on the pairs $(i,\alpha)$. Copies may be permuted and base automorphisms applied independently in each block. This proves transitivity when $A$ is transitive. Points of different blocks are separated by varying the owner's freely chosen trace between the empty and full rows, keeping the other block fixed. Within a block use separation in $A$.

## 3. How many mixed rows?

Let a nonempty label set $S$ have affine span $H$ of size $h$. A block is forced full if some $j\in S$ gives $\alpha(j-i)=1$. This condition is unchanged on replacing $S$ by $H$. In the other blocks there is a free choice only if the owner belongs to $S$. Thus the family of unions using $S$ is contained in that using $H$, since every new free choice can be empty.

For $i\in H$ the surviving forms annihilate the direction space of $H$, giving $t/h-1$ nonzero forms per owner. All other blocks are fixed. Hence the product of unions using $H$ has exactly
$$
 m^{Lh(t/h-1)}=m^{L(t-h)}
$$
rows. We need only an upper bound on their total. With $R=N-M$, including the empty row, we obtain
$$
 R\le1+\sum_{H:\ |H|\ge2} m^{L(t-|H|)}. \tag{2}
$$
For fixed $t$ the fraction $R/M$ tends to zero with $L$. For increasing $k$ we can take $L=t$. There are at most $t^{k+1}$ affine subspaces since at most $k+1$ points span one and we may pad with repetitions. Consequently $R/M\le 1/M+t^k m^{-L}$, which tends to zero. Together with (1) this gives the assertion about frequencies. For the sequence $L=t$ the error is even $o(1/t)$.

## 4. Which rows keep their determinant factors?

For $X\in P_i$ call $X$ good if for every other label $j$ at least one of the blocks owned by $i$ with $\alpha(j-i)=1$ has a nonfull trace in $X$. Each $j\ne i$ has $Lt/2$ such blocks. At most a fraction
$$
 \beta=(t-1)m^{-Lt/2} \tag{3}
$$
of the rows in each $P_i$ are bad, by counting those with every one of those traces full.

**Cancellation.** For a good $X\in P_i$ and any mixed $Y\supseteq X$,
$$
 \mu_F(X,Y)=0.
$$
Indeed, the intervals ending in $P_i$ and starting at $X$ stay inside $P_i$ by the separation in Section 2. In $P_i$ the members between $X$ and $Y$ have a greatest element $D$, the union of all of them. We have $D>X$. To see this, choose any label $j\ne i$ used in a representation of $Y$. The block given by goodness for $j$ can be filled starting from $X$, staying in $P_i$ and below $Y$. Therefore the Möbius coefficients from $X$ to members of $P_i$ below $Y$ sum to zero, by the recursion at $D$. Inducting up the mixed upper members now gives the assertion. No uniqueness of the label set of $Y$ is needed.

For $X\subseteq D$ in $P_i$, the fibre of $D$ under union with $X$ is the local fibre in $P_i$, plus the empty input only when $D=X$. Indeed an input must be contained in $D$. Thus for good $X$
$$
 \tfrac12 K_{P_i}(X)\le K_F(X)\le K_{P_i}(X). \tag{4}
$$
The local factors are products of the $B$ base factors. This follows from the product formulas for the fibre sizes and the Möbius function, the latter also following directly from its recursion. In particular
$$
 \sum_i\sum_{X\in P_i}\log_2 K_{P_i}(X)=-M B\log_2(m)\,\gamma(A). \tag{5}
$$

**Upper sets.** For any nonempty upper set $U$ of rows in a union-closed family $F$,
$$
 \prod_{X\in U}K_F(X)\le\Delta(U)\le1. \tag{6}
$$
Indeed $U$ is union-closed, every upper interval stays intact and the fibre sizes can only decrease on passing from $F$ to $U$. The Hadamard bound applies without a bottom row. For a direct proof, in $U$ form the matrix with entries $\mu_U(X,X\cup Z)/m^U_X(X\cup Z)$. Its row squared norms are $K_U(X)$. Expanding each row in the basis of functions $\mathbf1_{Z\subseteq D}$ by upper Möbius inversion gives a triangular matrix of coefficients with diagonal $K_U(X)$, since only $D\supseteq X$ occur. The basis matrix has determinant one in inclusion order. Hadamard gives $\Delta(U)\le\sqrt{\Delta(U)}$.

All the bad rows and all mixed rows together form an upper set. Badness persists on increasing a row within its product, and mixed rows cannot lie below rows of any one product.

## 5. The determinant comparison

Every row has $K_F(X)\ge1/N$ by the diagonal term. Also $K_F(\varnothing)\le N^{2n+1}$ because a Möbius coefficient is an alternating sum over strict chains of length at most $n$. There are at most $N^n$ chains to each fixed endpoint, by padding a chain after the start with repetitions of that endpoint. Write $C_A=\max_{x\in A}|\log_2 K_A(x)|$.

On removing the bad rows from (5) the sum can increase by at most $\beta MB\log_2 m$, since each local factor is at least $m^{-B}$. Apply (4) to the good rows and (6) to the exceptional upper set. This proves
$$
 \log_2\Delta(F)\le
 -(\gamma(A)-\beta)M B\log_2 m +(2n+1)\log_2 N. \tag{7}
$$
Conversely removing the bad rows can decrease (5) by at most $\beta M B C_A$. The lower estimate in (4) costs at most one bit per good row, and every other row in $F$ costs at most $\log_2 N$ bits. Hence
$$
 \log_2\Delta(F)\ge
 -\gamma(A)M B\log_2 m-\beta M B C_A-M-(R+\beta M)\log_2 N .
$$
For $k\to\infty$, $L=t$, we have $M/N\to1$, $B\log_2 m/\log_2 N\to1$, $n/N\to0$ and $\beta\to0$. These estimates prove the transfer theorem.

## 6. An explicit finite violation

Use as $A$ the empty set, all 30 co-singletons of a 30-point ground, and its full set. This family is separating and transitive, $m=32$ and each point has frequency $30/32$. At the bottom the Möbius coefficients are $1,-1,29$ at the three levels, giving $K_A(\varnothing)=872$. Each middle row has two upper members with fibre sizes 2 and 30, giving $K_A=8/15$. At the top $K_A=1/32$. Thus
$$
 \Delta(A)=\frac{872}{32}\left(\frac8{15}\right)^{30},\qquad
 2^{112}\Delta(A)^5<1,\qquad \gamma(A)>\frac{14}{100}.
$$

Take $k=4$, $t=16$, $L=2$. Then $B=30$, $n=14400$ and $M=2^{154}$. The 16 labels have 120 affine lines, 140 affine planes, 30 affine hyperplanes and one whole space. One can count dimension $r$ by choosing an ordered basis of the direction space and dividing by its number of ordered bases, then choosing a coset. The count is $2^{4-r}\prod_{j=0}^{r-1}\frac{16-2^j}{2^r-2^j}$. From (2),
$$
 R\le 2+120\cdot32^{28}+140\cdot32^{24}+30\cdot32^{16}<M/128 .
$$
By (1), $2d-N$ lies between $15M/128-R$ and $15M/128+R$, so $0<2d-N<M/8$. By (3), the fraction of bad rows in each product is at most $\beta=15\cdot 2^{-80}$, and $\log_2 N<155$. Equation (7) gives
$$
 \log_2\Delta(F)
 <-(0.14-15\cdot 2^{-80})150M+28801\cdot155
 <-20M<-\tfrac{155}8 M<(N-2d)\log_2 N .
$$
This is the reverse of the proposed inequality. The [half-density theorem](../frankl_determinant_half_cube.md) and [upward-closed case](../frankl_determinants_and_union_roots.md#4-upward-closed-families-with-the-empty-set-added) are unchanged.

## 7. Verification and implications

Run from this directory with Python 3.10 or later.

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The [checker](check.py) evaluates the base determinant by direct recursion, independently counts spans by grouping all 65,535 nonempty label sets, and checks the finite estimates by integer and rational comparisons. It does not enumerate the large example. It constructs a separate 646-row example with four labels, one copy and a three-point base, checks its fibres and Möbius factors, and verifies (4) and the upper-set estimate there. This small example tests identities only.

The dominant rows use one common label and many independent base choices. The local determinant sees nearly the same factors as in a power of the base. Most point frequencies instead depend on which label was chosen. A strategy that tries to force a small normalized determinant loss solely from frequencies near half cannot work. A more informative comparison would need to retain how different labels interact under union, as in the [two-family inequality](../../research/full-conjecture/union-products/equivalence.md). We do not establish that inequality here.
