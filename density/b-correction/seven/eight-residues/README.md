# Eight-cube Walsh residues and two-coordinate sections

For every subset of the eight-cube with one absolute singleton imbalance of two and seven zero singletons, $I+B\ge g(c)$ at all densities $c\le1/2$. The exact residue test excludes violations in all forty sizes left by the scalar reflection estimate for this imbalance. Together with the [seven-cube note and its eight-cube scalar sieve](../), this covers every **positive** singleton correction in dimension eight. For zero singleton correction the tests below exclude violations at 21 of the 64 positive even sizes. The 43 others appear in the replay. These are weak inequalities; the test here does not classify ties.

## Combining reflection, Parseval and the integer gap

Put $U=128$, $k=|A|\le128$, $E(k)=\sum_{t<k}\operatorname{popcount}(t)$, $H=9k-2E(k)$ and $w=8k-2e(A)$. The boundary is $w$ in edge units, $g=H/U$, and $V=k(256-k)$. Define the integer Walsh sums and their level masses by
$$
 s_S=\sum_{x\in A}(-1)^{\sum_{i\in S}x_i},\qquad L_l=\sum_{|S|=l}s_S^2.
$$
For the sign function $f=2\mathbf1_A-1$, its nonconstant coefficients are $s_S/U$. Parseval and total influence give $\sum_{l\ge1}L_l=V$ and $\sum_{l\ge1}lL_l=Uw$. Write $b=\sum_i|s_i|\in\{0,2\}$. Both cases require $k$ even. By reflecting and permuting axes we can put $s_8=b$ at the marked coordinate and set all other singletons to zero, so $L_1=b^2$.

Suppose $\Delta=H-w-b>0$. This integer is even, hence $w\le H-b-2$. The exact [coordinate-reflection estimate](../../reflections.md), with the actual profile cost on the single marked coordinate, gives
$$
 8U(H-w)\le U R+6L_1+2L_3-2L_5-6L_7,\qquad
 R=E(k+b)+E(k-b)-2E(k)+(k+b-128)_+.
$$
Indeed all other directions have zero imbalance and hence zero reflected-profile cost. Eliminate $L_3$ using $Uw=2V-L_1+L_3+2L_4+3L_5+4L_6+5L_7+6L_8$. Then
$$
 4L_4+8L_5+8L_6+16L_7+12L_8
 \le 2UH-4V+8b^2+U(R-10b-10\Delta). \tag{1}
$$
The checker first uses the largest possible right side, at $\Delta=2$.

## Level costs modulo eight

For each pair $i,j$ let $a_{ij}$ count rows containing both. Form a graph whose edge $ij$ is present if $a_{ij}$ is odd. For a set of coordinates $S$ write $p(S)$ for the parity of the number of graph edges induced by $S$. Expanding $\prod_{j\in S}(1-2x_j)$ and discarding terms divisible by eight gives
$$
 s_S\equiv k(1-|S|)+b\mathbf1_{8\in S}+4p(S)\pmod8.
$$
For a given marked graph, taking the least possible absolute representative in each residue class gives simultaneous lower bounds $L_l\ge Q_l$. The respective minima over graphs of the left side of (1) using $Q_l$ are:

| $k\bmod8$ | 0 | 2 | 4 | 6 |
|---|---:|---:|---:|---:|
| $b=0$ | 0 | 2064 | 3136 | 2064 |
| $b=2$ | 2848 | 2352 | 3936 | 2352 |

Graph enumeration needs no graph library or supplied graph catalogue. Enumerate all $2^{15}$ graphs on six vertices, identifying permutations by explicitly marking the full orbit. To the 156 representatives adjoin a seventh vertex with any of 64 neighborhoods, then a marked eighth vertex with any of 128 neighborhoods. Every marked graph on eight vertices is represented. Store the counts of odd induced subgraphs by number of vertices and presence of the mark. This leaves 40,100 distinct histograms. The second coordinate in a pair needs no separate mark.

## A consistency check using second-level coefficients

Each individual $s=s_{ij}$ fixes the sizes of all four two-coordinate sections. For signs $\epsilon,\eta\in\{-1,1\}$ these sizes are
$$
 x_{\epsilon,\eta}=\big(k+\epsilon s_i+\eta s_j+\epsilon\eta s\big)/4.
$$
Each must be an integer between zero and 64. Within each six-dimensional section Harper gives at most $E(x)$ edges. Between adjacent sections there are at most the smaller of their sizes many edges. Thus a possible $s$ must satisfy
$$
 \sum_v E(x_v)+\sum_{uv\in E(Q_2)}\min(x_u,x_v)
 \ \ge\ (8k-H+b+2)/2.
$$
The checker maximizes $s^2$ over integers satisfying this condition and the pair's graph parity. Summing the resulting ceilings over the 28 pairs bounds $L_2$ above. Independently, Parseval and the first spectral moment give
$$
 L_2=3V-2b^2-Uw+\sum_{l\ge4}(l-3)L_l.
$$
Substitute $w\le H-b-2$ and $L_l\ge Q_l$ for the same graph. Exclude that graph if the lower bound exceeds the upper bound, or any of its nonempty pair classes has no allowed value. This excludes seven additional balanced sizes. All tests are necessary conditions, so surviving graph data imply no existence claim.

Run the checker with C++17. The per-size output distinguishes cells excluded by the signed scalar bound, those added by the residues, those added by the pair projections and all remaining cells.

```sh
g++ -O3 -std=c++17 -Wall -Wextra -pedantic check.cpp -o /tmp/frankl-eight-residues
/tmp/frankl-eight-residues | diff - checked.txt
```
