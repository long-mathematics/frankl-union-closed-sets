# Large trace fibres on points near the frequency infimum

[Named columns](visible.md) · [Trace comparison](../orders/traces.md) · [Conditional entropy paper](../../../../research/frequency/conditional/) · [Checks](fibres.py) · [Output](fibres.txt) · [Research log](../../../../research/ongoing.md)

Research draft, 25 December 2026. The conclusions below are necessary conditions for families near a hypothetical infimum below half. The proofs await independent review.

Let $c$ be the infimum of the maximum frequency over finite union-closed families of distinct finite sets with nonempty union. Suppose $.4\le c<1/2$. Write $m>1$ for the number of rows of such a family, $L=\ln m$, $X$ for a uniform row, $p_i=\Pr(i\in X)$, $p=\max_i p_i$, $\delta=p-c$ and $R_u=\{i:p_i>u\}$. All entropies use nats.

**Consequences.** Along any sequence with $L\to\infty$ and $\delta\to0$ there is a constant $C$ depending only on $c$ with the following properties.

* For any $k\to\infty$ with $k=o(L)$, one can choose $k$ fixed distinct points, each with $p_i\ge c-C(\delta+k/L)$, such that **each** of the $2^k$ traces on them occurs on at least $m\exp(-Ck)$ rows. The projection still contains the entire cube after arbitrary deletion of fewer than this many rows. If the remaining family is union-closed, one can lift the cube preserving unions.
* For $k\to\infty$ with $k=o(\sqrt L)$, a possibly different fixed list with $p_i=c+o(1)$ has joint law within $o(1)$ in total variation of a mixture of product laws obtained by revealing $o(L)$ other fixed bits. The mean conditional entropy of **each** listed bit exceeds a common positive constant. The approximation holds on average over the revealed values, with the names retained. A single product law without conditioning is not asserted.

The first conclusion also holds for $k$ up to a sufficiently small fixed multiple of $L$ if the frequency window in that statement is allowed to have fixed width. The proof first extracts many coordinates retaining information after all the others in the extracted set are revealed. It also works in the presence of an arbitrary signal.

## 1. A finite entropy bound

Let $B$ be any finite random variable jointly distributed with $X$. The constants $\eta,\tau>0$ below depend only on $c$. Assume $p$ is sufficiently close to $c$ as in [the small-entropy estimate](visible.md#the-small-entropy-estimate). For $.4\le c\le p\le.405$ one may take $\eta=.005$ and $\tau=.0007$.

Given any $R$, start with $V=R$. Repeatedly delete any $i\in V$ with
$H(X_i\mid B,X_{V\setminus\{i\}})\le\tau$. At termination,
$$
 \begin{aligned}
 H(X_i\mid B,X_{V\setminus\{i\}})&>\tau\quad(i\in V),\\
 (1+\eta)\big[I(X_R;B)+H(X_V\mid B)\big]
   &\ge \eta H(X_R)-\frac{\delta}{c}\big(L-H(X_R)\big).             \tag{1}
 \end{aligned}
$$
In particular $|V|\le L/\tau$ and its columns are distinct. The same second inequality holds for any $V\subseteq R$ such that $H(X_i\mid B,X_V)\le\tau$ for all rejected $i\in R\setminus V$, without the first requirement.

**Proof.** Read $V$ first and the deleted coordinates in reverse deletion order. For the alternative condition read the rejected coordinates in any order after $V$. Each entropy increment outside $V$ given the past and $B$ is at most $\tau$. Let $Y_s$ be a union of $s$ independent input rows. The common order law $\beta$ in [the trace inequality (3)](../orders/traces.md) gives
$$
 \sum_s\beta_s H((Y_s)_R)
 \le H(X_R)+(\delta/c)(L-H(X_R)).
$$
For each deleted position, condition its output bit on all individual input histories and their respective independent copies of $B$ paired with the inputs. This can only decrease its entropy given the preceding output bits. If $Z$ is the conditional omission probability on one input, this lower bound is $\mathbb E h(Z_1\cdots Z_s)$ with iid forecasts. By the [small-entropy estimate](visible.md#the-small-entropy-estimate) the average over $\beta$ is at least $(1+\eta)\mathbb E h(Z)$, where $h$ is binary entropy. Sum over deleted positions and drop the other output terms. This gives
$$
 (1+\eta)[H(X_R\mid B)-H(X_V\mid B)]\le H(X_R)+(\delta/c)(L-H(X_R)).
$$
Rearrange. The first line of (1) and the chain rule give $|V|\tau\le H(X_V\mid B)$. Duplicate columns could predict each other exactly.

For $0\le u<c$ one also has
$$
 H(X_{R_u})\ge \frac{c-u}{1-u}L.
$$
This is the trace argument of [Nistal](https://github.com/n1stal/conjecture-lab/blob/85b9e8101aff78687fbf3d9c3c8e11686a157d3e/research/frankl-trace-entropy-20261203/PROOF.md), also used in [Corollary 4 here](../../../../research/frequency/conditional/main.tex). Condition on the trace on $R_u$ and project away these points. The mean log size of the resulting uniform union-closed fibres is $L-H(X_{R_u})$ and the pooled maximum is at most $u$. All union products belong to the projection of the original family. The [independent-label comparison](../weights/#1-a-comparison-for-independent-labels) gives $(1-u)(L-H(X_{R_u}))\le (1-c)L$, also immediate if the fibres are singletons.

Consequently for $R=R_u$ the number of retained columns satisfies
$$
 |V|\ln2\ \ge\
 \frac{\eta(c-u)-(\delta/c)(1-c)}{(1+\eta)(1-u)} L-I(X;B).        \tag{2}
$$
There is a simultaneous ordered version. Read all points in decreasing frequency order and keep a point if its conditional entropy given $B$ and the already kept bits exceeds $\tau$. For each $u$ the kept prefix in $R_u$ satisfies (2), since every rejected bit in that prefix remains predictable from the final prefix. This version guarantees the entropy bound in the specified order only.

## 2. Every trace has many witnesses

Take $B$ constant. For any $v$ of the retained points in (1), their joint entropy is at least $\tau v$, even after any other retained points are revealed. Use the unconditional law on these $v$ bits. Call a trace heavy if it has probability at least $4^{-v}$. All other traces together have mass at most $2^{-v}$. If $N$ traces are heavy, splitting on this event gives
$$
 \tau v\le \ln 2+\ln N+2^{-v}v\ln 2.
$$
Thus $\ln N>\tau v/2$ for large $v$. Fix $0<\rho<1/2$ with $h(\rho)<\tau/2$. The heavy traces realize every pattern on some set of $\lfloor\rho v\rfloor$ coordinates. Indeed any set of binary words shatters at least as many coordinate subsets as its cardinality. Induct on the number of coordinates, counting the subsets shattered by the union of the two last-bit sections, and adjoining the last bit to the subsets shattered by their intersection. The number of subsets of size at most $\rho v$ is at most $\exp(vh(\rho))$ by weighting them under independent Bernoulli sampling of mean $\rho$.

Choose $v=\lceil k/\rho\rceil$ and
$$
 c-u=\frac{(1-c)\delta/c+(1+\eta)v\ln2/L}{\eta}.
$$
Eventually $u\ge0$ for $k=o(L)$, and also for $k\le\kappa L$ with $\kappa>0$ sufficiently small. Equation (2) supplies $v$ points. Each pattern on the shattered $k$-set has a heavy extension and hence at least $m4^{-v}$ witnesses. After the stated deletion, in a union-closed remainder choose a row for the zero trace and one for each singleton. Unite the zero row with any chosen subcollection of singleton witnesses. The trace recovers the subcollection and these lifts preserve unions.

## 3. Product approximation with the names fixed

For $k=o(\sqrt L)$ choose $u=c-\epsilon$ with $\epsilon\to0$ so slowly that $\delta+k^2/L=o(\epsilon)$. With $B$ constant, (1) and (2) give $v=|V|\gg k^2$, here meaning $v/k^2\to\infty$. Choose an integer $r$ with $k^2=o(r)$ and $r=o(v)$. Since $v\le L/\tau$, $r=o(L)$.

Permute $V$ uniformly, independently of the row. Let $e_j$ be the average conditional entropy of bit $j+1$ given the preceding $j$ bits, with the order known. This sequence decreases weakly by exchangeability of the order and conditioning, and $\tau<e_j\le\ln2$. For a fixed prefix of length $j$ and the next $k$ named positions, compare their conditional law to the product of their individual conditional laws given just the prefix. Averaged over the prefix values and the order, the relative entropy equals
$$
  k e_j-\sum_{\ell=0}^{k-1}e_{j+\ell}.
$$
The first term follows by symmetry of every position after the prefix, and the second by the chain rule. Averaging also over $0\le j<r$ bounds this by $\binom{k}{2}\ln2/r$ by telescoping. Hence a fixed prefix and a fixed disjoint list attain at most this bound, which tends to zero. Pinsker and averaging give the stated total variation conclusions. Each listed bit has entropy above $\tau$ even conditional on every other bit of $V$, by (1). Nondegeneracy here is averaged over prefix values.

## 4. Scope and verification

The [earlier entropy cube argument](../../../../research/full-conjecture/entropy-cubes/) finds a cube under a fixed frequency ceiling below half. Here the columns are restricted to a shrinking band near $c$, and even the least frequent trace has a quantitative multiplicity guarantee. The multiplicity counts witnesses separately. It does not guarantee disjoint join-preserving lifts, and the product approximation does not remove the conditioning prefix. The unrestricted value of $c$ remains open.

Run `python3 -IBS fibres.py | diff -u fibres.txt -` and the [previous scalar checks](visible.md#4-verification). The finite tests concern entropy identities, deletion order and heavy-trace counting. They do not verify the order law or the general argument.
