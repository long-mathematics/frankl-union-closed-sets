# Sharp growth exponents for the multiplicity of one support

Research draft for independent review · 11 December 2026 · [Examples through five blocks](local-values.md) · [Restriction profiles](restriction-profiles.md) · [Checks](local_checks.txt)

Fix a partition of a finite ground into blocks and designate $k\ge2$ of the blocks, indexed by $S$. The support of a row is the set of blocks it meets. For a finite union-closed family $F$ put
$$
 m=|F|,\qquad t=\#\{X\in F:\operatorname{supp}X=S\}.
$$
Assume $t\ge1$. Each designated block meets at most a fraction $c$ of the rows, for fixed $0<c<1$. We place **no frequency condition on the exterior**. Block sizes and the exterior may vary.

**Theorem.** For $c>1/k$ a finite list of linear programs gives a rational number $R=R(k,c)$ with the following properties.

* There is a constant $C>0$ depending only on $k,c$ such that $m\ge C t^R$.
* There exist families with $t$ tending to infinity, $m=O(t^R)$ and all designated frequencies **strictly** below $c$. We can require the empty row and minimum nonempty support size at least $k$, using only $k-1$ exterior blocks.

Thus the smallest possible size with multiplicity **at least** $t$ has order $t^R$. The same exponent applies to strict and weak caps, including the transition values of $c$. For $c\le1/k$ the multiplicity is bounded.

For instance, on four designated blocks at $c=2/5$ quadratic growth is necessary and sufficient. At every larger cap linear growth suffices. This gives a limitation on extending the [triple square bound](triple-multiplicity.md) using only the designated frequencies. The [five-block values](local-values.md) include a nonintegral exponent $5/4$. The constructions have abundant exterior points. They do not give counterexamples to Frankl.

## 1. The finite optimization

Enumerate all families $\mathcal L$ of nonempty proper subsets of $S$. Keep a family if it admits a probability distribution $\mu$ on its labels with
$$
 \max_{i\in S}\sum_{U\in\mathcal L:\ i\in U}\mu_U<c. \tag{1}
$$
This is a strict comparison of the optimum of a finite linear program with $c$. Drop zero-probability labels if necessary. For the minimum below deleting labels cannot hurt. The singletons suffice to pass (1) if $c>1/k$.

For each family kept, use one further label $S$. Give each label $U$ nonnegative numbers $w_{Ui}$ supported on $i\in U$. Write $a_i=w_{Si}$ and $a(J)=\sum_{i\in J}a_i$. Require
$$
 a(S)=1,\qquad
 g_U:=\sum_{i\in U} w_{Ui}=a(S\setminus U)
 \quad(U\in\mathcal L). \tag{2}
$$
Minimize $R$ subject to the following inequalities for all collections $\mathcal D\subseteq\mathcal L\cup\{S\}$,
$$
 P(\mathcal D)=\sum_{U\in\mathcal D}
  \sum_{i\in U\setminus\bigcup_{V\in\mathcal D\setminus\{U\}}V}w_{Ui}
 \ \le\ R. \tag{3}
$$
Only positions belonging to exactly one chosen label contribute. Take the least optimum over the retained families. It lies between one and $k$ and is attained with rational weights. The lower bound uses $\mathcal D=\{S\}$, and each of the $k$ positions can contribute at most one. This is a finite optimization for each fixed $k$, without a claim of practical efficiency at large $k$.

## 2. Selecting labels in an actual family

Let $n_U$ count rows whose support intersects $S$ exactly in $U$, allowing these rows any exterior. Set $Z=n_S\ge t$. Rows disjoint from the designated blocks combine with the $t$ rows of exact support $S$ to give $t n_\varnothing$ distinct rows meeting all of $S$. Thus $n_\varnothing\le Z/t$.

Suppose $t\ge4/(1-c)$ and put $\delta=(1-c)/2^{k+2}$. Take
$$
 \mathcal L=\{U:\varnothing\ne U\subsetneq S,\ n_U\ge\delta Z\}.
$$
The total $D$ discarded besides the $Z$ rows satisfies $D\le Z/t+2^k\delta Z\le(1-c)Z/2$. For any designated block its incidence count on the retained labels is at most
$$
 cm-Z<c(m-Z-D).
$$
In particular the retained mass is positive and its normalized label counts satisfy (1). The strictness is important even when the original cap is weak. This also rules out $t\ge4/(1-c)$ for $c\le1/k$, since nonempty labels have expected size at least one.

## 3. The lower bound

Use natural logarithms. The traces on the $k$ blocks are tuples of sets. Let $A$ be the traces of the $t$ rows of exact support $S$, and for each $U\in\mathcal L$ let $F_U$ be the distinct traces on the designated blocks of the $n_U$ rows. Put $f_U=|F_U|$. Let $b_U$ count projections of $A$ onto $S\setminus U$. If $e_U$ counts the different exteriors of those $n_U$ rows, then
$$
 f_U e_U\ge n_U,\qquad b_U e_U\le Z.
$$
For the second inequality, join representatives of each exterior to representatives of each projected trace in $A$. The exterior and projection can both be recovered. Hence $f_U\ge\delta b_U$.

For the uniform row in $A$, let $a_i$ be the conditional entropy of its $i$th block given preceding blocks in a fixed order, divided by $\log t$. Then $a(S)=1$ and
$$
 \log b_U\ge a(S\setminus U)\log t .
$$
Indeed reading only the retained positions conditions on less information. For the uniform trace in $F_U$ take the analogous charges $v_{Ui}$, again dividing by $\log t$, and put $v_{Si}=a_i$. Thus
$$
 \sum_i v_{Ui}=\frac{\log f_U}{\log t}
 \ge a(S\setminus U)-\frac{\log(1/\delta)}{\log t}.
$$

Each private sum in (3) computed with $v$ is at most $\log m/\log t$. Choose projections of the traces on the private positions independently, lift them to rows of $F$ and take the union. The output recovers each of those projections. Their log counts dominate the corresponding entropy charges. This uses the same principle as the [restriction profile theorem](restriction-profiles.md).

Reduce any excess charges to reach (2), and add any shortfall on a single position of its label. At most $k$ additions can contribute to a single private sum because their contributing positions must be distinct. We obtain feasible weights with
$$
 R(k,c)\le\frac{\log m+k\log(1/\delta)}{\log t}.
$$
In particular $m\ge \delta^k t^{R(k,c)}$ throughout the range of Section 2. Bounded $t$ is absorbed in the constant.

## 4. Attaining the exponent

Choose an optimal family and rational weights as above. By the strict inequalities in (1), take rational positive probabilities with the same strict cap, deleting zero labels. Let $q$ clear the denominators of all weights and of $R$. Take an integer $N\ge2$. We will arrange $t=N^q$.

Inside each block keep one marker. For a prescribed positive integer $h$ of choices in a block, use the full block and the $h-1$ sets obtained by omitting one of $h-1$ distinct points other than the marker. Give different labels disjoint groups of points to omit. Thus choices belonging to different labels fill any block occupied by both. Each list of choices is union-closed.

Use two large positive integer constants $K,L$ independent of $N$, with $L\mu_U$ integral for every label. Construct the following families, called $A$ and $A_U$, with all choices independent within each family.

* $A$ has no exterior, occupies all designated blocks and has $N^{q a_i}$ choices in block $i$.
* $A_U$ occupies exactly the designated blocks in $U$ and all $k-1$ exterior blocks. Use $N^{q w_{Ui}}$ choices at each $i\in U$, multiplying the number of choices at one such position by $K$. In the first exterior block give this label
$$
 L\mu_U N^{q(R-g_U)}
$$
choices. All other exterior blocks are full. Thus $|A_U|=KL\mu_U N^{qR}$.

The exponents are nonnegative integers. Take the family of all unions from these families, including the empty union. We need at most one row from each label, since each individual family is union-closed. Only $A$ gives rows of exact support $S$. Every nonempty support has size at least $k$.

The $A_U$ are disjoint and contribute $KLN^{qR}$ rows, with designated frequencies exactly those in (1) among these rows. Bound all additional rows as follows, allowing overcount.

* The empty row and $A$ contribute at most $2N^{qR}$.
* A label $U$ together with $A$ gives exactly
$$
 L\mu_U N^{q(R-g_U)}N^{q a(S\setminus U)}=L\mu_U N^{qR}
$$
outputs. The exterior survives, all blocks in $U$ are filled, and the other designated blocks preserve the choices from $A$.
* Any collection with at least two labels from $\mathcal L$ fills the exterior. Only private positions contribute choices on the designated blocks. The number of outputs is at most $K^k N^{qP(\mathcal D)}\le K^k N^{qR}$, with or without $A$.

Thus the ratio of extra rows to the $KLN^{qR}$ rows is at most
$$
 \frac1K+\frac{2+2^{|\mathcal L|+1}K^k}{KL}.
$$
Choose $K$ sufficiently large and then $L$ sufficiently large that this is less than the slack in (1). Even if every extra row met every designated block, the designated frequencies would still be below $c$. This gives the required $O(t^R)$ family. To get multiplicity at least an arbitrary large $t_0$ take $N=\lceil t_0^{1/q}\rceil$.

## 5. What the optimization leaves open

For each nonempty $U$ the exterior carries $|A_U|$ rows, and all the $A_U$ occupy every exterior block. These blocks can be made arbitrarily close to certain under the uniform row law. A counterexample must keep **every** block deficient when blocks represent maximal incidence columns. Using the exterior frequency constraints is therefore a substantive additional problem.

See the [evaluations](local-values.md), [exact tests](check_local.py) and [recorded output](local_checks.txt). The proofs and software were prepared with AI assistance and require independent review.
