# Finite corrections to the seven sharp triple bounds

[Triple systems](../triple-systems/) · [Strict abundance](../triple-equality/) · [Exact checker](check.py) · [Replay](checked.txt) · [Research log](../ongoing.md)

**Research draft for independent review, 23 December 2026.** A counterexample with fewer than **3,533 members** can have at most three triples in each connected component of its triples. The four-triple component with a double intersection needs at least **6,345 members**. These are restrictions on the triple patterns in a counterexample. A family without triples is outside their scope.

## 1. An additive term at finite size

Mark a set $V$ on which the triples in a union-closed family $F$ are exactly one of the systems in the table, up to relabelling. Assume there is no singleton or pair contained in $V$ among the rows of $F$. Write $N=|F|$, $p_i$ for the uniform frequency of $i$, and $W$ for the sum of the positive weights $w_i$ in the [sharp triple paper](../triple-systems/main.tex). Then
$$
  W\max_{i\in V}p_i \ \ge\ \sum_{i\in V}w_i p_i
  \ \ge\ t+\frac{C}{N}.                                            \tag{1}
$$
The last two columns are necessary minimum sizes if **all marked frequencies are strictly below half**, with the parity indicated.

| System | Triples | $W$ | $t$ | $C$ | Odd | Even |
|---|---|---:|---:|---:|---:|---:|
| P1 | 123 | 9 | 4 | 1 | 11 | 20 |
| P2 | 123 345 | 141 | 69 | 47 | 79 | 126 |
| D2 | 123 124 | 110 | 54 | 66 | 121 | 176 |
| P3 | 123 345 567 | 938 | 466 | 804 | 425 | 582 |
| D3 | 123 124 356 | 559 | 278 | 429 | 473 | 660 |
| P4 | 123 345 567 789 | 2189 | 1093 | 4204 | 3533 | 4262 |
| D4 | 123 124 356 678 | 4345 | 2171 | 7344 | 6345 | 7794 |

To apply the table to a counterexample, take the support of an entire connected component of triples, where two triples are adjacent if they intersect. The [classification theorem](../triple-systems/) leaves only these seven components. No singleton or pair is possible. Indeed a singleton gives an injection by adjunction. For a pair, group by the exterior trace. In each nonempty group the full pair is present and offsets the empty trace on the pair, so the average intersection size is at least one.

## 2. Proof and an exact minimization

For each exterior trace $B$ put $H_B=\{A\subseteq V:A\cup B\in F\}$. Let $G$ consist of all unions of the displayed triples, including the empty union. Each nonempty $H_B$ is union-closed and stable under adjoining $G$. By the [paper's sharp lower certificates](../triple-systems/anc/sharp/), its score
$$
  S(H_B)=\sum_{A\in H_B}s(A),\qquad s(A)=\sum_{i\in A}w_i-t
$$
is nonnegative. This is the input from the paper. We improve the contribution of $H_{\varnothing}$.

One may adjoin the empty set to this fibre for the minimization since doing so decreases its score by $t$ if absent. It now contains $G$. The optional rows are
$$
 K=\{A\subseteq V: |A|\ge4\}\setminus G .
$$
Every selected $A\in K$ forces each member of $D(A)=\{A\cup g:g\in G\}\setminus G$. Suppose a set $E\subseteq K$ is already prescribed. On the remaining optional rows send nonnegative amounts from rows $A$ of negative score to rows $Y\in D(A)$ of positive score. Limit the total sent by $A$ to $-s(A)$ and the total received by $Y$ to $s(Y)$. For **any** such flow of value $f$,
$$
 S(H_{\varnothing})\ge S(G\cup E)
      -\sum_{A\in K\setminus E}(-s(A))_+ + f .                     \tag{2}
$$
In fact transfers from selected rows are covered by forced positive rows. Transfers from absent rows are covered by the negative costs already subtracted for those rows. No positive score is spent twice.

With $E=\varnothing$ the checker obtains the column $C$. It verifies the capacities and implications directly. The values are **exact minima for this fibre**. Take $G$ itself for every case except D4, where one adds $3678$, of score $-8$. The checker verifies these families are closed under union. No simultaneous attainment of all other fibre bounds by a counterexample is claimed.

Summing gives (1). If every marked count is below half, it is at most $(N-\delta)/2$, with $\delta=1$ for odd $N$ and $2$ for even $N$. Thus
$$
                (W-2t)N\ge \delta W+2C .                              \tag{3}
$$
Round up to the specified parity. When the empty set is absent one may use $C+t$ throughout.

## 3. Forcing an additional row

If $H_{\varnothing}$ contains any row outside $G$, except that in D4 we allow $3678$ without counting it as additional, the following replacements hold. P1 and D2 have no possible extra row.

| System | New $C$ | Odd | Even |
|---|---:|---:|---:|
| P2 | 78 | 99 | 146 |
| P3 | 877 | 449 | 606 |
| D3 | 488 | 513 | 698 |
| P4 | 4474 | 3713 | 4442 |
| D4 | 7777 | 6633 | 8082 |

For each eligible extra row $A$ use (2) with $E=D(A)$ and take the smallest result. Again a direct union-closed example attains each fibre minimum. For D4 without $3678$ the original argument recovers at least $7352$ since the remaining case without any extra row is $G$ itself.

For an increasing probability law on $F$, let $m$ be the least mass of a prescribed triple. In (1) replace $C/N$ by $m(C+t)-t\mu(\varnothing)$, taking absent mass as zero. To see this, integrate the indicators of the upper level sets of the mass function. Each level is union-closed and stable under all original triples. Its fibres have nonnegative scores. At levels up to $m$ its pure fibre contains the prescribed triples and earns at least $C$, with another $t$ whenever the empty row is absent. For the extra-row version include one such row in the minimum defining $m$.

## 4. Verification

Run from this directory with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py | diff -u checked.txt -
(cd ../triple-systems/anc && python3 -B verify_sharp.py && python3 -B check_sharp_expanded.py)
~~~

The first command checks the new offsets against integer witnesses, using the [archived data](https://github.com/long-mathematics/frankl-union-closed-sets/tree/bb318ed610553b75ac95c41fac675c0a5f51b83e/research/triple-systems/anc/sharp). The latter two check the underlying score inequalities. The classification is used only for the application to the possible connected components. The submitted paper and its certificates are unchanged.
