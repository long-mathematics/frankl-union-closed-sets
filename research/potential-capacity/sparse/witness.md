# How many coordinates witness a missing union?

For a proposed family $\mathcal A$ and a missing union $Z=A\cup B$, a coordinate witness is a set $W$ such that no member of $\mathcal A$ agrees with $Z$ on $W$. The projected family then fails to contain the union of the projections of $A,B$. The witness condition is equivalent to hitting all the symmetric differences $Z\triangle D$, $D\in\mathcal A$.

A useful sufficient bound for a small witness is the fractional hitting parameter
$$
 \delta=\max_{\lambda_i\ge0,\ \sum_i\lambda_i=1}
                 \min_{D\in\mathcal A}\sum_{i\in Z\triangle D}\lambda_i .
$$
Given any weights attaining a positive lower bound $\delta<1$, there is a witness of size at most $\lfloor\log m/[-\log(1-\delta)]\rfloor+1$. Sample that many independent coordinates with law $\lambda$. The expected number of still-compatible rows is strictly below one. Equivalently, repeatedly choose a coordinate that removes at least a $\delta$ fraction of the still-compatible rows. The average removed fraction under $\lambda$ gives that guarantee at every step. The case $\delta=1$ needs one coordinate.

## Logarithmic order is necessary even at six members per point

For each fixed $0<c<1/\log(5/2)$ and all sufficiently large $n$, there are separating systems on $n$ points with exactly $m=6n+2$ rows, including the empty set, top and every coatom, such that

- all coordinate counts are exactly $3n=m/2-1$;
- every nonempty row has size at least $n/5$;
- every projection onto $\lfloor c\log n\rfloor$ coordinates is the full Boolean cube;
- the union $Z$ of two designated rows differs from every member in at least $n/5$ positions.

Thus this $Z$ has $\delta\ge1/5$ even for uniform weights, and its minimum coordinate witness has order $\log n$. These systems fail union closure. Testing closure of distinct projected rows alone cannot distinguish them from a family that passes the same local tests. Counting actual omission-section unions can distinguish them on much smaller inputs, as [equation (3)](README.md) illustrates.

**Proof.** Besides the $n+2$ prescribed rows, take $t=5n$ labelled residual rows. Independently for each column choose exactly $h=2n$ positions uniformly to receive a one. Every column has the stated count, and distinct coatoms ensure separation. For each residual row its rank is binomial with mean $2n/5$ by independence across columns. Two different residual rows have per-coordinate disagreement probability $2h(t-h)/[t(t-1)]\to12/25$. Standard binomial tails and a union bound over $O(n^2)$ pairs show with probability tending to one that the rows are distinct and all residual ranks lie between $n/5$ and $4n/5$.

Let $Z$ be the union of the first two residual rows. Its limiting normalized distances from either parent, any fixed other residual row, the top and the empty set are respectively
$$
 6/25,\qquad 66/125,\qquad 9/25,\qquad 16/25 .
$$
For the third row the exact probability is the sum of the disjoint events in which both parents omit and the third includes the coordinate, or the third omits and at least one parent includes it. Three designated row bits in one column are a sample without replacement from $h$ ones and $t-h$ zeros. Their joint probabilities tend to those of three independent Bernoulli-$2/5$ bits. Each distance concentrates exponentially by independence across columns, and a coatom is one bit away from the top. A union bound now yields the fourth property.

Write $s=\lfloor c\log n\rfloor$. Choose small $\epsilon>0$ with $a=2/5-\epsilon>0$ and $c\log(1/a)<1$. Expose the first $\lfloor\epsilon t\rfloor$ residual rows. Conditional on any complete exposure so far, each required bit value in the next row has probability at least $a$ in its column. Different columns are conditionally independent. Hence any prescribed pattern on $s$ coordinates is absent with probability at most $\exp(-\lfloor\epsilon t\rfloor a^s)$. There are at most $(2n)^s$ choices of coordinates and pattern. The negative logarithm of the probability bound grows as a positive power of $n$, whereas $s\log(2n)=O((\log n)^2)$. Thus all the stated properties hold at once for some system.

## Finite example and exact verification

The checker ranks 320 residual positions in each of 64 columns by a fixed SHA-256 rule, selects the first 128 and adds the prescribed 66 rows. Verification uses the resulting concrete masks and integer operations. The 386 distinct rows have common degree 192 and minimum positive rank 16. All $16\binom{64}{4}=10{,}166{,}016$ four-coordinate patterns occur. For the union of rows zero and one, the minimum Hamming distance from the family is 14. Coordinates $(0,1,9,51,60)$ distinguish that union from every row. Coverage on every four coordinates proves that five is the exact minimum.

For every pair $i,j$, the union of all rows avoiding both is exactly $U\setminus\{i,j\}$, but none of these 2,016 unions belongs to the system. Each new claim here can therefore be checked against the same sparse input with a positive or negative answer depending on the mathematical test. The checker also tests the logarithmic potential and omission identities on all 2,271 four-point union-closed systems containing the empty set and top and checks equality in the pair bound on projective planes of orders 2, 3, 5, 7 and 11.
