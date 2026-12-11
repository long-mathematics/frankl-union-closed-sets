# Coordinate deletion at bounded height

For a union-closed family $\mathcal H$ of distinct nonempty sets, let $h(\mathcal H)$ count **members** of a longest strict chain. We ask for a coordinate in **strictly more** than half the members. Adjoining the empty set gives the usual at-least-half question on $`\mathcal F=\mathcal H\cup\{\varnothing\}`$. It increases the height by one. In this note $n$ counts ground elements after identification of equal columns.

[Chenxiao Tian, arXiv:2608.25147v1](https://arxiv.org/abs/2608.25147) proves the strict result through height four and studies a minimal height-five counterexample. See in particular Proposition 2.5 and Section 6. Subsequent manuscripts include [Haoran Wang](https://aixiv.online/abs/2610.01315) and [Shunpei Shimizu](https://zenodo.org/records/23244603) on height five. Shimizu reports a Lean verification. We have not rebuilt that formalization. The argument below works with an arbitrary height cap and uses neither height-five claim.

## Consequences for the size

Fix a cap $h$ for which an empty-set-free counterexample exists. Minimize first the number of members, then the union size, subject to the cap. A singleton member is impossible, since adjoining it by union injects the avoiding members into those containing it and misses the singleton itself. Equal columns can be identified without changing the inclusion order. Removing an inclusion-minimal member preserves union closure and cannot raise height. It follows that $|\mathcal H|=2t$ is even and the maximum frequency is $t$. Indeed an odd size $2t+1$ or an even size $2t$ with maximum frequency below $t$ would permit such a removal while keeping a counterexample. The one-member case is immediate.

The usual family $\mathcal F$ now has $m=2t+1$ members and fails Frankl's conclusion. The [linear argument](Slim.md) therefore strengthens the numerical constraint $2t+1\ge4n-1$ of Tian's Remark 2.6 to

```math
2t+1>R_*n,\qquad t\ge\left\lfloor\frac{R_*n+1}{2}\right\rfloor,\qquad
R_*=1+\frac1{1-2C_*}=5.26931742202774\ldots .
```

This invokes the same external inputs as that argument. Independently, the [size exclusions](../entropy/finite/README.md) yield $t\ge48$ using the twelve-point theorem, and $t\ge56$ with the reported fourteen-point theorem. These deductions apply because the size and linear conclusions hold for arbitrary counterexamples. They do not require a least counterexample in the unrestricted problem to obey the height cap.

## A bound for every direction

For each $i$ let $M_i$ be the union of all members omitting $i$. Set $U=\bigcup\mathcal F$ and

```math
E=\mathcal F\setminus\big(\{U\}\cup\{M_i:i\in U\}\big).
```

Let $r_i$ count pairs $`A,A\cup\{i\}`$ in $\mathcal F$ with $i\notin A$, and let $s_i$ count such pairs with **both** endpoints in $E$. We claim that for every $i$,

$$
r_i\ge3,\qquad s_i\ge\lfloor r_i/2\rfloor.
$$

The first conclusion extends the critical-coordinate count in Tian's Corollary 6.3 to any coordinate in this minimal setting. The second refines the [residual edge lemma](milp/residual_edges.md). The proof below also applies without a height cap.

**Proof.** Delete $i$ and identify duplicates in $\mathcal H$. No row becomes empty. Height cannot increase, since a strict chain of projected members lifts to a strict chain by taking cumulative unions of representatives. The projection removes exactly $r_i$ members, as no pair uses the empty set. If $r_i=0$ it preserves all remaining frequencies, contradicting minimality of the ground set. Thus $r_i>0$.

The projected family has a strict majority witness $z$. Choose such a witness maximal under inclusion of original supports among coordinates other than $i$. This is possible because support containment persists after projection. Put $\delta_z=t-f(z)$ for the original frequency $f(z)$, and let $j_i(z)$ count $i$-pairs containing $z$. Projection gives

$$
t-\delta_z-j_i(z)>\frac{2t-r_i}{2},
\qquad
r_i-j_i(z)\ge\left\lfloor r_i/2\right\rfloor+1+\delta_z.
$$

This is the matching count in Tian's equation (6.8). Its left side in the second inequality counts pairs omitting $z$.

**At most one pair omitting $z$ can have an endpoint outside $E$.** First, union with $M_i$ turns any $i$-pair into the distinguished pair $`M_i,M_i\cup\{i\}`$. Any pair ending at $U$ is this pair. A lower endpoint $M_k$ for $k\ne i$ is impossible because adjoining $i$ gives a strictly larger row still omitting $k$. Hence every other pair meeting the removed rows ends at some $M_k$, with $k\ne i$. If it omits $z$, every row containing $z$ contains $k$. By maximality of $z$ and separation this forces $k=z$. Finally, if both the distinguished pair and the pair ending at $M_z$ omit $z$, then

```math
M_z\setminus\{i\}\subseteq M_i,\qquad
M_i\cup\{i\}\subseteq M_z .
```

Thus they coincide. This proves the assertion and yields $s_i\ge\lfloor r_i/2\rfloor+\delta_z$.

If $r_i$ is one or two, the strict majority inequality forces $\delta_z=j_i(z)=0$. But then $z$ has frequency $t$ and cannot be strictly dominated by $i$, since $f(i)\le t$. Separation implies $z\in M_i$, so the distinguished pair contributes to $j_i(z)$, a contradiction. This proves both bounds.

For a counterexample to the ordinary at-least-half statement minimizing size and then ground set, one can apply the same argument directly, whether or not the empty set belongs. Minimality gives $m=2t+1$ and $D=t$ by removing a minimal member. The projected majority condition is $t-\delta_z-j_i(z)\ge(2t+1-r_i)/2$, equivalent by integrality to the strict inequality used above. This justifies the same constraints in the unrestricted minimal model.

A residual pair $`A,A\cup\{i\}`$ has $A\ne\varnothing$. Choose $k$ missing from its upper endpoint. There is a strict chain

```math
A\subsetneq A\cup\{i\}\subsetneq M_k\subsetneq U .
```

In particular the lower endpoint has at most $h-3$ nonempty members in a chain ending there. At height six it must occur within the first three levels.

## Computation

The [fixed-profile model](milp/README.md) can cap the length of nonempty chains by an optional integer field named **height**. The Boolean cube recurrence takes one maximum over immediate predecessors and counts the current vertex if selected. The decoded-family check computes the longest chain directly among selected nonempty sets. Use **minimal** only when imposing the minimal-counterexample hypotheses. With that option the model includes $r_i\ge3$ and $2s_i\ge r_i-1$.

This deletion argument gives necessary conditions only. The separate [pair-closure manuscripts](../research/height/README.md) prove the six-nonempty-level case and a restricted seven-level case.
