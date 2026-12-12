# Counting distinct unions using one marker per set

Research draft for independent review · 11 December 2026 · [Averaged inequality](equivalence.md) · [Exact checks](pivotal_checks.txt)

**Result.** The [averaged inequality equivalent to Frankl](equivalence.md) holds for arbitrary mixtures of the following families. Start with a fixed row, then freely choose which generators to add to it. Each generator must have a point outside the fixed row belonging to no other generator of that family. All other overlaps are unrestricted, including overlaps between different families.

The proof gives fixed weights for all pairs and an inequality for **any number** of factors. The earlier [packing argument](transfer.md#2-a-fractional-packing-test) proves a different conclusion for restrictions with private points. Here we bound the number of distinct outputs of the union operation itself.

## 1. A bound for an arbitrary list of sets

Let $G_1,\ldots,G_m$ be any list of nonempty finite sets, allowing repetition and containment. Mark $v_j\in G_j$ for each $j$, allowing the marks to coincide. Write $d_j$ for the number of list entries containing $v_j$, including $G_j$. Then
$$
 \boxed{\quad
 \log_2|\{\bigcup_{j\in S}G_j:S\subseteq[m]\}|
 \ \ge\ \sum_{j=1}^m 2^{1-d_j}.
 \quad} \tag{1}
$$
It suffices to observe the output only at the marked points.

**Proof.** Use a bit $x_j$ to select $G_j$. The observed coordinate for $j$ is the OR of the bits indexed by a set $D_j$ of size $d_j$ containing $j$. We induct on the number of bits. The empty list has one output.

Choose a smallest $D_j$, of size $d$. Set all its bits except $x_j$ to zero. The output at $v_j$ now reveals $x_j$. In each of the two branches delete all indices of $D_j$. In the one branch also delete any remaining index whose observation contains $x_j$, setting that deleted input to zero. Keep only observations at the surviving indices. They are still ORs containing their own bit.

Let $L_0,L_1$ be the log counts of these reduced outputs. Since the branch bit is visible, the original log count is at least
$$
 \log_2(2^{L_0}+2^{L_1})\ge1+\tfrac12(L_0+L_1).
$$
The removed group $D_j$ has total charge at most $d\,2^{1-d}\le1$. For every index outside it whose observation contains $x_j$, the charge in the zero branch at least doubles, paying its original value after averaging. Every other outside index survives in both branches with at least its original charge. Apply induction. This proves (1).

The proof works with an independently chosen marker per index and arbitrary OR neighborhoods containing that index. In particular it is valid to choose a least frequent point in each set. A repeated set may still have positive charge. Its contribution is paid by the same group calculation.

## 2. Products of families with private points

For each $a=1,\ldots,s$ let
$$
 A_a=\left\{T_a\cup\bigcup_{j\in S}G_{aj}:S\subseteq[m_a]\right\}.
$$
Choose markers $v_{aj}\in G_{aj}$ outside $T_a$ and every other $G_{ak}$ in that factor. Reading them gives $m_a$ independent fair bits in a uniform row of $A_a$, so $\log_2|A_a|=m_a$. Give one bit of weight to each such marker, zero elsewhere. Let $q_i(A)$ be the omission probability of $i$ in a uniform row of $A$.

Then
$$
 \boxed{\quad
 \log_2|A_1\vee\cdots\vee A_s|
 \ \ge\ \sum_{a=1}^s\sum_i w_i(A_a)
              \prod_{b\ne a} q_i(A_b).
 \quad} \tag{2}
$$
As usual the product family consists of all distinct unions of a row from each input family.

Indeed suppress the points of $\bigcup_a T_a$. Markers there have zero contribution because another factor forces their presence. Set the bits with those markers to zero, restricting the possible outputs. In the remaining combined list, a surviving marker $i=v_{aj}$ is read by its own bit and possibly bits from other factors. In any other factor $b$ its omission probability was $2^{-h}$ with $h$ the number of generators of that factor containing $i$. Hence the charge in (1) is at least $\prod_{b\ne a}q_i(A_b)$. Apply (1).

Weights may be averaged over marker choices in each factor. In particular the two-factor result requires no coordination of the weights across pairs. For independent draws from the same law of such families, put $p=\max_i(1-\mathbb E q_i(A_1))$. Averaging (2) gives
$$
 \mathbb E\log_2|A_1\vee\cdots\vee A_s|
 \ \ge\ s(1-p)^{s-1}\mathbb E\log_2|A_1| .
$$
This includes the [two-draw assertion](equivalence.md) at $s=2$. Conditioning a uniform row on specified private markers simply fixes some generator choices, so mixtures of the resulting conditional families are also covered on the same ground.

**Scope.** The [sunflower result](sunflowers.md) allows one factor to be arbitrary, with a different weighting. Private-marker weights alone can fail in that setting. In (1) there is no private-point assumption at all, but the sum of charges may be strictly less than the log size of an input family. For example two properly nested nonempty generators have three unions and the best charges sum to $3/2$. Thus (1) alone does not prove the unrestricted averaged inequality.


The [pivotal-generator theorem](pivotal.md) improves (1) by allowing the point witnessing a change to depend on all the other selections. The [integer checker](check_pivotal.py) also tests (1) for every system of marked OR neighborhoods through four inputs. Run `python3 -IB check_pivotal.py | diff -u pivotal_checks.txt -`. These arguments and software were prepared with AI assistance and need independent review.
