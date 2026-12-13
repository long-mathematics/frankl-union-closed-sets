# Counting the values of a monotone map that only deletes points

[Union products](../) · [Pivotal generators](../pivotal.md) · [Arithmetic checks](check.cpp) · [Output](checked.txt) · [Research log](../../../ongoing.md)

**Research draft for independent review, 13 December 2026.** We determine the largest possible mean number of points kept by a monotone subset map with a given number of distinct outputs. The map may delete further points on a second application. Its range need not be union-closed. We also give a version that counts only the outputs reached on a prescribed upward family of inputs.

## 1. Statement and examples

Let $X$ be a uniform subset of $[n]$. Suppose
$$
 f:2^{[n]}\longrightarrow 2^{[n]},\qquad f(x)\subseteq x,\qquad
 x\subseteq y\ \Longrightarrow\ f(x)\subseteq f(y).
$$
Write $T=2\mathbb E|f(X)|$. For $u\ge0$ let
$$
 \Phi(u)=2^k(1+u-k),\qquad k=\lfloor u\rfloor .
$$
This is the linear interpolation of $2^u$ at successive integers. It is increasing and convex, with $\Phi(u+1)=2\Phi(u)$.

**Theorem.** For any upward closed family $B\subseteq 2^{[n]}$,
$$
 \boxed{\quad |f(B)|\ \ge\ \Pr(X\in B)\,\Phi(T)
                  \ \ge\ \Pr(X\in B)\,2^T .\quad}                    \tag{1}
$$
The mean defining $T$ always uses the whole cube. In particular, if $m$ is the number of distinct outputs and $k=\lfloor\log_2 m\rfloor$, then
$$
             2\mathbb E|f(X)|\le k-1+m/2^k\le\log_2 m .             \tag{2}
$$

The first bound in (2) is **sharp at every integer $1\le m\le 2^n$**. Keep the first $k$ points of the input unchanged. If $m>2^k$, keep point $k+1$ when present and the first $k$ bits lie in an upward family of size $m-2^k$. Take for example the greatest masks in binary order. Delete every other point. This gives exactly $m$ outputs and $T=k+(m-2^k)/2^k$. At powers of two there is a short classification of all extremizers in §3.

For instance, on three points keep 1 and 2 only when 3 is present and keep 3 only when both 1 and 2 are present. The outputs are $\varnothing,\{1\},\{2\},\{1,2,3\}$. The image misses the union of two of its members. The [earlier pivotal theorem](../pivotal.md) treats the special map returning the largest member of a union-closed family contained in the input. Its proof uses closure of the image.

## 2. Proof of the counting theorem

**Finding a coordinate.** Write $f_i$ for the indicator of $i\in f(x)$. Since $f(x)\subseteq x$, it has the form $x_i h_i(x_{-i})$ for an increasing Boolean function $h_i$. Let
$$
 Q_i=\mathbb E h_i,\qquad
 d_i=\sum_{j\ne i}\big(\mathbb E[f_j\mid X_i=1]-\mathbb E[f_j\mid X_i=0]\big).
$$
Thus $Q_i$ is the probability of keeping $i$ if present. The nonnegative $d_i$ measures how much the presence of $i$ increases the mean number of other retained points.

For a Boolean function $h$ write $\mathrm{Inf}_j(h)$ for the probability that flipping bit $j$ changes its value. Since all functions are increasing and the bits are fair,
$$
 \sum_i d_i=\tfrac12\sum_j\sum_{i\ne j}\mathrm{Inf}_i(h_j)
       \ \ge\ \sum_j 2Q_j(1-Q_j)
       \ \ge\ \sum_j\min(Q_j,1-Q_j).                               \tag{3}
$$
For the first inequality, expand $h$ in the orthonormal basis of products of the independent signs $2X_i-1$. Each nonconstant squared coefficient occurs once in the variance and once for each point of its index in $\sum_i\mathrm{Inf}_i(h)/4$, since flipping a sign doubles precisely the corresponding terms in the difference. This proves the inequality and shows that equality requires degree at most one.

For $n>0$ choose a point $i$ with $d_i\ge\min(Q_i,1-Q_i)$. Put $Q=Q_i$ and let $g_0,g_1$ be the two maps on the remaining points obtained by fixing input $i$ and deleting output $i$. They meet the hypotheses. Write
$$
 a=2\mathbb E|g_0|,\quad b=2\mathbb E|g_1|,\quad
 (b-a)/2=d_i,\qquad T=(a+b)/2+Q.
$$

**Two counts of the same image.** We induct on $n$, with the empty ground immediate. Let $B_0\subseteq B_1$ be the two sections of $B$, with densities $\alpha\le\beta$ in the smaller cube. First count just inputs with $i$ present, projecting away this output bit. Induction gives
$$
                    |f(B)|\ge\beta\Phi(b).                           \tag{4}
$$
Next use $B_0$ for outputs omitting $i$ and $B_1\cap\{h_i=1\}$ for outputs containing $i$. These images are disjoint. The second domain has density at least $\beta Q$ by positive correlation of increasing events on a fair cube. To see the correlation, condition on one bit, apply induction on the others and use the common ordering of the two conditional means of each indicator. Thus
$$
                 |f(B)|\ge\alpha\Phi(a)+\beta Q\Phi(b).              \tag{5}
$$

**Comparing the counts.** If $Q\le1/2$ then $(b-a)/2\ge Q$, so $b\ge T$. Equation (4) suffices since $\beta\ge(\alpha+\beta)/2$.

If $Q\ge1/2$ then $(b-a)/2\ge1-Q$, giving $T\ge a+1$. Thus $\Phi(a)\le\Phi(T)/2$. In (5) minus $(\alpha+\beta)\Phi(T)/2$, the coefficient of $\alpha$ is nonpositive. We may therefore replace $\alpha$ by $\beta$. It remains to show
$$
                  \Phi(a)+Q\Phi(b)\ \ge\ \Phi((a+b)/2+Q).
$$
At $Q=1/2$ this is midpoint convexity applied to $a+1,b$, and at $Q=1$ to $a+1,b+1$. The left side is affine in $Q$ and the right side convex. This proves the comparison throughout the interval, completing the induction.

## 3. Equality in the exponential bound on the full cube

We have $m=2^T$ exactly when the used points partition into singletons and pairs and the map keeps precisely the blocks entirely contained in the input. Unused points can be ignored.

For this classification run the same induction directly with $2^u$ instead of $\Phi(u)$, taking $B$ to be the full cube at the root. If any $i$ has $d_i>\min(Q_i,1-Q_i)$ choose it. For $Q_i\le1/2$ the comparison (4) is strict. For $1/2<Q_i<1$ strict convexity in $Q_i$ makes the last comparison strict, and for $Q_i=1$ strict midpoint convexity applies since $b>a$. Thus equality forces $d_i\le\min(Q_i,1-Q_i)$ everywhere. Equation (3) now forces equality throughout and at every point.

Every $h_i$ is therefore constant or a single input bit. Indeed an increasing affine Boolean function depending on a point must increase by one on switching that point, leaving no other dependence. A constant gate has $d_i=0$, so no other gate reads that bit. The remaining gates each read one other bit and are read by exactly one gate, since $d_i=1/2$ there. They form disjoint directed cycles.

For an index of a cycle of length at least three, $Q_i=d_i=1/2$. Use (5), which applies also at this tie. In the zero branch the gate reading $i$ becomes zero, while its own bit is still read by the preceding gate. This contradicts the necessary condition just proved for equality on the full smaller cube. Thus (5) is strict. Only pairs remain. Each singleton or pair in the stated construction contributes one to $T$ and doubles the image size independently, proving sufficiency.

## 4. Consequences for unions

### Several independent choices with private points

For each $a=1,\ldots,s$, let $A_a$ be the image of an increasing map $g_a$ from a cube with $k_a$ bits to sets of points on a common finite ground $V$. Require that each input bit $j$ is copied at a private point $v_{aj}$, meaning
$$
                v_{aj}\in g_a(x)\quad\Longleftrightarrow\quad x_j=1.
$$
Other output bits may be arbitrary increasing Boolean functions, including constants. Markers may coincide between different maps. Each $A_a$ has size $2^{k_a}$. Use independent fair input strings, so each output is uniform in its own family. Write $q_i(A_a)$ for its probability of omitting $i$. Set
$$
             t=\sum_{a=1}^s\sum_{j=1}^{k_a}
                          \prod_{b\ne a}q_{v_{aj}}(A_b).
$$
For every **downward** family $D$ of joint input strings,
$$
 \left|\left\{\bigcup_a g_a(x_a):(x_1,\ldots,x_s)\in D\right\}\right|
                      \ \ge\ \Pr(D)\,\Phi(t).                       \tag{6}
$$
Indeed, use the complementary input strings as $X$ and keep bit $(a,j)$ precisely when the union omits $v_{aj}$. This is a monotone subset map. The union determines the kept bits and twice the mean number kept is $t$. The domain restriction becomes upward, so (1) applies. One may improve each summand by taking all private copies of the given bit and using the chance that the other families jointly miss at least one of them.

On the full input domain this extends the [private-marker bound](../markers.md) to arbitrary increasing extra output bits. The earlier free-generator case has every extra bit given by an OR or a constant. For example the map $(x_1,x_2)\mapsto(x_1,x_2,x_1x_2)$ is allowed here. A union-closed image with private copies would force each additional coordinate to preserve OR, since the copies determine the input of a union.

With two factors drawn independently from the same finite distribution of such maps, (6) on the whole domain gives
$$
 \mathbb E\log_2|A_1\vee A_2|\ \ge\
 2(1-p)\,\mathbb E\log_2 |A_1|,\qquad
 p=\max_{i\in V}\mathbb E[1-q_i(A_1)] .
$$
Here $A_1\vee A_2$ is the set of distinct unions. Average the two terms defining $t$, using independence. This has the form of the [averaged product comparison](../equivalence.md). The unrestricted comparison for arbitrary union-closed families remains open. In particular, the private copies are a substantive assumption.

### Influence and restrictions on the generator selections

For a list of any sets $G_1,\ldots,G_n$ choose a fair subset $S$ of indices and put $U(S)=\bigcup_{i\in S}G_i$. Let $T$ be the sum, over $i$, of the probabilities that toggling $i$ changes $U(S)$. For **any** downward collection $D$ of selections,
$$
               |\{U(S):S\in D\}|\ge\Pr(S\in D)\Phi(T).              \tag{7}
$$
Use $X=[n]\setminus S$ and $f(X)=\{i:G_i\not\subseteq U(S)\}$. These are unselected sets whose insertion changes the union. The map is monotone, $f(X)\subseteq X$ and $T=2\mathbb E|f(X)|$ by pairing the two directions of a toggle. This proves (7).

For example let $D$ consist of selections that choose no forbidden pair of indices. Counting just the unions among those selections still uses the **unconditional** influence sum. More generally for any nonnegative decreasing weight $w(S)$, summing (7) over the level sets gives
$$
 \sum_{y\in\mathrm{im}\, U}\ \max_{S:U(S)=y} w(S)
                        \ \ge\ \Phi(T)\,\mathbb E w(S).
$$
This is an estimate for distinct outputs under restrictions. The law of a union under random selection need not be uniform on the distinct unions.

### Biased inputs on the whole domain

If the input bits to a monotone subset map are independent with probabilities $p_i$, let $q_i$ be the mean of its gate $h_i$ under these probabilities on the other bits. Then
$$
        |\mathrm{im}\, f|\ \ge\
              \Phi\!\left(\sum_i\min(1,2(1-p_i))\,q_i\right).         \tag{8}
$$
First raise any $p_i<1/2$ to $1/2$, which can only increase the proposed argument of $\Phi$ by monotonicity. Independently leave bit $i$ free with probability $2(1-p_i)$ and fix it to one otherwise. For each fixed choice of free points, restrict the map to the corresponding subcube and project the outputs to those free points. It is a monotone subset map there. The mean of its $T$ over restrictions is exactly the sum in (8) at the raised probabilities, because the other inputs have the desired product law whenever $i$ is free. Use a restriction at or above the mean. Equation (8) concerns the whole image, even if the biased input law has smaller support.

## 5. Verification

Compile the [integer checker](check.cpp) in this directory and compare with the [saved log](checked.txt).

~~~sh
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++20 -Wall -Wextra -Wpedantic -O3 -fsanitize=undefined \
    -fno-sanitize-recover=all check.cpp -o "$tmp/check"
"$tmp/check" > "$tmp/result"
diff -u checked.txt "$tmp/result"
~~~

The enumeration chooses every increasing Boolean gate on the other bits independently for each point. On four points this gives 160,000 maps, including 157,520 that fail $f(f(x))=f(x)$ somewhere. The program checks (1) using $\Phi$ on all 26,880,000 choices of map and upward family at that dimension. It compares equality in the full-cube exponential bound with the block classification, finding 43 equality maps there. The general theorem and the applications use the analytic proof.
