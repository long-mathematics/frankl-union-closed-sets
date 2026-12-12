# A vanishing fraction of distinct unions would imply Frankl

Research draft for independent review · 12 December 2026 · [Restriction results](README.md) · [Arithmetic check](check_vanishing.py)

The [five-eighths estimate](five-eighths.md) bounds the fraction of distinct unions by a constant. Here we examine a bound tending to zero. The latter would settle the conjecture, even for the special restrictions obtained by omitting a single point. This explains why the proposed exponential improvement is a particularly strong target.

## Statement

Include the empty set. Write $a$ for the number of distinct rows in a restriction and $g$ for its number of nonempty union-irreducible generators. A component is defined by joining two generators when they intersect. One generator meeting all the others suffices for connectedness.

**Theorem.** The following assertions are equivalent.

1. Frankl's union-closed sets conjecture holds.
2. There is a function $\varepsilon(g)\to0$ such that $a\le \varepsilon(g)2^g$ for every connected restriction obtained by omitting one point of a strict counterexample.

The forward implication is vacuous. In the reverse direction we prove more. If any strict counterexample exists, there are connected strict counterexamples with a point whose omission is connected, retains more than half the rows and satisfies

$$
g=g_0+4r+1,\qquad a=a_0\,16^r+1\qquad(r=1,2,\ldots)
$$

for fixed $g_0$ and $a_0>0$. In particular $g-\log_2 a$ stays bounded. The ambient families need not be minimal. Here $g$ always counts generators **after omission**.

## Starting family and two conditions

Assume a strict counterexample $\mathcal F$ with $m$ rows including the empty row. We may suppose $m\ge200$ by taking a Cartesian power on disjoint copies. Each point keeps its frequency. No numerical lower bound from a computer-assisted exclusion is needed. Fix an active point $x$ in the first copy of $\mathcal F$ in

$$
\mathcal E_0=\mathcal F\times\mathcal F\times\mathcal F .
$$

For a base row $(A,B,C)$, condition 1 holds if $A,B$ are both top rows. Condition 2 holds if $A,C$ are both top rows. There are $m-1$ base rows of each of the two single-condition types, and one base row satisfies both. A condition that holds at a row continues to hold at every larger row.

## One extension step

At step $r+1$ attach four disjoint new blocks of four points each. Split each block $U$ into designated pairs $P_1,P_2$. Above a row of $\mathcal E_r$, use neither condition unless **all** blocks from all earlier steps are full. If they are full, use precisely the conditions on its base row. On each new block allow the indicated traces independently across the four blocks.

| Active conditions | Allowed traces on $U$ | Number of extensions |
| --- | --- | ---: |
| Neither | $\varnothing,U$ | $2^4=16$ |
| Only $j$ | All subsets of $P_j$, and $U$ | $5^4=625$ |
| Both | All subsets of $U$ | $16^4=65{,}536$ |

These are union-closed trace families, nested when the set of active conditions grows. The prefix of a union has every condition active at either input, possibly more. Its allowed trace family therefore contains both input traces and their union. Induction proves union closure. The empty row remains present.

The all-full history occurs exactly once over every base row. Thus each stage changes the baseline of 16 extensions per row by the same total

$$
D=2(m-1)(625-16)+(65{,}536-16)=1218m+64{,}302 .
$$

In particular $|\mathcal E_{r+1}|=16|\mathcal E_r|+D$. Requiring every earlier block to be full is what keeps $D$ independent of the stage.

## Maintaining strict frequencies

For a point $i$ in a family of size $N$ use its integer margin $\Delta_i=N-2d_i$. A previously present point has new margin at least $16\Delta_i-D$. A new point in $P_1$ occurs in three of five traces under condition 1 alone and one of five under condition 2 alone. The neither and both cases are balanced. Its exact new margin, also valid on $P_2$ by symmetry, is

$$
 (m-1)\big[(5-6)5^3+(5-2)5^3\big]=250(m-1).
$$

The starting margins are at least $m^2$. Both $m^2$ and $250(m-1)$ exceed $D/15$ for $m\ge200$. Indeed the two differences after multiplying by 15 are positive at 200 and increasing thereafter. Since $16(D/15)-D=D/15$, every margin stays strictly above $D/15>2$.

## A connected restriction

Let $V_r$ be the full support of $\mathcal E_r$ and $z$ a fresh point. Adjoin two rows

$$
(V_r\setminus\{x\})\cup\{z\},\qquad V_r\cup\{z\}.
$$

The union of the first new row with any old row is one of these two, so closure is preserved. Old margins decrease by at most two and $z$ has degree two. This is still a strict counterexample. Its generator graph is connected as well. The smaller new row is irreducible and meets every old generator, since $\{x\}$ cannot be present in a strict counterexample. Adding the singleton would inject rows missing $x$ into rows containing $x$. The larger new row is a union of the smaller one and $V_r$.

Now omit $x$. Both conditions were inactive above every surviving base row. Before adjoining the new smaller row, the restriction therefore has the form

$$
  (\mathcal F_{\bar x}\times \mathcal F\times\mathcal F)
     \times\{\text{empty or full independently on each of }4r\text{ blocks}\},
$$

where $\mathcal F_{\bar x}$ consists of the original rows missing $x$. Put $a_0=|\mathcal F_{\bar x}|m^2$ and let $g_0$ count the generators of the first parenthesized factor. For a Cartesian product with empty rows, each nonempty irreducible is an irreducible in one factor and empty in the others. Hence the free blocks add exactly $4r$ generators. The surviving new row is a new top with a private point $z$ and meets every other nonempty row. It adds exactly one more generator. This proves the two claimed formulas, with

$$
 \lim_{r\to\infty}a/2^g=a_0/2^{g_0+1}>0.
$$

As the omission has just one intersection component, that component itself must fail the [local comparison](../full-conjecture/union-products/transfer.md). Thus a vanishing bound for **all** connected components failing the local comparison would also prove Frankl.

## Scope and checks

The construction leaves room for a better **constant** fraction such as $1/2$. It does not address bounds restricted to minimal counterexamples, to incomparable generators, or to the generator count of the ambient family. No starting counterexample has been constructed.

The [checker](check_vanishing.py) verifies the trace inclusions, trace union closure, all extension counts and margins, and the polynomial inequalities used above. It also checks the two added rows on the two possible values of the anchor bit. Run the following in this directory.

~~~sh
python3 -IB check_vanishing.py | diff -u vanishing_checks.txt -
~~~
