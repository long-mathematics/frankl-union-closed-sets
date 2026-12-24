# Four-set counts with a specified row

Research draft for independent review, 23 December 2026.

**Conditional result.** Assume the [ceiling of 963](../markedexterior/README.md) and its structural prerequisites for a normalized size minimum among counterexamples on at most fifteen points. On $875\le m\le963$ the [integer replay](replay.txt) gives $m<956.483$. Since the size is odd, **$m\le955$**. With the [579-set draft](../six/README.md) this leaves 189 odd sizes. This upper bound is only for that restricted minimum.

## A square on labelled positions

On the event $H$ of exactly three disjoint triples use uniform labels in the four blocks of sizes $3,3,3,6$, with the three triples uniformly ordered. For a position $A$ write $I_A=1_H 1_{A\in\mathcal F}$. These variables vanish off $H$. We know every product $\mathbb E I_A I_B$ when $|A|=4$ from the [pair coordinates](../fourpairs/README.md#pair-counts).

Fix a position $B$ of size 5 through 14. For each of the 1,365 four-sets $A$ use its block counts, the block counts of $B$ and those of $A\cap B$, sorting the first three blocks together. These data determine the pair up to permuting the triples and permuting within each block. Thus for fixed $B$, any two four-sets with these data can be mapped one to the other by a relabelling preserving $B$ as a set. If $B$ is a union of triples, it is already present on $H$, so in that case group the four-sets by their own block counts alone.

Let $S_i$ be the sum of $I_A$ over the $i$th group. For arbitrary integer weights we have
$$
 -\mathbb E\left(\sum_i w_i S_i + u 1_H + v I_B\right)^2\le0.
$$
This refines the [single-event test](../pairgrams/README.md#one-extra-event) by allowing different coefficients within one four-set orbit according to the position of $B$.

For groups $i,j$ and a representative $A_i$ in group $i$, the entry $\mathbb E S_iS_j$ is
$$
 |i|\sum_{A'\in j}\mathbb E I_{A_i}I_{A'}.
$$
Indeed the group acting on $i$ preserves $j$ and is transitive on $i$. For the coarser grouping when $B$ is forced, use the whole block symmetry group in this identity. The mixed entries with $1_H,I_B$ are the group size times the corresponding single or pair probability. The last two coordinates use $\Pr(H)$ and $\mathbb E I_B$.

[The generator](labelled.py) puts each first four-set in canonical position, applying the same permutation to its partner. [The labelled test](checklabel.py) checks all ordered pairs against direct block and intersection counts. It then checks every compressed entry for five choices of $B$ against direct summation and compares the expanded inequalities for test weights. The [1,063 directions](label16.json) were selected using two fractional solutions. Only the integer weights are needed for verification.

## Through a common subset

Fix $k\in\{1,2,3\}$. For every $k$-set $C$ and each $r\in\{3,\ldots,15\}$ let $N_r(C)$ be the number of members of size $r$ containing $C$. These counts apply to **all six triple types**. We use the same rank coefficients $w_r$ on every type.

On $H$, use canonical labels as above. Write $c$ for the block counts of $C$ up to the triple symmetry. For each such profile, group the four-sets $A$ by their joint orbit with $C$, using the counts of $A,C,A\cap C$. Let $S_C$ list the counts of present four-sets in these groups and append a constant one. Choose a coefficient vector $u_c$ for each profile. Off $H$ omit the entire second term inside the square. Then
$$
 -\mathbb E\sum_{|C|=k}
 \left(\sum_r w_r N_r(C)+1_H u_c^\top S_C\right)^2\le0 .
$$
The [incidence generator](incidence.py) expands this using three kinds of entries.

* For two ranks $a,b$, each ordered pair of rows with intersection of size $h$ contributes $\binom hk$ common choices of $C$. The number of possible ordered pairs is $\binom{15}a\binom ah\binom{15-a}{b-h}$. Multiply by the existing pair probability. The total is independent of the labelling.
* For the products within $S_C$, use the preceding representative calculation for one $C$ and multiply by the size of its orbit. No products between different profiles are needed.
* For a mixed entry, fix a representative four-set $A$ with counts $a$. A row $R$ of size $r$ has block counts $h,j$ inside and outside $A$. Multiply the pair probability by the orbit size of $A$ and $\prod_i\binom{a_i}{h_i}\binom{D_i-a_i}{j_i}$, where $D=(3,3,3,6)$. Choose $C$ inside $R$ by taking counts $t,v$ in these same parts, multiplying by $\prod_i\binom{h_i}{t_i}\binom{j_i}{v_i}$ and requiring $\sum_i(t_i+v_i)=k$. Add the result to the group indexed by $a,t+v,t$. For the constant coordinate simply count $R$ by its profile and choose $C$ inside it.

[The test](checkinc.py) compares each entry of all three kinds with direct summation on the [810-row example](../fourpairs/check_pair.py). It also evaluates the [60 incidence directions](inc17.json) and the following inequalities on this family.

## Three membership events

For two distinct four-sets and a specified row of size 5 through 14, take the three membership indicators $x,y,z$ restricted to $H$. We have $xz+yz\le z+xy$ and both other permutations, and
$$
 x+y+z\le1_H+xy+xz+yz.
$$
These hold by testing zero-one values on $H$ and vanish off it. Taking expectations gives [linear tests](triangles.py) on the same pair coordinates. We include [1,453 choices](tri17.json) from a previous fractional solution.

## Replay

The certificate uses 766,383 linear rows and the original 7,874 Gram blocks. The [transport argument](../transport/README.md) uses 876. Discovery used Gurobi on twelve threads. The [integer objective check](../planes/README.md#exact-bound) needs no optimizer. Run with C++20 and Python 3.10 or newer.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB checklabel.py
python3 -IB checkinc.py
tmp=$(mktemp -d)
g++ -O3 -std=c++20 -Wall -Wextra ../fibres6/profiles.cpp -o "$tmp/paired"
g++ -O3 -std=c++20 -Wall -Wextra ../sixranks/rank6.cpp -o "$tmp/ranks"
"$tmp/paired" > "$tmp/p"
"$tmp/ranks" > "$tmp/r"
python3 -IB replay.py "$tmp/p" "$tmp/r" | diff -u replay.txt -
```
