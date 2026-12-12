# Upper bounds for a normalized fifteen-point minimum

Research draft for independent review · 12 December 2026

Suppose a strict counterexample exists on at most fifteen points. Minimize the number of members within this class, then identify equal nonzero columns. Use the fourteen-point theorem, replace a minimal member by the empty member if necessary, and stabilize the columns. The resulting minimum has fifteen points and odd size $m$. Its size is at most **1,811**, and at most **1,615** if it has no three-element member. The no-triple hypothesis refers to the normalized family. These calculations do not exclude the remaining sizes.

## Inputs

Use the [recursive deletion proof](Frankl-deletion.md), Sections 1–4 and 6, including the published local bounds there. Its first size certificate gives $m\le1826$. The [four certificates](Frankl-four-certificates.md) bound the number of centers by three. The [ten-order argument](Frankl-ten-orders.md) gives at most two leaves at each center. As in those arguments the stable order is a union of stars, and each direction has at least five edges by minimality. These deductions preserve the ground bound. The calculation does not require a lower bound on $m$ from the finite-size paper or the numerical five-triple restriction.

## Added inequalities

Write $s=3$ or $4$ for a lower bound on nonempty rank. A singleton or pair is impossible. For $s=3$ it suffices to test $900\le m\le1826$ and for $s=4$ it suffices to test $500\le m\le1826$. Smaller sizes already satisfy the respective conclusions. At the root use the lower and upper size inequalities multiplied by each membership indicator and its complement, and $(m-\mathrm{lo})(m-1826)\le0$.

The largest row avoiding a point omits precisely that point and its leaves. Thus at least twelve fourteen-sets are present, and after one deletion the top has size 12, 13 or 14. No other first step has positive probability. Every first restriction contains at least $(m+1)/2$ members by strict deficiency. We use just 123 in both ranges. We also retain the global bound of seven triples when $s=3$.

Let $M_p(a,b,h)$ be the unnormalized pair probability in the deletion proof at a history $p$ ending in $k$. Set $X_p(a)=M_p(0,a,0)$. For any allowed anchor rank $a$,
$$
 Q_p(a,b)=\sum_h \binom ah\binom{k-a}{b-h} M_p(a,b,h)
$$
is the expected product of membership of a fixed relabeled anchor and the number of rank-$b$ members in that restriction, taken as zero off the history event. Use
$$
 Q_{(15)}(a,14)\ge12X_{(15)}(a),\quad
 Q_{(15)}(a,3)\le7X_{(15)}(a)\quad(s=3\text{ for the second bound}).
$$
For $p=(15,k)$ with $k=12,13,14$ use $\sum_bQ_p(a,b)\ge123X_p(a)$. These inequalities follow by multiplying the counts above by membership of the anchor before averaging. The use of an unnormalized probability keeps them valid for histories of probability zero.

## Exact check

The code rebuilds the inequalities, all in the form of a linear expression at most zero. Add their nonnegative integer multiples and subtract the integer Gram squares of Section 6 of the deletion proof. Subtract $D m$ from this sum, where $D$ is the square of the stored scale. The result $z_0+\sum z_i x_i$ is at most $-Dm$. Since each entry lies in $[0,1]$, it is at least $z_0+\sum\min(0,z_i)$. Thus an upper bound on $m$ follows even with nonzero residuals. The floors are 1812 and 1616, both even. Oddness gives the claimed bounds.

Extract the verification archive in its own directory. Use Python 3.10 or later with assertions on. The standard library suffices.

~~~sh
sha256sum -c SHA256SUMS
python3 -IB check.py
python3 -IB audit.py
~~~

The auxiliary audit checks the recursive identities on three explicit families. It does not certify the reduction from all possible counterexamples. The integer check and the mathematical dependencies above both matter.
