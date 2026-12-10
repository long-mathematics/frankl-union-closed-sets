# Fixed-profile MILP search for a Frankl counterexample

`frankl_milp.py` writes an ordinary text LP file and independently checks decoded families. It uses Python 3.10 or newer and the standard library. A solver is required only to optimize the LP file. The objective is fixed to one. This is a feasibility problem.

## Quick start

Run these commands in the directory containing this note.

```sh
python test_milp.py
python frankl_milp.py build demo.json demo.lp
python frankl_milp.py check demo.json demo.sol
python frankl_milp.py build demo_strict.json demo_strict.lp
python frankl_milp.py build example.json example.lp
```

The included positive control `demo.json` allows frequency four in a family of six, so its sample solution is **not a Frankl counterexample**. The same profile with the default frequency cap in `demo_strict.json` is infeasible. The instance `example.json` illustrates a larger profile for testing model size and solver behavior. No claim is made that it survives any other exclusion tests.

Load the generated LP in Gurobi, CPLEX or COPT and ask the solver to optimize. Save an incumbent and run

```sh
python frankl_milp.py check example.json incumbent.sol
```

For example, with the Gurobi command-line executable available, one possible run is

```sh
gurobi_cl ResultFile=incumbent.sol example.lp
```

The checker accepts a whitespace-separated text file with rows such as `x_13 1`, a single-solution CPLEX XML file, a JSON list of selected integer masks, or a JSON object with a `masks` list. If a solver's native solution format differs, export just the selected `x_` masks to JSON. Omitted text or XML variables count as zero. Values of `x_` must be within $10^{-6}$ of zero or one. The checker then uses ordinary integer and set operations for every mathematical test. It ignores internal auxiliaries and the order chosen for interchangeable suffix coordinates. It does not verify solver certificates of infeasibility.

## Instance convention

A minimal input is `{"n":4,"m":6,"P":[1,0,0,0]}`.

* The ground set has $n$ distinct incidence columns. Total family size is $m$, **including the empty set if present**. The empty set is optional. A mask $A$ contains ground element $i$ exactly when bit $i$ of $A$ is one. Numbering starts at zero.
* The list `P` has length $2^l$ for $0\le l\le n$. Its entries are **residual counts** in increasing integer-mask order for the first $l$ bits. Thus bit zero is the first revealed coordinate. For no prefix use `"P":[m-n-1]` with the arithmetic evaluated in advance.
* A coordinate is undominated when every other coordinate is omitted by at least one set containing it. All prefix coordinates are required to be undominated. Suffix coordinates may be dominated.
* The default cap is $\lfloor(m-1)/2\rfloor$. Setting `degree_cap` to any integer in $[0,m)$ changes the problem, for example to test a known feasible system.
* `minimal` defaults to `false`. Set it to `true` to impose additional necessary conditions on a counterexample of smallest cardinality and then smallest ground-set size, in the usual at-least-half formulation. This mode requires odd $m$, $n\ge3$ and the default cap. Its feasibility alone does not prove minimality.
* `greedy` defaults to `false`. If true, the first prefix coordinate must attain the cap. Each subsequent prefix coordinate must attain a maximum frequency within the rows avoiding all earlier prefix coordinates, with frequency at least half the size of that restriction. Use only for a prefix selected under precisely these hypotheses. In a minimal counterexample the half bound follows by minimality when the restriction contains a nonempty member. If a procedure continues a prefix after this ceases to hold, leave this option off.
* `symmetry` is `"profile"` by default. Alternatives are `"degree"` or `"off"`.
* `cut_depth` defaults to 1. It may range from 0 through $n$. Depth zero has fewer variables. Positive depths strengthen the linear relaxation. Depths above two can substantially increase model size.
* `height` is optional. An integer from 0 through $n$ caps the number of nonempty members in a strict inclusion chain. Omitting the field leaves the model unchanged.

Only ordinary JSON is needed. Boolean options must be written as `true` or `false`.

## Why the profile equations are exact

For a family $\mathcal F$, let $U$ be its full ground set and let $S_i$ be the union of all rows omitting $i$. Every element is omitted somewhere because the cap is strictly below $m$. Union closure places the $S_i$ in the family. Separation implies they are distinct. A row containing $i$ but omitting $j$, for example, certifies $i\in S_j\setminus S_i$. None is $U$.

Remove $U$ and all $S_i$ to obtain $\mathcal E$. An undominated prefix coordinate $j$ belongs to every $S_i$ except $S_j$. Thus if $T=2^l-1$ is the full prefix, the total prefix histogram is obtained from $P$ by adding $n+1-l$ to cell $T$ and one to each $T-2^i$ for $0\le i<l$. This includes the case $l=0$. The model fixes these total counts and enforces separation and undomination. The checker recomputes the distinguished rows and the residual histogram from the decoded family.

## Union closure with a quadratic number of rows per mask

There is one binary $x_A$ for every subset $A\subseteq U$. For each nonempty $C$ and $i\in C$ introduce $0\le z_{C,i}\le1$ and impose
```math
z_{C,i}\ge x_C,\qquad z_{C,i}\ge z_{C\setminus\{j\},i}\quad(j\in C\setminus\{i\}).
```
A selected subset of $C$ containing $i$ forces $z_{C,i}=1$ by induction. At depth zero add
```math
\sum_{i\in C}z_{C,i}\le |C|-1+x_C.
```
If selected subsets cover a nonempty $C$, then $x_C=1$. In particular this applies to every pairwise union. Conversely, for any union-closed family, take $z_{C,i}$ to be one exactly when some selected subset of $C$ contains $i$. If $C$ is absent, the union of its selected subsets must miss some element, so the inequalities hold. The empty union imposes no condition.

At positive cut depth replace the last inequality by
```math
p_{C,i}\ge0,\qquad \sum_{i\in C}p_{C,i}=1-x_C,\qquad p_{C,i}+z_{C,i}\le1.
```
The variables $p$ can put unit mass on a missing element whenever $C$ is absent. For every nonempty $D\subseteq C$ of size at most the cut depth add
```math
x_{C\setminus D}\le x_C+\sum_{i\in D}p_{C,i}.
```
These inequalities hold for the witness just described. At depth one, summing two such inequalities and using the mass bound gives $x_{C-i}+x_{C-j}\le1+x_C$ for $i\ne j$. At depth $n$ the same argument covers arbitrary pairs with union $C$. The auxiliary variables can stay continuous.

When the cap is below half, singletons and doubletons are forbidden. For a singleton, adjoining it injects the rows omitting its element into the rows containing it. For a doubleton, adjoining it injects rows missing both elements into rows containing both. In either case some frequency reaches half.

## Bounding height

Following the empty-set-free convention in [Chenxiao Tian, *Frankl's Conjecture at Height Four and the Structure of Height-Five Counterexamples*](https://arxiv.org/abs/2608.25147), count the **nonempty** selected members in a longest strict inclusion chain. If the empty set belongs to the family, counting it raises the height by exactly one. For example, `"height": 5` permits chains of six selected members when the first is empty. The parameter changes only the allowed chains. The frequency cap still uses the input size $m$, including the empty set if present. The model does not resolve the height-six case.

For a cap $H$, introduce a nonnegative continuous variable $d_A$ for every subset of $U$ and impose

```math
d_{\varnothing}=0,\qquad
d_A\ge d_{A\setminus\{i\}}+x_A\quad(i\in A),\qquad d_U\le H.
```

Along any path from the empty set to $U$ that adds one element at a time, $d_U$ bounds the number of selected nonempty sets visited. Every strict chain extends to such a path. Conversely, take $d_A$ to be the largest number visited on a path ending at $A$. These values satisfy every inequality whenever the height is at most $H$. The formulation is therefore exact for binary selections. It adds $2^n$ continuous variables and $n2^{n-1}+2$ constraints.

The checker ignores the solver's $d_A$ values. It visits the selected nonempty masks in increasing integer order, assigning each one plus the largest chain length of any selected proper nonempty subset, with zero for an empty maximum. It reports the actual height when the cap is enabled. For a small control, add `"height": 2` to a copy of `demo.json`. The supplied `demo.sol` passes this cap and fails at 1.

## Symmetry and optional minimality conditions

Permuting suffix coordinates preserves the profile. The model may sort them by nonincreasing degree, breaking ties lexicographically by their degrees inside consecutive prefix cells. To compare adjacent signatures, let $d_j$ be their difference at position $j$. Flags satisfy $d_j\ge g_j-(m+1)g_{j-1}$ with the boundary flags fixed to zero. Before a strict positive difference, all flags must remain zero and a negative difference is forbidden. Once a strict positive difference occurs, flags may remain one up to the final position. Sorting the signatures therefore never discards an entire symmetry class.

With `minimal=true`, write $m=2t+1$. The following are necessary conditions.

1. At least three elements have degree $t$. For any two elements, remove one inclusion-minimal row containing each. Each removed row cannot be a union of two other rows, since one would have to contain the specified element. Removing the one or two distinct rows preserves union closure. By minimality the remaining family has some frequency at least $t$. Neither of the two specified elements can retain frequency $t$, so a third element already had frequency $t$.
2. For every $i$, the rows omitting $i$ have some element present in at least half of them. This follows by minimality, since there are at least $t+1$ such rows and hence a nonempty member.
3. In direction $i$, let $r_i$ count all pairs $`A,A\cup\{i\}`$ with $i\notin A$ in the family, and let $r_i^E$ count those with both endpoints in $\mathcal E$. The [projection argument](../height.md) gives $r_i\ge3$ and $2r_i^E\ge r_i-1$. In particular every direction has a [residual edge](residual_edges.md).

Binary selectors implement conditions 1 and 2. For condition 3 the model marks $S_i$ by one unit of continuous mass distributed among selected rows omitting $i$. For every other element $j$, the mass on rows containing $j$ must be at least $z_{U-i,j}$. Hence every row receiving positive mass must contain every element occurring anywhere among the rows omitting $i$. This forces just $S_i$. The nonnegative residual variables $e_A$ equal the selected rows after subtracting these masses and the top.

For $`B=A\cup\{i\}`$ with $i\notin A$, use nonnegative continuous variables $u_{i,A}$ and $v_{i,A}$ with

$$
x_A+x_B-1\le u_{i,A}\le\min(x_A,x_B),\qquad
v_{i,A}\le\min(e_A,e_B).
$$

The first bounds force $u_{i,A}=x_Ax_B$ for binary selections. The sum of $u_{i,A}$ over $A$ is thus exactly $r_i$. The residual sum $V_i=\sum_A v_{i,A}$ can take any value from zero through $r_i^E$. Requiring $V_i\ge1$, $r_i\ge3$ and $2V_i\ge r_i-1$ therefore implements condition 3 exactly. The checker counts both kinds of edges directly from the selected masks. The additional full-edge variables contribute $n2^{n-1}$ continuous variables and $3n2^{n-1}+2n$ constraints beyond the single-residual-edge test.

## Practical use and verification limits

The propagation constraints alone number $n(n-1)2^{n-2}$, in addition to initialization, closure, profile, and other constraints. The default model uses $2^n$ selection bits, symmetry flags and two arrays of $n2^{n-1}$ continuous variables. At depth $d$, the number of extra subset cuts is $\sum_{j=1}^d\binom nj2^{n-j}$. Compare this with the $\Theta(4^n)$ pairs in the direct union formulation. Each increment of $n$ more than doubles the principal constraint count. During optimization, solver memory and elapsed time can far exceed file size and generation time.

The following sizes were measured for the 13-coordinate profile in `example.json`, keeping `greedy` enabled and varying the optional restrictions.

| Restrictions | LP bytes | Constraints | Binary | Continuous |
| --- | ---: | ---: | ---: | ---: |
| Minimality disabled, no height cap | 28,444,494 | 487,734 | 8,264 | 106,496 |
| Minimality enabled as supplied | 55,824,782 | 762,557 | 8,433 | 274,432 |
| Minimality enabled and height capped at 5 | 58,429,510 | 815,807 | 8,433 | 282,624 |

HiGHS 1.8.0 read the supplied version and reported 3,492,569 matrix nonzeros. No large instance was solved. HiGHS solved the small positive control both without a height cap and at height cap 2. It rejected the control at cap 1 and the strict version without a height cap. The positive control admits more than one answer. A returned solution may differ from `demo.sol`. Gurobi, CPLEX and COPT were not used in these tests. In a separate earlier solver cross-check, HiGHS agreed with exhaustive family enumeration on 466 three-coordinate instances spanning strict and relaxed degree caps. All 41 feasible solutions passed the decoder, and the other 425 instances were infeasible.

The standard-library tests exhaust all 256 families on three bits at each of the four possible cut depths and compare the canonical closure witness with direct pairwise closure. They separately test all 256 families at every height cap from 0 to 3 by comparing the LP inequalities, enumeration of saturated chains and the selected-row checker. For the two edge bounds they test all $3^8=6{,}561$ nested pairs $\mathcal E\subseteq\mathcal F$ on three bits in all three directions, comparing the constraints and decoder with the number of rows lost under projection. They also inspect a known model solution, check the prefix formula, reproduce both default demo LPs and exercise several decoder paths. The tests do not constitute a proof of infeasibility for any research instance.

For larger searches, first eliminate impossible prefix histograms analytically. Give each remaining profile its own immutable input and solver log. If many cells have zero mass, substitute those zeros before building a custom model. Other options include lazy pairwise union constraints separated at integer solutions, a SAT encoding with cardinality constraints, or a row-based formulation with a small number of candidate output rows for each pair of fixed prefix cells. For progress tracking, distinguish an infeasibility status from a time limit, an interrupted run and a numerical failure. To support a theorem based on infeasibility, seek independently checkable proof certificates or an exact replay in addition to solver logs. A decoded positive witness is much easier to verify directly.

A profile search covers the specified class of labeled families. To infer a result for all families of a given size, one also needs a valid reduction to the chosen class and an exhaustive list of profiles.
