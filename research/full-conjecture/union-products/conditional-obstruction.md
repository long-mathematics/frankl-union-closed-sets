# A counterexample to the nested projection inequality

Research draft for independent review · 11 December 2026 · [Original question](conditional.md#3-the-proposed-upper-bound) · [Permutation construction](equivalence.md) · [Checks](obstruction_checks.txt)

**This is not a counterexample to Frankl.** The most frequent point in the constructed family occurs strictly more than half the time.

Let $X,Y$ be independent uniform members of a finite union-closed family $F$ with at least two members. Use natural logarithms. Put
$$
 p=\max_i\Pr(i\in X),\qquad k(F)=\frac{H(X\cup Y\mid Y)}{\ln |F|}.
$$

**Theorem.** For every integer $a\ge16$ there is an explicit finite union-closed family with
$$
 \frac12<p<\frac12+\frac2t,\qquad
 k(F)>\frac12+\frac a{5t},\qquad
 t=a^2 2^a+2a+2.
$$
In particular $k(F)>p$, and $(k(F)-1/2)/(p-1/2)$ is unbounded even as $p$ tends to half from above.

The proposed [nested projection upper bound](conditional.md#3-the-proposed-upper-bound) is at most $p\ln|F|$, since all the projection increments are nonnegative and telescope. Thus the theorem disproves it. The [lower bound with the correction for dependence](conditional.md#1-a-lower-bound-with-a-positive-correction-for-dependence), the finite five-point check and the [two upward-closed layers theorem](one-exception.md) are unaffected.

We give a finite construction. Its size is very large. The main step is to keep a prescribed minimum number of **nonempty** coordinates in a product. Union preserves this restriction. It changes the logarithm of the input count very little, but can substantially reduce the logarithm of a projection count.

## 1. The small family and its projection

On one block use a point called the root and $a$ other points called leaves. Let $A$ consist of the empty set and all sets containing the root. Write
$$
 b=2^a,\qquad m=b+1,\qquad L=\ln m,\qquad
 q=1/m,\quad r=b/(2m).
$$
The uniform law on $A$ has root frequency $2r$ and frequency $r$ at each leaf. Let $K$ denote its conditional union entropy. For a specified leaf $j$, erasing $j$ leaves projection entropy
$$
 L'=L-2r\ln 2 .
$$
Indeed the erased bit is fair given any nonempty projection and forced given the empty projection.

For independent uniform rows $U,V$ of $A$,
$$
 K=H(U\cup V\mid V)=
 L-\frac{b^2 a\ln2/2+b(a\ln2/2+E)}{m^2},\qquad
 E=\mathbb E[(2^I+1)\ln(1+2^{-I})],\quad I\sim\operatorname{Bin}(a,1/2).
 \tag{1}
$$
To see this, fix a nonempty $V$ with $i$ leaves. The $b$ nonempty inputs split into equal classes of size $2^i$ under union with $V$. The empty input enlarges one class by one. The sum of the class sizes times their logarithms is therefore
$$
 b i\ln2+i\ln2+(2^i+1)\ln(1+2^{-i}).
$$
It is zero for empty $V$. Averaging gives (1), with $1\le E\le1+(3/4)^a/2$ by integrating $1\le 1+\ln(1+u)\le1+u$ from zero to $2^{-I}$.

## 2. A product with a limit on empty coordinates

Use $N=m^{12}$ disjoint blocks. Let $P$ consist of the tuples in $A^N$ having **at most** $Nq$ empty coordinates. These are unions of sets on disjoint blocks. The family $P$ is union-closed since a coordinate of a union is empty only if both inputs are empty there. Set
$$
 \eta=\ln(N+1)/N\le m^{-10},\qquad \epsilon=m^{-4}.
$$
The following estimates are per block.

**Size and frequencies.** We have
$$
 L-\eta\le N^{-1}\ln |P|\le L.
$$
Under the uniform product law, exactly $Nq$ empty coordinates is a mode of the binomial count, so the probability of restriction is at least $1/(N+1)$. Write $q'$ for the empty probability of one coordinate under the uniform law on $P$. Then $q'\le q$, since we conditioned on at most the mean. Given that the coordinate is nonempty it is uniform over the $b$ nonempty choices. Its entropy is $h(q')+(1-q')\ln b$, where $h$ is binary entropy in nats. By subadditivity this is at least $L-\eta$. The function $h(v)+(1-v)\ln b$ has maximum $L$ at $q$ and second derivative at most $-4$, so $q-q'\le\sqrt{\eta/2}$. Each point frequency changes by at most $\epsilon$ and the entire one-coordinate law dominates $1-\epsilon$ times the uniform law on $A$, since $(q-q')/q\le\epsilon$.

**Projection size.** Let $P^{(j)}$ erase leaf $j$ on every block. Then
$$
 N^{-1}\ln |P^{(j)}|\le L'.
 \tag{2}
$$
In the independent law obtained by projecting $A^N$, each projected tuple with $d\le Nq$ empty coordinates has probability $(1/m)^d(2/m)^{N-d}\ge\exp(-NL')$. Every tuple of $P^{(j)}$ has this property. Summing probabilities proves (2). This is where the restriction on empty coordinates matters.

**Entropies.** For independent uniform rows $U_N,V_N$ in $P$,
$$
 \begin{aligned}
 N^{-1} H(U_N\cup V_N\mid V_N)&\ge(1-\epsilon)^2 K-\eta,\\
 N^{-1} H(\text{projection of }U_N\text{ erasing leaf }j)&\ge(1-\epsilon)L'-\eta .
 \end{aligned} \tag{3}
$$
Indeed the sum of single-block entropies of $U_N$ exceeds its joint entropy by at most $N\eta$. This difference cannot increase under separate deterministic maps of each coordinate. By the chain rule the difference is the sum of mutual informations of each coordinate with its predecessors, to which data processing applies. For fixed $V_N$ use union with each of its blocks as the maps. Each individual output entropy is at least $1-\epsilon$ times the entropy with a uniform input in $A$, by the domination above and entropy concavity. Averaging over the masking block gives a further factor $1-\epsilon$ in the first estimate. The second uses only one factor.

## 3. A list and two margins

Set
$$
 c=2+2/a,\qquad D=ab+c,\qquad x=m/D,\qquad t=aD.
$$
Take a list of $t$ families on the $N$ blocks. Repeated entries have distinct indices.

| Family | Count | Fraction |
| --- | ---: | ---: |
| $P$ | $am$ | $x$ |
| The singleton family whose row contains just leaf $j$ on each block, for **each** $j$ | $ab/2$ per leaf | $xr$ per leaf |
| The singleton family whose row is the whole ground | all remaining positions | $1-x(1+ar)$ |

The fraction of nonabsorbing entries is $\lambda=x(1+ar)\le 1/2+1/a\le9/16$. On using the original single-block frequencies for the first type, every point has the same list-average frequency
$$
 p_0=1-x(1+(a-2)r)=\frac12+\frac1t.
$$
For the actual $P$, every list-average frequency is between $p_0$ and $p_0+\epsilon$.

Write
$$
 \ell=xL,\qquad J=L+2arL',\qquad C=K+arL'.
$$
For independent uniform list indices, denote their two families by $B_1,B_2$. The family $B_1\vee B_2$ consists of all pairwise unions. The average log size of this product divided by $N$ is at most $x^2 J$. Indeed two copies of $P$ give $P$, and a copy of $P$ and a fixed leaf give a family of size $|P^{(j)}|$. All other products have one row.

For each ordered pair of indices draw independent uniform rows in the respective families. Average the entropy of their union conditional on the second row, computing this entropy **with both indices fixed**. The result divided by $N$ is at least $x^2 C-3\epsilon L$, by (3). Only the ordering with $P$ first contributes for a mixed pair. The error bound follows from $(1-\epsilon)^2\ge1-2\epsilon$, $\eta\le\epsilon L$, and total probability at most one.

We need both of the following strict margins,
$$
 \ell-x^2J>\frac{x^2}{3m},\qquad
 x^2C-p_0\ell>\frac{x^2}{m}\frac{a\ln2}{3}. \tag{4}
$$
For the first, divide by $x^2/m$ and use $L' = L-(b/m)\ln2$. This gives
$$
 m(L/x-J)=(c-1)L-b\big(L-a(b/m)\ln2\big)
 \ge(c-2)L-b\ln(1+1/b)>2\ln2-1>1/3.
$$
Here $a(b/m)\ln2$ was used inside the parentheses and $a\ln2\le L$. For the second, expansion of (1) gives
$$
 m(C-p_0 L/x)
 =(2-c)L+b\ln(1+1/b)+ar\ln2-(b/m)E.
$$
The middle log term is at least $b/m$. Thus it suffices that
$$
 ar\ln2-\frac{2L}a-\frac12(3/4)^a>\frac{a\ln2}3 .
$$
Indeed $r\ge 49/100$, $L\le(a+1)\ln2$, and the difference of the resulting lower bound and the target is positive at $a=16$ and increasing. The algebra in (4) uses $p_0=1/2+1/t$, with no approximation to the true list probabilities.

## 4. A single family

Write the list as $A_1,\ldots,A_t$. Use a separate copy of the $N$ blocks for every permutation $\pi$ of the list positions. The number of original blocks is $M=Nt!$. For each $i$ take the product
$$
 Q_i=\prod_\pi A_{\pi(i)}.
$$
Use $t$ further distinct points as labels. For every nonempty subset $S$ of indices, include all rows of $\bigvee_{i\in S}Q_i$ with **exactly** the label points of $S$ adjoined. Call the resulting family $F$. It is union-closed. In a union the labels unite, and two choices from the same $Q_i$ can be combined in $Q_i$ by its own union closure. The labels also make these parts of $F$ disjoint.

For $1\le j\le t$ let $b_j$ be the average log size of the product of unions of $j$ distinct list positions, divided by $N$. A part with $j$ labels has size $\exp(M b_j)$, since choices are independent across permutation blocks, and each subset of list positions occurs equally often. In particular
$$
 \ell-\eta\le b_1\le\ell,\qquad
 b_j\le b_1-\frac{x^2}{4m}\quad(j\ge2). \tag{5}
$$
For $j=2$, the average with replacement is $(1-1/t)b_2+b_1/t$, since each diagonal product gives back its input. The bound $x^2J$ on that average and (4) prove (5), using $\eta<x^2/(12m)$.

For $j\ge3$, a nontrivial product requires at least one occurrence of $P$ and no whole-ground entry. A union bound over a specified occurrence of $P$, then drawing without replacement, bounds its probability by $jx\lambda^{j-1}$. Every such product has size at most $|P|$, because repeated copies of $P$ merge and the rest give fixed rows. The factor $j\lambda^{j-1}$ is at most $3(9/16)^2=243/256$ for $j\ge3$, proving (5) here too.

## 5. The conditional entropy and frequencies of the result

Let $\rho$ be the fraction of members carrying two or more labels. By (5),
$$
 \rho\le 2^t\exp(-M x^2/(4m))<m^{-5},\qquad
 \frac{\ln |F|}{M}\le\ell+m^{-5}.
$$
For example $t<m^2$, $x>1/a$, $a^2<m$, $M\ge m^{12}$, so the exponential cost is greater than $m^{10}/4$ in the negative log. For the size bound use $|F|\le(t+1)\exp(Mb_1)$.

Conditional on having one label, the label is uniform over $[t]$. The frequencies of original points under that condition are precisely the actual list averages. Each added label has conditional frequency $1/t$. Hence
$$
 (1-\rho)p_0\le p\le p_0+\epsilon+\rho.
$$
This proves both frequency inequalities in the theorem.

For independent uniform $X,Y$ in $F$, condition additionally on both label sets, and keep just the nonnegative contribution from pairs with one label each. The two single labels are independently uniform, including the possibility of equal labels. In each permutation block the ordered list positions are therefore independent uniforms. With the labels fixed the rows have independent choices across the permutation blocks. Conditional entropy adds over these blocks, giving
$$
 \frac{H(X\cup Y\mid Y)}{M}
 \ge(1-\rho)^2(x^2 C-3\epsilon L)
 \ge x^2 C-5\epsilon L .
$$
For the last inequality use $x^2 C\le\ell\le L$.

By (4) the last expression is greater than
$$
 \left(p_0+\frac a{5t}\right)(\ell+m^{-5}).
$$
Indeed $(a/(5t))\ell=x^2 L/(5m)$. The available difference before the errors is at least $x^2(a/3-(a+1)/5)\ln2/m$, which exceeds $5\epsilon L+m^{-5}$ for $a\ge16$ by $x>1/a$, $L<a$, $m>2^a$. This completes the proof.

The [arithmetic replay](check_obstruction.py) checks the finite inequalities and a small illustration of the construction. The theorem uses the preceding estimates, without enumerating the large family. The much larger goal of proving Frankl or finding an actual counterexample remains open. This draft and code need independent review.

## 6. Replay

Run `python3 -IB check_obstruction.py | diff -u obstruction_checks.txt -` with Python 3.10 or later. For nine sample parameters the script bounds logarithms with rational endpoints using the series for $2\operatorname{atanh}((x-1)/(x+1))$ after scaling $x$ into $[1,2]$. It computes (1) from the original class sizes, checks (4), and verifies the final entropy and frequency bounds with errors. An illustration with $a=1,N=3$ and three list positions separately checks closure, product counts, frequencies and the conditional entropy identity by comparing prime exponents. This small illustration checks the identities only. It does not have the margins of the theorem.
