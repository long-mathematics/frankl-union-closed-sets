# Equality at thirty unpaired incidences

29 December 2026 · Computer-assisted argument for independent review · [Setup and lower bound](six.md) · [Checker](thirty.py) · [Certificates](thirty.jsonl.gz)

Assume a smallest normalized strict counterexample has $2h+1$ rows, exactly three tight points $T=\{1,2,3\}$ of degree $h$, and equality in the [bound of 30](six.md). We classify the remaining trace counts. **We do not know whether the surviving profile is possible.**

* The three unpaired counts are $(10,10,10)$. Thus if any count differs from ten the sum is at least 32.
* Projecting off $T$ gives the empty base, $N$ nonempty full bases (all eight traces), and precisely the nine defective bases below. In particular $2h+1=8N+19$ and $W=54$ traces are missing over nonempty bases.
* There are at least three distinct exterior points of degree $h-1$. Each $S_i$ is properly contained in $H_i$ and in no other $H_j$. There is a full base $B_i$ with $S_i\cup B_i=H_i$.

| Bases | Traces at each base | Masks |
| --- | --- | --- |
| $A_1,A_2,A_3$ | Only the empty trace | $1,1,1$ |
| $S_1,S_2,S_3$ | Only the singleton $\{i\}$ at $S_i$ | $2,4,16$ |
| $H_1,H_2,H_3$ | All four traces containing $i$ at $H_i$ | $170,204,240$ |

The three $B_i$ need not be assumed distinct. The earlier [151-set bound](../../../entropy/finite/universal-frontier/universal151/) ensures $N>0$.

## 1. Coupling closure and degree constraints

Use the full enumeration of [Sections 3 and 4](six.md#3-passing-to-three-marked-points) at sum 30 instead of below it. There are at most ten defective bases, hence at most 70 missing traces. The same size check works since $4(q-1)\ge76$ for $q$ projected bases. The six-row separation and pair support filters are unchanged.

A replacement can depend on whether specific defective bases satisfy

$$
B_i\cup B_j=B_k. \tag{1}
$$

Here the indices refer to the ordered list in a certificate. The labels in the displayed table are reserved for the one survivor. In the **yes** branch the signs of every exterior column on these bases satisfy $\epsilon_k=\max(\epsilon_i,\epsilon_j)$. Test the exterior degree inequality only on sign vectors satisfying this constraint. In the **no** branch omit just this triple from the closure test. All other earlier constraints remain in force, including those inherited from previous splits. This is valid also for $k=i$ or $k=j$, when the test asks about inclusion. We never infer that failure of (1) implies failure of the sign equation for an individual point.

The [replay](thirty.txt) eliminates 17,140 profile and parity cases. Nine use case splits. There are 17,165 checked leaves in all. A leaf is an array of replacement masks. An internal node is an array containing the triple, the yes subtree and the no subtree. The checker regenerates the profiles and requires exact coverage except for the displayed profile, with both parities left open. The masks imply the row count and $W$ directly. For each mark there are five unpaired rows on the zero side (three $A$ and two $S$) and five on the one side (one $S$ and four rows over its $H$).

The search tried replacements ordered by fibre size, then used Z3 to search over individual masks and split difficult cases. The proof only uses the supplied replacements and exhaustive checks. Run with Python 3.10 or later and the standard library.

```sh
set -eo pipefail
python3 -IBS six.py | diff -u six.txt -
python3 -IBS boundary.py | diff -u boundary.txt -
python3 -IBS thirty.py | diff -u thirty.txt -
python3 -IBS survivor.py
```

## 2. Constraints on the survivor

The [local checker](survivor.py) verifies the mask products and sign implications below. It fixes one mark by symmetry and uses the last index as a sentinel for full bases.

For each exterior point write $a_i,s_i,c_i$ for its signs on $A_i,S_i,H_i$, respectively, using one for present and minus one for absent. Write $a,s,c$ for the sums of these three groups and $f$ for the sum of signs on full nonempty bases. The signed degree on nonempty rows is

$$
O=8f+a+s+4c\le-2.
$$

Every smaller union-closed family of nonempty sets has a strict majority point, by adjoining the empty set. We use this on the following replacements, all of which keep the full bases with the new full cube. Each new row has nonempty exterior. In checking closure, an output $H_i$ requires an input $H_i$ or $S_i$: otherwise each input has an old trace missing $i$, which is impossible. A defective output with only one trace requires both inputs to have their old trace unions confined to that trace.

**A full partner is necessary unless another defective base helps.** Keep the three $A$ bases and the three $H$ bases unchanged. Retain just $S_i$ among the singleton bases and change its trace to empty. This removes two rows and leaves each marked degree at half the new nonempty size. Indeed the three $H$ bases contribute total sign four at each mark and the four bare rows contribute minus four. Exterior signs cannot increase by more than two.

Thus closure must fail. A changed input is required, so the union uses $S_i$. Its old trace included $i$, hence the only possible defective outputs were $S_i$ and $H_i$. The former still works with the bare trace. For failure at $H_i$ the other input must be different from $H_i$, whose new traces all contain $i$. In particular $S_i\subsetneq H_i$.

**Off-diagonal inclusions are impossible.** Fix distinct $i,j,k$ and let $b=N\bmod2$. Erase all three marks, keeping just the full bases, $S_i,H_i$ and, if $b=1$, $H_k$. This is closed. No discarded singleton or empty-trace base can be generated by these inputs, and an output $H_j$ would require $S_j$ or $H_j$. The new size is even, so an exterior winner satisfies

$$
f+s_i+c_i+b c_k\ge2.
$$

If $S_i\subseteq H_j$, then $s_i\le c_j$. Substitution gives

$$
O\ge11-7s_i-4c_i+4c_j+(4-8b)c_k\ge0,
$$

since $-7s_i+4c_j\ge-3$. This is impossible. Consequently $H_j$ cannot be contained in $H_i$ either.

**No $A$ base is contained in any $H_i$.** Introduce two fresh marks. Keep the $A$ bases bare, discard all $S$ bases, put only the doubleton over $H_i$, and put the two different principal upsets generated by singletons over $H_j,H_k$. These traces are upward closed, and any output at an $H$ base requires that base as input. An output at an $A$ base can only use bare inputs. Both fresh points balance exactly. The even nonempty size gives an exterior winner with

$$
G=4f+a+2c-c_i\ge2,\qquad 2G-O=a-s-2c_i\ge6.
$$

This forces $c_i=-1$ and $a\ge1$. Since $2G-O\le8$ and $G$ is even, $G=2$. Reducing its expression modulo four using odd $c$ gives $a\equiv3\pmod4$, so $a=3$. The winner therefore belongs to all three $A$ bases and misses $H_i$. Returning to the failed replacement above, the other input can now only be a full base, proving the full partner assertion.

**Three distinct points just below the maximum.** Again introduce two fresh marks. Keep the $A$ bases bare and give $H_i$ the principal upset generated by the first fresh point. Give both other $H$ bases the principal upset generated by the second. Keep only $S_i$ with the first singleton. Every output at $H_i$ receives the first point from $H_i$ or $S_i$, and the other $H$ outputs receive the second from themselves. Outputs at retained singleton or bare bases also preserve closure, and discarded bases cannot be generated. Both new points balance. For an exterior winner,

$$
G=4f+a+s_i+2c\ge2,\qquad
6\le 2G-O=a+s_i-s_j-s_k\le6.
$$

Thus $O=-2$, the winner has degree $h-1$ originally, belongs to every $A$ base and to $S_i$, and misses both other $S$ bases. The three choices of $i$ give distinct points. These constraints use minimality but do not yet exclude the profile.
