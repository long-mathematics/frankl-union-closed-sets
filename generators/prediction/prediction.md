## Upper bound from incidence counts

Choose a uniform union and a deterministic representation $C$, a subset of the generators with that union. Its entropy is $\ln m$ by injectivity. The $d$ bits at each point are all zero exactly when the point is missing. Their entropy is at most $h(p_v)+p_v\ln(2^d-1)$, by first revealing whether the vector is zero. Summing the entropies of these vectors counts each bit at least $k$ times in the chain rule, since restricting the preceding history cannot reduce conditional entropy. As $gk=d|V|$, concavity gives
```math
J\le \frac{h(P)+P\ln(2^d-1)}d. \tag{H}
```
This upper bound increases up to $P=1-2^{-d}$. For the two unbounded ranges in Theorem 3 use $k_0=5$ or $6$ in (L) and (H) at the proposed threshold.

## A sharper upper bound from predicting the next bit

Choose $C$ inclusion-minimal, breaking ties deterministically. Every selected generator has a private point. Reveal $C$ in a uniformly random order independent of $C$. For the bit $b=C_e$ of a generator $e$, let $s$ be the sorted tuple of the $k$ counts of selected neighbors in its respective stars. The type $(s,b)$ has $0\in s$ if $b=1$. Write $n_j$ for the multiplicity of $j$ in $s$.

At prediction time only earlier choices are visible. Record the sorted tuple $c$ of pairs of numbers of earlier ones and earlier zeros in each star. For a star with total $t$ ones the multiplicity of the history $(i,j)$ is $\binom ti\binom{d-1-t}j$. Multiply across the stars, aggregate after sorting, and divide by
```math
(1+k(d-1))\binom{k(d-1)}{\sum(i+j)}.
```
This gives the exact history law for any fixed type because the order is random and the neighbor sets are disjoint. Let $q_c\in(0,1)$ be any prediction for $b=1$, and set
```math
L(s,b)=\mathbb E_{c\mid s}\big[-b\ln q_c-(1-b)\ln(1-q_c)\big].
```
The entropy chain rule and nonnegativity of relative entropy give $J\le\mathbb E L(s,b)$ for a uniformly chosen $e$ and union. This holds for every prediction table, regardless of how it was obtained.

For $1\le i<d$ set
```math
A_i=b(d-i)n_{i-1}-(1-b)i n_i,\qquad Z=-(1-b)n_0/k .
```
Then $\mathbb E A_i=0$. Each point with $i$ selected neighbors contributes $i(d-i)$ on its selected incidences and $-i(d-i)$ on the other incidences. Also $\mathbb E Z=P-1$ by counting absent points. Hence if $P\le p$, then for arbitrary prices $a_i$ and $w\ge0$,
```math
J\le \max_{(s,b)}\left(L(s,b)-\sum_{i=1}^{d-1}a_i A_i-wZ\right)+w(p-1). \tag{U}
```
The maximum runs over all the types specified above, even if some cannot occur.

## Rational certificates

The files `k4.json` and `k5.json` give predictions and prices scaled by $10^8$. Histories are indexed by first appearance when generating sorted tuples $s$ in lexicographic order. Start with the empty history and extend it one star at a time, looping over accumulated histories in insertion order and then over $i,j$ in increasing order, sorting after each extension. After all the predictions the files give $a_1,\ldots,a_{d-1},w$. The checker enumerates 25 types and 126 histories for $(k,d)=(4,3)$, and 91 types and 2,002 histories for $(5,4)$.

For reference, these are the results rounded **outwards**. Here $p$ is the threshold being ruled out and $x$ is the Bernoulli parameter. The last line is an independent simpler check with $a_1=x$.

```math
\begin{array}{rr|rr|rr}
 d& k_0& p&x&\text{lower bound on }J&\text{upper if }P\le p\\\hline
 3&4&.51135&.308&.53479234&.53477825\\[0pt]
 3&5&.5307&.332&.57474079&.57465185\\[0pt]
 4&5&.5315&.254&.48779012&.48771800\\[0pt]
 4&6&.5122&.273&.52006220&.51997820\\[0pt]
 3&15&.765&.450&.67798253&.67795632
\end{array}
```

Each lower bound exceeds its upper bound, proving the claims. The verifier `verify_generators.py` uses `twins.py` for the mixed groups. Logarithms are enclosed by reducing to $1\le z\le2$ and summing the first 21 terms of the odd-power series for $`2\mathop{\mathrm{arctanh}}\nolimits((z-1)/(z+1))`$. After multiplication by $10^{18}$ each term is rounded down and the remaining tail is less than one unit. Adding 22 units gives an upper bound for each reduced logarithm, including $\ln 2$. Optimization was used to find the tables. Only their rounded entries and the finite inequalities are needed to verify them.

## Combining the ranges

**Corollary.** Let all generators have the same size, let distinct generators meet in at most one point, and let each point belong to exactly three generators. Then Frankl's conjecture holds without an incidence-girth assumption.

For $k\ge4$ use Theorem 3. For $k\le3$ the incidence graph is subcubic. By [Bruhn, Charbit, Schaudt and Telle, Theorem 12](https://arxiv.org/pdf/1212.4175), on the point side some vertex occurs in at most half of the maximal independent sets. The correspondence recalled at the beginning of the next chapter identifies these occurrences with absences from unions, proving the corollary. This last step does not give a strict improvement over one half.

The every-point argument also gives an existence result for uniform size $k\ge8$ with point degrees **at most** three. If the maximum degree is three, apply the preceding chapter. If it is two, apply Theorem 1. In degree one the generators are disjoint and each point occurs in exactly half the unions.
