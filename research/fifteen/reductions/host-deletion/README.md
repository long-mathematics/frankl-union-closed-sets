# At most 1,379 members in a normalized minimum on fifteen points

Computer-assisted research draft for independent review, 14 December 2026

Suppose a strict Frankl counterexample exists on at most fifteen points. Minimize the number of members within that class and normalize as in the [six-pattern proof](../six-patterns/README.md). Its size is odd and at most 1,415 by that proof. We exclude the entire interval **1,381–1,415** in one additional calculation. Together with the [501-set bound](https://github.com/long-mathematics/frankl-union-closed-sets/tree/9e1a276f876c5bf62be0746a54cedaa12193889a/research/finite501), this leaves **440 possible odd sizes from 501 through 1,379**. The upper bound is conditional on the existence of a failure on at most fifteen points. It gives no upper bound on the unrestricted minimum.

Use the [recursive deletion variables](../../../finite203/companions/Frankl-deletion.md), the [marked extensions](../marked-deletion/README.md) and the pair counts of the [six-pattern proof](../six-patterns/README.md). We take the ground to have 15 points and include the empty set. Denote the largest member inside $H$ by $J(H)$. It exists by union closure. Write $D_C=\{x\notin C:C+x\in\mathcal F\}$ and $d_C=|D_C|$ for a present member $C$.

## 1. Allow deletions outside the current maximum

Choose an ambient set uniformly at each size by deleting a uniformly random remaining point, starting at the full ground. Record only changes in the size of its largest member. If the ambient size is $k+1$ and that member has size $r$, a deletion outside it has probability $(k+1-r)/(k+1)$ and changes nothing in the member. Otherwise the deleted point is uniform in the member, and the jump is exactly one step of the original recursive deletion. In particular the waiting probabilities depend only on sizes.

For decreasing positive paths $p$ ending in $r$, define $W_{15}((15))=1$, with other initial values zero. For $r\le k<15$ use
$$
 W_k(p)=(k+1-r)W_{k+1}(p)+r' W_{k+1}(p^-),
$$
where $p^-$ deletes the last entry and ends at $r'$. Omit the last summand for a path of length one. Set $W_k(p)=0$ for $r>k$. Let $M_p(a,b,h)$ be the original joint probability of the path and the presence of two random subsets of the last member of sizes $a,b$ meeting in $h$ points. Then the probability of that path and pair at ambient size $k$ is $W_k(p)M_p(a,b,h)/(15!/k!)$. This follows by induction, using the two transitions above. Skipping points cannot change the conditional distribution of the jump.

Choose a uniform $r$-set $C$, a uniform $j$-set $E$ outside it and a uniform ordered pair of the specified shape inside $C$. Define $Z_{r,j}(a,b,h)$ as the probability both sets are present and $J(C\cup E)=C$. With $k=r+j$,
$$
 Z_{r,j}(a,b,h)=\frac{\sum_{p:\,\mathrm{last}(p)=r}W_k(p)M_p(a,b,h)}
 {(15!/k!)\binom{k}{r}}.
$$
Indeed a uniform ambient $k$-set followed by a uniform $r$-subset gives the same experiment, and at most one of those subsets is the maximum. This formula also holds for a single subset using $a=h=0$. It introduces no new variables.

## 2. Count failed extensions

Write $F_a(C)$ for the number of members of size $a$ in $C$. Average over all $r$-sets, with absent $C$ contributing zero. The difference
$$
 L_a=E_C\left[1_{C\in\mathcal F}\binom{15-r-d_C}{j}F_a(C)\right]
 -\binom{15-r}{j}\binom ra Z_{r,j}(0,a,0)
$$
counts, with weight $F_a(C)$, the unmarked $j$-sets that nevertheless allow a larger member. A single unmarked point never does, so $L_a=0$ for $j=1$. For larger $j$, $0\le L_a\le\mathrm{cap}(a,r)L_0$ using the inherited rank caps. For each $C$ every present unmarked $j$-extension counts as a failure. Every failure contains some present unmarked extension by $b$ points, $2\le b\le j$, since joining any witness to $C$ stays in the family. A union bound therefore gives the upper estimate for $L_0$ by counting each such extension with multiplicity $\binom{15-r-d_C-b}{j-b}$. These are the rows in hostcuts.py.

## 3. Transfer marks between anchors

For present $A\subset C$ with sizes $a<r$ let $t=|D_A\cap C|$. Count these nested pairs by $t$ using $A$ as anchor and the global counts of partners with $t$ marked additions. There is a second count from inside $C$. For histories carrying the histogram of internal mark counts, apply the formula of Section 1 at $j=0$ to that histogram instead of the pair probability, and multiply by $\binom{15}{r}\binom ra$. This gives the same count because for every $A$ inside $C$ the internal marks are exactly $D_A\cap C$. For any rank $r$ the sum of $t$ over these pairs is
$$
 \binom{15}{r}\binom ra(r-a) Z_{r,0}(a,a+1,a),
$$
by counting the intermediate member $A+x$ with $x\in C$. Finally $D_A\setminus C\subseteq D_C$ by closure. For every threshold $l$, the number of nested pairs with $d_A-t\ge l$ is at most the number with $d_C\ge l$. Both counts are accessible from the global partner variables. These are the constraints in direct().

For arbitrary present $A,B$ put $C=A\cup B$ and $r=|C|$. The same inclusion shows that for fixed $A,B$ at most $\binom{15-r-d_A+t}{j}$ sets of $j$ outside points can preserve $C$ as maximum. Average over the pairs by anchoring at $A$. For $a=|A|,b=|B|,h=|A\cap B|$, the count of successes per potential anchor is
$$
 \binom ah\binom{15-a}{b-h}\binom{15-r}{j} Z_{r,j}(a,b,h).
$$
Here $t=|D_A\cap B|$, so the upper bound uses just the existing partner histogram. These are the rows in unioncuts(). Each rational inequality is cleared by a positive common denominator before inclusion in the integer verification.

The separate test_host.py evaluates all 2,450 extra rows using exact fractions on six explicitly generated union-closed families with the needed local rank caps. The tests check the implementation on examples. The general argument is the counting proof above.

## 4. Certificate

Use the system in Section 2 of the six-pattern argument with size endpoints 1,381 and 1,415. In particular there are at most three triples, and at least one is necessary above 1,379 by the earlier bound for no triples. Keep the same upper forms, faces, edge and transfer lists. Add the 2,450 rows just proved. They use no new variables and preserve the inherited unit intervals.

For a feasible point every row $a_i(x)$ is nonpositive and every Gram matrix $G_b(x)$ is positive semidefinite. For the supplied nonnegative integers $w_i$ and integer vectors $v$ in lists $D_b$ this would imply
$$
 \sum_i w_i a_i(x)-\sum_b\sum_{v\in D_b} v^T G_b(x)v \le 0 .
$$
The verifier expands this expression exactly, checks all dimensions and counts, and evaluates the constant plus the sum of all negative nonconstant coefficients. This lower bound is strictly positive, a contradiction. The 375,773 inequalities and 7,850 blocks exclude all eighteen odd sizes at once. MOSEK ended with status UNKNOWN. Only the integer weights and directions extracted from its iterate are used. The signed sum has no objective term and requires no assumption about convergence.

See the accompanying verification files. Check the six-pattern calculation and its prerequisites separately. From this directory with Bash and Python 3.10 or later run

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
python3 -IB test_host.py | diff -u test_host.txt -
~~~

The verification uses only the Python standard library. The mathematical reductions, implementation and earlier inputs still require independent review.
