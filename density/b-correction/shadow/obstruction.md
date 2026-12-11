# How close can many nonempty root classes get to half the cube?

Fix a dyadic $\beta\in[1/4,1/2)$. On arbitrarily large $n$ there are separating union-closed families of density exactly $\beta$ with union $[n]$, all $n$ external-shadow classes nonempty, $n-O(\log n)$ coordinates of frequency strictly below $1/2$, and $|S|/2^n\to1/2$. Consequently these hypotheses allow no positive density-only saving on the half-cube shadow bound. A genuine counterexample must satisfy the directional strict inequalities on **every** coordinate. This construction leaves that question open.

## Exact half without directional restrictions

Use two flag bits and $d=n-2$ tail bits. Take the entire tail cube in slice $00$ and an up-set $H$ in slice $11$. All unions belong to the family. The shadow consists precisely of slices $01$ and $10$, so its density is one half, regardless of $|H|$. Varying $|H|$ from zero to $2^d$ realizes every available family density between one quarter and one half. For $|H|>0$ the family contains the top row. At $\beta=1/4$ the four-point family with masks $0,6,9,15$ has full ground and half shadow; taking its product with a full cube preserves both densities. This unrestricted sharpness is consistent with the [census](census.txt).

## All root classes and almost all signs

For sufficiently large $d$, take $k=\lceil2\log_2 d\rceil$ controls $C$, $\ell=\lceil\log_2(4d)\rceil$ auxiliary tail points $E$ and the remaining $d-k-\ell$ tail points $D$. Write $M=2^d$ and fix $c_0\in C$. Start with the whole tail cube and remove three disjoint collections.

1. Remove all words avoiding $C$ and meeting $D$. This removes $2^{d-k}-2^\ell$ words.
2. Remove the $k-1$ singleton controls other than $c_0$ and the $\ell$ singleton auxiliary points.
3. Remove $\{c_0\}\cup B$ for every $B$ in a down-set on $D\cup E$ of size $T=2^\ell-(k-1)-\ell$. Require this down-set to include the empty word, every singleton, and the pair consisting of each nonpivot point with a fixed pivot in $E$. This initial down-set has size $2(d-k)\le T$ for all sufficiently large $d$. Extend to size $T$ by adding words in order of increasing size, breaking ties arbitrarily.

Call the family left over $G$. Its complement is simply rooted. In (1), choose any present point of $D$. In (2), choose the singleton point. In (3), choose $c_0$, using the down-set property. All subsets containing the chosen root remain in the complement, so $G$ is union-closed. It contains the empty and top tail words and misses every tail singleton. The number of holes is $M/2^k$. Each point of $D$ occurs in $2^{d-k-1}$ holes from (1), and at least two more from (3). Consequently its degree in $G$ is at most $|G|/2-2$.

Let $H$ be the up-set on tails whose control masks belong to the last $2^k(4\beta-1)+1$ binary control words. For a fixed dyadic $\beta<1/2$ and sufficiently large $k$ this is a positive integer strictly less than $2^k$. $H$ has density $4\beta-1+2^{-k}$ on the tail and uses no restrictions on $D\cup E$. Take $(00,G)$ and $(11,H)$. To distinguish the flags, remove the $11$-row whose tail is the first allowed control mask with no other points, and insert $(10,\mathrm{top})$. Removing a minimal word leaves the tail up-set closed upwards. The new row unions with any $00$-row to itself and with any $11$-row to $(11,\mathrm{top})$. Thus the resulting family is union-closed, contains the ground set, and has precisely $|G|+|H|=4\beta M$ rows.

The tail columns are separated. Words with two or more controls were never removed from $G$, so they can distinguish pairs of tail points (use $k\ge3$). A $00$-row containing any specified tail point distinguishes that point from either flag. The inserted $10$-row distinguishes the flags. Every tail shadow class is nonempty because the $00$-row with empty tail is present and its singleton tail neighbors are absent. Every $y\in G$ supplies two unequal-flag shadow words, apart from the single inserted word. Thus
$$
 2|G|-1\ \le |S|\le2M.
$$
Both flag classes are nonempty. The modification increases the degree of each $D$ point by one and preserves the family size. The $H$ contribution was $|H|/2$, so all $D$ points remain strictly rare. Both flags are strictly rare for sufficiently large $k$ since $|H|<|G|$ then. There are at most $k+\ell=O(\log n)$ other coordinates. The lower bound on the shadow fraction is $\tfrac12(1-2^{-k})-1/(4M)$, which tends to one half.

For example, at $n=1000$, $k=20$, $\ell=12$ and $\beta=5/16$, the construction guarantees at least 968 strict directions and shadow density greater than $0.4999995$. The [checker](check.py) verifies that parameter calculation and reconstructs smaller finite instances, checks union closure by zeta recursion on the entire cube, tests separation, counts the individual edge directions, and verifies the [root-class inequality](README.md). The sample parameters use fewer controls than the asymptotic prescription and meet all finite construction constraints. [Exact outputs](checked.txt)
