# Antipodal reflection proves the six-cube inequality

**Theorem.** For every Boolean set in at most six coordinates and every density $c\le1/2$,
$$
 I(f)+B(f)\ge F(c)+2c.
$$
If $c<1/2$ and $B>0$, the inequality is strict. The proof applies [Ellis–Leader's antipodal theorem](https://arxiv.org/abs/1609.04270) to reflected coordinate sections and Harper's internal-edge inequality to two initial segments. It gives a restriction on every possible violation in higher dimensions as well.

Use the notation in the [main note](README.md). Write $N=2^n$, $k=|A|\le N/2$, and set
$$
 M(s)=E(s)-\tfrac12\min(s,N-s).
$$
An antipodal family of $s$ rows has at most $M(s)$ internal edges. For $s\le N/2$ this is the antipodal theorem in edge counts. For $s>N/2$ apply it to the complementary family, whose boundary has the same size, and use symmetry of the ordinary boundary profile. Also $(N/2)(g(c)-I(f))=2(e(A)-M(k))$.

For each coordinate $j$, form $A_j^+$ by retaining its upper section and filling its lower section by antipodal reflection. Define $A_j^-$ by the reverse operation. Write $d_j$ for the absolute difference of the two section sizes, so the new antipodal sets have sizes $k\pm d_j$ in some order and $d_j=(N/2)|\widehat f(\{j\})|$. Put
$$
 h(x)=\mathbf1_A(x)-\mathbf1_A(-x).
$$
With $T_j$ the bit flip and normalized uniform inner product, the exact edge identity is
$$
 e(A)-\tfrac12(e(A_j^+)+e(A_j^-))=\tfrac N4\langle h,T_j h\rangle. \tag{1}
$$
For any other edge direction, both endpoints are in one section and its edge count is preserved on average. For direction $j$ group vertices into fours $x,x^{(j)},-x,-x^{(j)}$, where $n\ge2$. Write the two antipodal pairs' indicator values as $(a,a')$ and $(b,b')$ respectively, with $a,b$ at the endpoints of a $j$-edge. The original count is $ab+a'b'$ and the mean reflected count is $ab'+a'b$. Their difference is $(a-a')(b-b')$, one quarter of the sum of the four products $h(x)h(x^{(j)})$. This proves (1).

Set $W(k,d)=M(k+d)+M(k-d)-2M(k)$. Direct substitution gives
$$
 W(k,d)=E(k+d)+E(k-d)-2E(k)+(k+d-N/2)_+\le 2d. \tag{2}
$$
To see the bound, place nested binary initial segments of sizes $k-d$ and $k+d$ in two adjacent copies of $Q_n$ inside $Q_{n+1}$. They have $E(k-d)+E(k+d)+k-d$ internal edges. Harper bounds this by $E(2k)=2E(k)+k$. The positive part is at most $d$. When $k+d\le N/2$ the sharper bound $W(k,d)\le d$ holds.

Define $W_l=\sum_{|S|=l}\widehat f(S)^2$ and $\nu=\sum_{l\ {\rm odd}}W_l$. The Fourier coefficients of $h$ coincide with those of $f$ on odd levels and vanish on even levels. Thus $\sum_j\langle h,T_jh\rangle=\sum_{l\ {\rm odd}}(n-2l)W_l$. Applying the antipodal bound to (1), inserting (2), and summing over $j$ proves the **all-dimensional estimate**
$$
 n\,[g(c)-I(f)-B]\le
 (n-6)\nu+4W_1-2\!\sum_{l\ge5,\,l\ {\rm odd}}(l-3)W_l-(n-2)B. \tag{3}
$$
One can keep the actual $W(k,d_j)$ by replacing $2B$ in the intermediate bound $n(g-I)\le 2B+\sum_{l\ {\rm odd}}(n-2l)W_l$ with $(2/N)\sum_j W(k,d_j)$.

At $n=6$ the right side of (3) is $4W_1-4W_5-4B\le0$, since $W_1=\sum_i|\widehat f(\{i\})|^2\le B$. At below-half density every absolute singleton coefficient is strictly below one; hence $W_1<B$ if $B>0$. Padding a lower-dimensional cube with ignored coordinates preserves $c,I,B$ and proves the theorem in those dimensions too.

More generally the bound proves (1) of the main note in any dimension $n\ge2$ whenever each nonzero odd level beyond level one has degree at least $n/2$. Indeed $n(g-I-B)\le(n-2)(W_1-B)+\sum_{l\ge3,\,l\ {\rm odd}}(n-2l)W_l$. In dimension seven, reflection alone leaves a degree-three term. If $B=0$, the reflection bound proves the conjecture as soon as $W_3\le3W_5+7W_7$. At six points no such hypothesis is needed. The [seven-cube proof](seven/) absorbs that term using its contribution to influence and the spacing of the edge counts. Formula (3) alone leaves intermediate odd Fourier levels to control for arbitrary $n$.

[Exact edge checker](reflections.py) · [Replay](reflections.txt). The checker forms the reflected sets, counts their edges and the correlation directly, and verifies (1) on all labelled sets in the three- and four-cubes, as well as a deterministic sample in dimensions six through eight. It verifies the profile estimates at every six-cube size. These checks are separate from the proof.
