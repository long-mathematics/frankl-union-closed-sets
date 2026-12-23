# Three high bits after projection

Computer-assisted research draft for independent review, 23 December 2026.

**Result on one box.** Use the [grouped entropy argument](../grouped/README.md) and its [parameter box](../empty-input/cell.json) for $579\le m\le599$. Given the initial list, take any free six outside it. The required gain holds if at least **three** of these bits have input entropy at least .155 nats conditional on all other bits. In fact the following weaker test suffices.

1. Build a final segment $L$ backwards. Among the remaining bits of the six with entropy below .018 conditional on all bits other than that bit and $L$, choose a lightest by simplex weight and prepend it to $L$. Stop when no bit qualifies.
2. After projecting off $L$, require at least three of the remaining bits to have conditional entropy at least .155 given all other projected bits.

The second condition implies $|L|\le3$. The stronger initial hypothesis implies the test because removing conditioning cannot lower entropy. For the same reason the weights in order of selection are nondecreasing. Choose three qualifying bits $U$ immediately before $L$ and place the other unselected bits of the six immediately before $U$. All unselected bits have the [improved baseline](../six/README.md#high-bits-and-the-last-bit) $B$ at threshold .018, even after subtracting the information terms $J_i$ defined in the grouped argument.

The proof below uses the same comparisons and conclusions on a single box. It leaves cases with too few qualifying bits and the other boxes open.

## Transfer for three bits

First assume the total weight of $L$ is at most .800. Reserve $.032 b_i$ from each selected bit, with $b_i$ its conditional input entropy at selection. In the [group inequality](../grouped/README.md#a-scalar-bound-for-groups-of-any-size) take $C=9$, $a=.1$, $D=579\cdot .032$ and
$$
 P_A=14.360+51.448s-68.103s^2-17.291j+.05908/F_A-9.65u .
$$
Here $j$ is the rank on $U$ and $u$ counts missing upward partners among the three bits on the projected group. Averaging orders on $U$, each bit is last among the three with probability $1/3$. The same derivative .05 pays $579\cdot .05/3=9.65$ times the total input mass of missing partners **off the empty exterior**. Indeed the empty row itself already pays $d_0=1/(599\cdot .222)$ of the forced absence probability. We can omit the entire empty exterior from the transfer. It is a singleton by freeness. This preserves the separate empty-output credit.

The [transfer check](transfer3.py) bounds $P_A$ on intervals of width $1/5000$ and verifies the reserve by (1) in the grouped argument. For each exterior the correction from rounding the minimizing parameter to the nearest .05 is at most $9\cdot .00033$, since $G(x)\le x^2/(2(1-|x|))$ for $|x|\le .025$. The interval $[-10,10]$ still suffices since $|\log(Y_A/F_A)|<9$ and the mixed norm on at most eight leaves is at least $8^{-.1}$ times their sum. The interpolation allowance for the log ratio uses the [second derivative bound of 900](../empty-input/README.md#arithmetic-and-replay) and twenty units of rounding at scale $10^{12}$. As before, the transfer inequalities are affine in $u$, so both endpoints $0,3-j$ suffice.

The lower bound for the resulting additional gain at scale $m$ is
$$
 14.360+51.448(.405)-68.103(.179)-17.291(3)(.406)
 +.05908/.222-9(.00033)-\frac{14.360+.05908}{579(.221)}>2.096 .
$$
The last term removes the empty row's contribution to the global score estimates. Its exact input probability is $1/(mh)$, and its score and rank vanish.

## Paying the selected bits

The ambiguity calculation from the [six-bit proof](../six/README.md#selecting-the-bits-charged-to-edges) has at most two previous selections of combined conditional entropy below .036. For a bit with weight bounded by $w$ the weight selected through this step is at most $\min(.800,3w)$ by the ordering. In each of the bins below the [replay](replay.py) uses the upper endpoint for $w$.

| Weight interval | Slope $c$ used for edges |
|---|---:|
| 0 to .120 | .170 |
| .120 to .160 | .165 |
| .160 to .200 | .155 |
| .200 to .225 | .148 |
| .225 to .250 | .138 |
| .250 to .300 | .130 |
| .300 to 1 | .130 |

On every entropy interval of width .0001 through .018 the replay verifies one of
$$
 \Delta_i-J_i\ge .032b_i+1.050/599,\qquad
 .9(\Delta_i-J_i)\ge (.032+.9c)b_i.
$$
Use $\alpha_i=0$ in the first case. In the second use $\alpha_i=.1$, giving a payment beyond the reserve and $.9 J_i$ of $(.9c-.1\lambda)b_i+.1b'_i$. The [edge table](../six/edges.py) uses three for the discount and division of ordinary slack. Every charged bit gives more than $1.050/m$. Since $599B>1.050$, the total at scale 599 is at least $3(599B)+3(1.050)+2.096$. This exceeds the requirement in the [log](replay.txt).

## Total selected weight above .800

Here use neither transfer nor reserve. The original slope check with weight cap one gives either a direct payment $B$ or a slope of at least .150. Again use the discount for three. Take the smaller of the edge price and $599B$ plus the direction's own mark slack in each .005 weight bin. For each other mark use $b_0-2.5w_i$, where $b_0$ is a common lower bound for its slack plus $2.5w_i$.

For $z$ selected bits let $i_1,\dots,i_z$ be the lower bin indices, so $160-z\le\sum i_k\le200$. Minimize the sum of the selected prices plus $2.5\sum i_k/200$ by keeping the minimum for each possible index sum. Add $(15-z)b_0-2.5$ for the remaining marks and $(6-z)599B$ for unselected bits. All margins are positive. Since the selected prices include their marks and the remaining marks cannot be ordinary lower endpoints of selected edges, no slack is used twice.

## Reproduction

Use the [grouped proof](../grouped/README.md) and the same [six-bit prerequisites](../six/README.md#replay). Run here with Python 3.10 or newer.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
```
