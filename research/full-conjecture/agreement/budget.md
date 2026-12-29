# A joint bound for overlapping agreement tests

29 December 2026 · [Agreement rule](README.md) · [Trace replacements](../deletion-transport/replacements.md) · [Checker](overlap.py) · [Output](overlap.txt)

In a normalized minimum of size $m=2D+1$, choose a set $T$ of $k\ge3$ tight points such that each union-irreducible row meets $T$ in at most one point. This includes **all three tight points when there are exactly three** by the [two-deletion argument](../projection/README.md#exactly-three-tight-columns-of-a-minimum).

Erase $T$ and call each distinct projected set a base. Let $L_B$ be the traces on $T$ occurring at base $B$. Only the empty row lies over the empty base, since otherwise a singleton would occur. Write

$$
W=\sum_{B\ne\varnothing}(2^k-|L_B|).
$$

For a point $x$ outside $T$ put $s_x=D-\deg(x)$. For a pair $i,j$ in $T$ let $G_{ij}$ consist of rows where the two bits agree. The margin $g_{ij}(x)$ is twice the degree of $x$ in that family minus its size.

## Three pairs share one bound

For each pair define

$$
C_{ij}=\sum_{B\ne\varnothing}\left|\sum_{A\in L_B}v_i(A)v_j(A)\right|,
\qquad v_i(A)=2\mathbf1_{i\in A}-1 .
$$

Then for **any** triple $I\subseteq T$,

$$
\sum_{ij\in\binom I2} C_{ij}\le 9W/11,
\qquad 2(g_{ij}(x)+s_x+1)\le C_{ij}. \tag{1}
$$

In particular if every pair of the triple has an exterior strict majority point in its agreement family, choose one $x_{ij}$ per pair, allowing repetitions. Then

$$
W\ge\tfrac{44}{3}+\tfrac{22}{9}\sum_{ij\in\binom I2}s_{x_{ij}}.
$$

Thus for $W=32$ at least one of those witnesses has original degree at least $D-2$. The argument works without assuming the three witnesses coincide. It does not guarantee they exist outside $T$.

**Proof.** The second inequality follows by expanding twice the agreement indicator as $1+v_iv_j$. The original sign of $x$ is $-1-2s_x$ and the empty row contributes $-1$ to the cubic sum. On each remaining base $v_x$ is constant.

For the first inequality, inside a nonempty base fix the bits in $T\setminus I$. The slice $L$ on $I$ is upward closed inside the cube on its available points. Indeed if some trace at the base contains a point, a generator below that row supplies just this one mark, and can be adjoined to any row over the base. Put $w=8-|L|$ and $r=\sum_{A\in L}\sum_{i\in I}v_i(A)$. The local inequality is

$$
11\sum_{ij\in\binom I2}\left|\sum_{A\in L} v_i(A)v_j(A)\right|\le9w+8r.
$$

Here is a short verification. For odd sizes the three absolute moments are all one. At sizes one and seven this follows immediately. At size three the two predecessors of the top differ from it in different positions, so each pair takes both parities. Size five follows by applying the same observation to the missing bottom and two singletons. At sizes one, three, five and seven the least possible $r$ is respectively $-3,-1,5,3$. For three rows one has the top and two immediate predecessors on the available points. For five rows the available cube has dimension three and the missing downset consists of the bottom and two singletons. At sizes two and six the two present or two missing rows respectively differ in one bit, giving absolute sum two and $r\ge-4$ or $r=4$, respectively. At size four the slice is a square or the top with its three neighbors. All moments vanish and $r\ge-4$. The empty and full slices are immediate.

Sum over the slices, using the triangle inequality within each base. The $w$ terms sum to $W$. The $r$ terms cancel since each tight point is present in exactly half the nonempty rows. This proves (1).

The coefficient $9/11$ is sharp for this local summation even with all three balances imposed. Take three slices each consisting of the empty trace and a different singleton, and four copies of the seven nonempty traces. The first three contribute $-4$ to each point's total sign and the other four contribute $+4$. Thus $W=22$ and all three $C_{ij}=6$. This is a statement about slice data only. The earlier replacement argument excludes this small $W$ for an actual minimum with exactly three tight points.

## Consequences at the old boundary

Assume exactly three tight points and $W=32$. Use the eleven remaining profiles in the order of the [replacement replay](../deletion-transport/replacement_checks.txt), with bits $1,2,4$ denoting the three points. With $q$ bases we have $m=8q-39$. For **every** remaining profile the multiplicities of traces of sizes $0,1,2,3$ are respectively

$$
q-6,\quad q-4,\quad q-5,\quad q-6
$$

per individual trace. Thus the three points themselves just balance the all-versus-none test. Each pair agreement family has $4q-21$ rows and the third point has margin one.

There is a dichotomy. Either there exists a union-closed family of $(m-5)/2$ nonempty sets with a unique strict majority point that misses some row, or **every pair** has an exterior winner. Indeed if a pair has no exterior winner, delete the empty row of its agreement family. Only the third point has a strict majority by the margins above, and $q-6>1$ since the listed profiles already have at least eight nonempty bases. This is the [unique-abundance reduction](README.md#a-reduction-to-unique-abundance), not a strict Frankl counterexample.

The exact joint margins give the following further restrictions for the second alternative.

* In profiles 1 and 2 a winner for one pair wins all three, has slack two, and has margin four among rows constant on the whole triple.
* In profiles 3 through 9 a point of slack one must win both the first and second pairs. In profile 4 a distinct point of slack two must win the third pair.
* Profile 10 forces the first alternative. The first pair has no exterior winner.
* In profile 11 at least two distinct exterior winners are required, including one of slack one.

Pairs are ordered $(1,2),(1,4),(2,4)$. To check the claims, take an arbitrary exterior point, assigning independent signs $\epsilon_B=\pm1$ to the defective bases. Write $f$ for the signed sum on nonempty full bases. Use the greatest integer $f$ of the required parity satisfying

$$
8f+\sum_B\epsilon_B|L_B|\le-2
$$

with sums now over defective bases. This relaxation need not respect actual incidence relations. Compute each margin by counting agreeing traces in place of all traces, replacing 8 by 4 for pairs or 2 for the triple and subtracting one for the empty row. The maximum pair margin is less than eight throughout, so decreasing $f$ by two cannot give any winner. The [output](overlap.txt) lists all surviving tuples of three pair margins, triple margin and original slack. It gives necessary conditions, without asserting realizability.

Run `python3 -IBS check_replacements.py | diff -u replacement_checks.txt -` in the sibling `deletion-transport` directory first, then `python3 -IBS overlap.py | diff -u overlap.txt -` here. The second script also checks the local inequality on all admissible slices.
