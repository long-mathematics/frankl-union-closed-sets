### Every direction contains an edge outside the distinguished rows

Let $\mathcal F$ be a counterexample of minimum cardinality, with its ground set $U$ as small as possible subject to this. Assume the usual at-least-half formulation and write $|\mathcal F|=2t+1$. Thus every frequency is at most $t$. For $i\in U$ write
```math
S_i=\bigcup\{A\in\mathcal F:i\notin A\},\qquad
 \mathcal E=\mathcal F\setminus(\{U\}\cup\{S_i:i\in U\}).
```
All the $S_i$ exist. The family separates its ground set by minimality under deletion of twins. Say that $u$ dominates $v$ if every member containing $v$ contains $u$, and write $D_u$ for the elements it dominates, including itself. Domination is a partial order, and $S_u=U\setminus D_u$.

**Lemma.** For every $i$ there are two members of $\mathcal E$ differing only at $i$.

**Proof.** Projection deleting $i$ merges precisely the pairs $`A,A\cup\{i\}`$ with $i\notin A$. Write $r$ for their number. If $r=0$, projection is an injective union-preserving map which keeps all remaining frequencies unchanged, contradicting minimal ground size. Hence at least one such pair exists. Taking its unions with $S_i$ shows that
```math
S_i,\quad S_i\cup\{i\}
```
is itself a pair. Call this the distinguished pair.

Suppose that no pair lies entirely in $\mathcal E$. Every other pair then has upper endpoint $S_j$ for some $j\ne i$. Indeed a pair with upper endpoint $U$ necessarily has lower endpoint $S_i$. If the lower endpoint were $S_j$ for $j\ne i$, then $i\notin S_j$, so $j$ dominates $i$. This would force the upper endpoint to contain $j$, impossible since it differs from $S_j$ only at $i$.

Consider a maximal element $x$ of the domination order on $`U\setminus\{i\}`$. Its only possible strict dominator in the original family is $i$. There are two cases.

* If $i$ does not dominate $x$, the distinguished pair contains $x$ in both members. Every other pair contains $x$ in both members, with the sole possible exception of the pair ending at $S_x$. The frequency of $x$ therefore drops by at least $\max(1,r-1)\ge\lceil r/2\rceil$ upon projection.
* If $i$ dominates $x$, its original frequency is at most $t-1$ by separation. In this case there is no other pair. To see this, suppose its upper endpoint is $S_j$. Its lower endpoint lacks $i$, so it lacks $x$, and the upper endpoint also lacks $x$. As $j$ dominates $x$ and $j\ne i$, this forces $j=x$. Moreover, every element of $`D_i\setminus\{i\}`$ is absent from the lower endpoint and hence also from $S_x$. Thus $`D_i\setminus\{i\}\subseteq D_x`$. The reverse containment follows from transitivity and separation. Consequently $`S_x=S_i\cup\{i\}`$, which is the distinguished pair after all. This gives $r=1$ and the projected frequency of $x$ is at most $t-1$.

In both cases the projected frequency is at most $t-\lceil r/2\rceil$, strictly less than $(2t+1-r)/2$. Every remaining element is dominated by such a maximal element, and these dominations persist under projection. The projected family is union-closed with nonempty union and fewer members, yet still a counterexample. This contradiction proves the lemma.

**Use in a suffix argument.** After recording any prefix of coordinates, and even after deleting any further set of coordinates, every direction $i$ still present has an internal edge among the distinct projected rows of $\mathcal E$. The two witnesses above remain different because $i$ is retained. If $i$ is outside the prefix, these witnesses belong to the same prefix cell. In particular every further coordinate deletion outside the prefix decreases the number of distinct projected rows by at least one.
