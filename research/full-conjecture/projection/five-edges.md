# What five edges in one direction would force

Research draft for independent review · 11 December 2026 · [Projection overview](README.md) · [Ongoing research](../../ongoing.md)

**Update.** The [trace completion proof](completion.md) raises the required pair rank to five in an unrestricted minimum. It gives a different condition for a minimum within height seven.

In a normalized minimum counterexample, suppose there are just five pairs of members differing only at $i$. Then their five lower members have exactly the following order, with $B,C$ incomparable.
$$
L\subsetneq N\subsetneq B,C\subsetneq M,\qquad B\cup C=M .
$$
The common bottom $L$ has at least six points under the earlier size bound. More importantly, $L$ is the largest member omitting **two** specified points. It starts a chain of at least four strict increases. Equivalently a pair has closure of rank at least four in the complementary family. If all pair ranks are at most four, projecting off $i$ leaves **exactly two** half-frequency points.

The argument uses the individual members that can be removed from a projection. It works at any ground size. It does not exclude all five-edge directions.

## Assumptions and notation

Let $\mathcal F$ be a strict counterexample with $\varnothing$ present, $m=2D+1$ members, ground $U$ its nonempty union, and distinct nonzero columns. Write $d_x$ for the degree of $x$ and $\delta_x=D-d_x$. We require Frankl's conclusion in the one-point projection and all its union-closed subfamilies with nonempty union. These hypotheses hold on minimizing first $m$ and then the number of columns, as in the [directional-edge proof](../../../entropy/finite/rank-entropy/rank.tex). No maximization of total incidence is needed.

They also hold on first imposing an upper bound on nonempty height and minimizing within that class. In fact a chain of distinct projected members lifts to a chain of the same length by taking cumulative unions of representatives. Nonempty projected members lift to nonempty members. Subfamilies cannot increase height. In either setting replacing a minimal nonempty member by the empty set if necessary preserves strict failure and cannot increase nonempty height. Minimality gives odd size and a point of degree $D$ by deleting a minimal nonempty member otherwise. A projection identifying no members would itself be a counterexample on fewer points. **We do not minimize subject to a bound on pair ranks or on the number of edges.**

Fix $i$. Write $G$ for the projection with repeated rows identified, $Q$ for the original members missing $i$, and $P$ for the lower members of complete $i$-edges. Put
$$
r=|P|,\qquad j_x=|\{A\in P:x\in A\}|,\qquad
\alpha_x=\delta_x+j_x,\qquad d=\min_{x\ne i}\alpha_x.
$$
Here and below column statistics in the projection refer to $x\ne i$. The projection has size $2D+1-r$ and degrees $D-\alpha_x$. The [edge lemma](../../../entropy/finite/rank-entropy/rank.tex) gives $r\ge 2d+1$ and $j_y\ge2$ at every minimizer $y$, so $d\ge2$. If $M=\bigcup Q$, then $M\in P$, since joining both members of an edge with any $A\in Q$ gives an edge over their lower union. In symbols,
$$
A\in Q,\ E\in P\quad\Longrightarrow\quad A\cup E\in P .
$$
In particular $P$ is union-closed. Any point with $j_x=0$ lies outside $M$. It occurs only with $i$ and misses all $r$ upper members of the edges, so $\delta_x\ge\delta_i+r$.

One other useful property is that **$Q\setminus P$ is a down-set within $G$**. If $A\in Q\setminus P$ and a projected subset of $A$ had a lift containing $i$, adjoining it to $A$ would give $A\cup\{i\}$. Thus every projected subset is represented only without $i$.

## 1. A general restriction from the edge bases

Let $I=\bigcap P$ for $r>0$. For $A\in Q$ record the set of edge bases containing it,
$$
S_A=\{E\in P:A\subseteq E\}.
$$
This is an upward closed subfamily of $P$ containing $M$. It determines $A$ outside $I$. Indeed for any $E\in P$, the least element of $S_A$ above $E$ is $E\cup A$. For each point outside $I$ choose $E$ missing that point and read its bit in $E\cup A$. Thus two points outside $I$ with identical incidence on $P$ also have identical incidence on all of $Q$.

For any $y\in M$ the signatures $S_A$ of rows containing $y$ are supported on the $j_y$ edge bases containing $y$. Counting their possibilities gives
$$
r+\delta_i-\alpha_y\le |\{A\in Q:y\in A\}|
\le 2^{|I|+j_y-1}. \tag{1}
$$
The lower estimate subtracts at most $d_i-(r-j_y)$ rows containing both points from $d_y$. The upper estimate can be sharpened by counting only the nonempty upward closed subsets of those $j_y$ bases.

## 2. Splitting the minimizers

Suppose $d=2$, as is necessary at $r=5$ or $6$. Every minimizer $y$ has $\delta_y=0$ and $j_y=2$. Name its two bases $B_y,M$. At least $r-4+\delta_i$ rows in $Q\setminus P$ contain $y$ by (1). Among them some $A$ must miss a point $z\ne i$ with $\alpha_z<r-2$.

Indeed, otherwise remove the first $r-4$ such rows in increasing size order from $G$. This preserves closure by the down-set property, since a union producing a deleted row from proper subsets must have $y$ in one of those subsets. The top survives. The new size is $2(D-r+2)+1$. Every point with $\alpha_z<r-2$ loses $r-4$ occurrences and its degree becomes at most $D-r+2$. All other degrees were already at most this number. That contradicts the projection hypothesis.

For this $A,z$, some $E\in P$ misses $z$. The union $A\cup E$ has to be $B_y$, since it contains $y$ but misses $z\in M$. In particular $A\subseteq B_y$. For any $x\in M\setminus B_y$ the same argument shows that **all bases missing $x$ lie in $B_y$**. Consequently the points in $M\setminus B_y$ have identical incidence on $P$, exactly on the bases not contained in $B_y$.

At $r=5$, the point $z$ just found has $\alpha_z=2$. Thus there are at least two distinct bases of the form $B_y$. More generally, whenever there are two such bases $B=B_y,C=B_z$, they are incomparable since $y,z$ occur on just two bases each. The preceding paragraph applied in both directions shows that all remaining bases other than $M$ lie inside $B\cap C$. No third distinct minimizer base is possible. Also $B\cup C=M$ because it contains both $y$ and $z$.

For $r=5$ the two remaining bases are comparable, since their union must still be among them. Call them $L\subsetneq N$. This proves the asserted order. All minimizers are in $B\setminus C$ or $C\setminus B$, with at least one in each difference. The minimizers are exactly the half-frequency points of $G$, since $|G|=2(D-2)$ and its degrees are $D-\alpha_x$.

## 3. Pair ranks and height

Take complements of the **nonempty** original members on $U$. The rank of a closed set counts strict steps from the empty bottom in this intersection-closed family. If the union of all members missing $i,w$ is nonempty, write it as $M_{iw}$. Its complement is the closure of $\{i,w\}$. Thus the rank of this pair closure equals the maximum number of strict steps above $M_{iw}$ in $\mathcal F$.

At $r=5$, for every $w\in N\setminus L$ the only edge base missing $w$ is $L$. Joining any member missing $i,w$ with $L$ shows $M_{iw}=L$. The set $L$ is nonempty, since a singleton in a counterexample is impossible. We have the chain
$$
L\subsetneq N\subsetneq B\subsetneq M\subsetneq M\cup\{i\}.
$$
In particular if all pair ranks are at most three, **every direction has at least six edges**, under the stated projection hypothesis for each direction.

The rank-four obstruction holds more generally whenever $d=2$ and there are two distinct minimizer bases. The $r-3\ge2$ remaining bases below $B,C$ have a maximum $N$ by union closure. Pick any other one $E$ and $w\in N\setminus E$. Joining with $E$ shows $M_{iw}\in P$. Since $B,C,M$ contain $w$, we have $M_{iw}\subsetneq N$ as required.

Now suppose $r=5$ and all pair ranks are at most four. The displayed chain is longest, forcing $M\cup\{i\}=U$. The chain using $B\cup\{i\}$ in place of $M$ is equally long. Thus $B\cup\{i\}$ has only the top strictly above it. Its complement must be a singleton, since any row containing one point missing from this coatom must contain all of them, by taking its union with the coatom. The same holds for $C\cup\{i\}$. Consequently $B\setminus C=\{y\}$ and $C\setminus B=\{z\}$. Exactly two points reach half in $G$, so the [two-layer bound](README.md#two-half-frequency-columns) gives pairwise distance at least $2\lceil(\sqrt{4(D-2)+1}-1)/2\rceil$ there.

In particular the rank cap used in this paragraph holds at nonempty height at most seven by the [preliminary pair bound](../../height/frankl-height-seven.tex).

## 4. Counting inside the common bottom

Return to $r=5$, with no further assumption on pair ranks. Put $\ell=|L|$ and take the minimizers $y\in B\setminus C,z\in C\setminus B$ from above. For any $A\in Q$ the row $A\cup L$ lies in $P$. This partitions $Q$ into five classes according to $L,N,B,C,M$. Within each class a row is specified by its **holes** $L\setminus A$, since its exterior is fixed. In particular
$$
D+1+\delta_i=|Q|\le5\cdot 2^\ell.
$$
The classes indexed by $B,C,M$ are exactly the $y$-only, $z$-only and joint rows, respectively.

Take a minimal joint row $E\subsetneq M$ in $Q$, if one exists. It belongs to $Q\setminus P$. Let $\mathcal Y,\mathcal Z$ consist of the $y$-only and $z$-only rows contained in $E$. The union of any row from each is $E$ by minimality. We claim
$$
s=\min(|\mathcal Y|,|\mathcal Z|)\ge3 .
$$

In $G$ delete $E$, the entire smaller side and the first $s$ members of the other side in increasing size order. This is legitimate even for $s=0$. All projected subsets of $E$ lie in $Q\setminus P$. A representation of a deleted one-sided row by proper subsets uses a previously deleted row of its own side. A representation of $E$ by proper subsets needs both sides, one of which has been removed. The top survives. The new size is $2D-5-2s$, with strict degree cap $D-3-s$.

Each point of $E$ appears in at least $s+1$ deleted rows. Indeed for positive $s$ it belongs to all rows of one side, since otherwise a pair of rows could not cover $E$. For $s=0$ the row $E$ suffices. Thus all these points meet the new cap since $\alpha_x\ge2$. Any exterior point outside $E$ belongs either to $L$ or to the complement of $M$, because $E\cup L=M$. Such a point has $\alpha_x\ge5$. If $s\le2$ this gives a smaller strict failure, proving the claim. More precisely some $x\notin E$, $x\ne i$, must have $5\le\alpha_x\le s+2$.

Let $T=L\setminus E$. Its members are missing throughout both sides. In $L\setminus T$, the union of the holes of one side and the union of the holes of the other side are disjoint. Each union has size at least two, since the side admits at least three different patterns. Thus every inclusion-maximal nonempty hole set in the joint class has size at most $\ell-4$. This constraint applies to the intersection of **any** two hole sets from opposite sides, since their intersection is the hole set of their union.

### The bound on $\ell$

Use the [earlier 151-member exclusion](../../../entropy/finite/universal-frontier/universal151/README.md). We have $|Q|\ge76$, giving $\ell\ge4$. At $\ell=4$ the joint class has just one member. The other four classes together have at most $64$ members. At $\ell=5$ the joint class has size at most six. Each of the two one-sided classes has size at least two by (1).

Let $k$ count points occurring in a hole on both sides. If $k=0$, the two classes use disjoint coordinates of positive sizes adding to at most five, so their combined size is at most $2+16=18$. Otherwise for each shared point $x$ the hole set $\{x\}$ occurs in the joint class and is maximal there. For $E=M\setminus\{x\}$, both sides below $E$ vary on exactly two of the four remaining positions, as proved above. Thus at most four holes on each side contain $x$.

Let $c$ be the combined number of hole sets avoiding shared points. If the two sides have $u,v$ private points, $u+v\le5-k$ and
$$
c\le 2^u+2^v\le b_k=2^{5-k}+1.
$$
At most $kb_k$ sets use exactly one shared point, by choosing that point and a subset of the private positions on its side. There are at most $8k$ incidences with shared points. Counting each set meeting the shared points once, then counting it twice except when it uses only one shared point, gives the following upper bound on the combined size of both classes.
$$
b_k+\min\big(8k,\lfloor (8k+kb_k)/2\rfloor\big)
=25,25,24,25,27\qquad(k=1,\ldots,5).
$$
The $L$ class consists of subsets of $L$ and has size at most $1+2+5+1=9$. This uses the singleton and pair exclusions and the [bound of two triples on five points](../../../entropy/finite/fourteen/context/frankl_restrictions.md#arbitrary-counterexamples). The $N$ class has size at most 32. Together these give
$$
|Q|\le9+32+27+6=74,
$$
a contradiction. This proves $\ell\ge6$.

## Checks and scope

[Checker](check_five_edges.py) · [Recorded results](five_edge_checks.txt). Run `python3 -IB check_five_edges.py` from this directory. The checker tests projection signatures and permissible deletion prefixes through four points. For five bases label the four nontop rows. Each nonzero column is present at the top and has one of sixteen patterns below it. The checker tries all subsets of these sixteen types, removes repeated rows and requires union closure. For each possible set of minimizing types it tests the necessary condition from Section 2 that every such type $y$ can omit another type $z$ with all bases missing $z$ inside $B_y$. The 24 surviving labelled cases all give the stated order. The program also tests the balanced deletion on synthetic closed families with a minimal joint row and verifies the five-position arithmetic. The examples test individual steps and are not counterexamples. The proof of the incidence and rank conditions uses neither a numerical lower bound on $m$ nor a solver. The six-point bottom bound additionally uses the size and triple inputs stated above.

The argument and software were prepared with AI assistance for independent review.
