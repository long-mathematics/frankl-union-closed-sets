# A chain and any number of binary generators

Research draft for independent review · 11 December 2026 · [Binary theorem](pivotal.md) · [Exact checks](chain_checks.txt)

**Update.** A [separate grid argument](two-chains.md) proves the two-chain inequality and thus covers arbitrary mixtures of chains and private-point families.

**Theorem.** Start with a chain $T_0\subseteq\cdots\subseteq T_{d-1}$, with $d\ge2$. Select one of its rows and add the union of any sublist of arbitrary sets $G_1,\ldots,G_n$. Write $m$ for the number of distinct outputs. Independently choose the chain index uniformly and each binary bit fairly. Let $P_i$ be the probability that toggling binary bit $i$ changes the output. Let $Q_s$ be the probability, over the binary choices, that replacing $T_{s-1}$ by $T_s$ changes the output. Then in natural logs,
$$
 \boxed{\quad \ln m\ \ge\ (\ln 2)\sum_i P_i+
                  \sum_{s=1}^{d-1}\ln\frac{s+1}{s}\,Q_s .\quad} \tag{1}
$$
Repetitions are permitted. The chain need not be disjoint from the binary sets. When $d=2$ this is the [pivotal-generator inequality](pivotal.md) after suppressing points forced by $T_0$.

**Application.** For a strictly increasing chain charge its $s$th difference $T_s\setminus T_{s-1}$ at any one point with weight $\ln((s+1)/s)$. These weights sum to $\ln d$. For every other factor formed by free generator choices with [private points](markers.md), charge each private marker $\ln2$. Then the product bound
$$
 \ln |A_1\vee\cdots\vee A_k|\ \ge\
  \sum_{a=1}^k\sum_v w_v(A_a)\prod_{b\ne a} q_v(A_b)
 \tag{2}
$$
holds for one chain factor and arbitrarily many such other factors. Here $q_v$ is the uniform omission probability and the product on the left counts distinct unions. Merge fixed rows into the chain. Absence of a marker in every other factor suffices for the respective change, proving (2) by independence. One can even use the chance that some point of the whole private part, or the whole chain difference, survives.

**Mixtures.** The [averaged two-family inequality](equivalence.md) holds for any law of private-point families augmented by one fixed chain. Mixed pairs satisfy (2) and private-point pairs satisfy the marker theorem. For two copies of the same chain we need
$$
 2\sum_{s=1}^{d-1} (s/d)\ln((s+1)/s)\le\ln d.
$$
Pair $s$ and $d-s$. The smaller index has at least as much weight, so their weighted average omission probability is at most $1/2$. Average the pair inequalities using independence. More generally one can include several chain families if one verifies (2) between distinct chains for the same choice of markers.

The chain weighting matters. For the obstruction to equal weights with repetitions, take $T_0=T_1=T_2=\varnothing$, $T_3=\{1\}$ and $G_1=\{1\}$. There are two outputs. The binary charge in bits is $3/4$, and the last difference survives with probability $1/2$. Equal weights totalling two bits would give $3/4+1/3>1$.

## 1. Reducing to increasing families of projections

We first prove a statement about a family $F$ of pairs $(j,X)$ with $0\le j<d$ and $X\subseteq[n]$. Assume it contains $(0,\varnothing)$ and is closed under taking the maximum of the first coordinates and the union of the second. Write
$$
 A_j=\{X:(j,X)\in F\},\quad C_j=A_0\cup\cdots\cup A_j,
 \quad c_j=|C_j|,\quad m_j=\sum_{r=0}^j |A_r| .
$$
Each $C_j$ is union-closed and contains the empty set. For a uniform $Y\subseteq[n]$, put $q_j=\Pr(\exists X\in A_j,\ X\subseteq Y)$. We will prove
$$
 \boxed{\quad
 \ln m_{d-1}\ \ge\ \frac1d\sum_{j=0}^{d-1}\ln c_j+
     \sum_{j=1}^{d-1}\ln\frac{d-j+1}{d-j}\,q_j.
 \quad} \tag{3}
$$

Here is why (3) suffices. Ignore the forced points in $T_0$. For any other point $v$, let $s$ be its first chain index, using $s=d$ if it never occurs. Give it mask
$$
 (d-s,\ \{i:v\in G_i\}).
$$
Take $F$ to be the closure of these masks under the indicated operation, including the empty combination. If the chosen chain index is $d-1-j$ and the unselected binary bits form $Y$, the absent points are exactly those with masks below $(j,Y)$ in the product order. Their join determines them and ranges over $F$. Thus $m=m_{d-1}$.

For $r\ge1$, the event defining $q_r$ is precisely that some point with first mask coordinate $r$ has its second coordinate contained in $Y$. Indeed a join attaining $r$ uses such a mask. This means $q_r=Q_{d-r}$. For fixed $j$, the possible patterns of absent points as $Y$ varies number exactly $c_j$, since the available second-coordinate masks generate $C_j$. The binary theorem applied at that chain index bounds the total conditional binary charge by $\ln c_j$. Average and use (3) to prove (1).

## 2. The potential for accumulated overlaps

At step $j=1,\ldots,d-1$ set
$$
 u=d-j,\quad \lambda=\ln((u+1)/u),\quad
 R=m_{j-1}/c_{j-1},\quad y=c_{j-1}/c_j,\quad
 e=|A_j\cap C_{j-1}|/c_{j-1}.
$$
We have $1\le R\le j$, $0<y\le1$, $0\le e\le1$ and
$$
 m_j/c_j=1+y(R-1+e).
$$
As $A_j$ is stable under $C_{j-1}$ and is an upper subset of $C_j$, the [two fibre bounds](pivotal.md#2-comparing-a-uniform-cube-with-a-uniform-family) give
$$
 q_j\le\min\{1-y+ye,\ e+(1-y)/(2y)\}. \tag{4}
$$
This includes $A_j=\varnothing$.

Use the potential $V_j=\ln(1+(m_j/c_j-1)/(d-j))$. We have $V_0=0$ and $V_{d-1}=\ln(m_{d-1}/c_{d-1})$. The inequality needed is
$$
 V_j-V_{j-1}+\frac jd\ln(c_j/c_{j-1})\ge\lambda q_j.
$$
Summing gives (3) by telescoping. On substitution it remains to show
$$
 \lambda(1-q_j)+\ln\frac{u+y(R-1+e)}{u+R}
                   -\frac jd\ln y\ \ge\ 0 . \tag{5}
$$
For fixed $j,u,e,y,q_j$ the derivative in $R$ has the sign of $u(y-1)+y(1-e)$, independent of $R$. It suffices to prove (5) for $R=1$ and $R=j$.

## 3. The first step

When $j=1$, necessarily $R=1$. Equation (5) amounts to
$$
 \ln(1+ye/u)-\frac{\ln y}{u+1}\ge\lambda q_j. \tag{6}
$$
Insert the minimum in (4). On each interval of $e$ where the chosen upper bound is affine, the difference in (6) is concave in $e$. Check zero, one, and any interior switch.

* At $e=1$, use $\ln((u+y)/(u+1))\ge\ln y/(u+1)$ by concavity.
* At $e=0$, use $(u+1)\ln(1+1/u)\le2\ln2$ for $u\ge1$, by differentiation. We have
$$
 -\ln y\ge2\ln2\min\{1-y,(1-y)/(2y)\}.
$$
For $y\le1/2$, $-\ln y/(1-y)$ is decreasing and takes the value $2\ln2$ at $1/2$. For $y\ge1/2$, $-y\ln y/(1-y)$ is increasing with value $\ln2$ at $1/2$. The endpoint $y=1$ is immediate.
* For $y<1$ a switch inside the interval requires $y>1/2$, $ye=y-1/2$, and the common bound is $1/2$. The left side of (6) becomes
$$
 \ln(1+(y-1/2)/u)-(\ln y)/(u+1).
$$
Its minimum occurs at $y=1-1/(2u)$ by differentiation. There the value is $\lambda+\frac{u}{u+1}\ln(1-1/(2u))$. To see this is at least $\lambda/2$, set $h=1/u$ and use
$$
 (1+h)\ln(1+h)+2\ln(1-h/2)\ge0\quad(0\le h\le1).
$$
The expression is zero at both ends, its derivative starts at zero and its second derivative $1/(1+h)-2/(2-h)^2$ changes sign once from positive to negative. Thus the minimum is at an endpoint.

For $y=1$ the two bounds coincide throughout. This completes the first step.

## 4. Later steps

Let $j\ge2$. At $R=1$ the first-step argument proves (5) verbatim with (4), since $j/(u+j)\ge1/(u+1)$ and $\ln y\le0$.

At $R=j$, use $q_j\le1-y+ye$ and put $t=y(1-e)\in[0,y]$. We need
$$
 \lambda t+\ln\frac{u+jy-t}{u+j}-\frac{j}{u+j}\ln y\ge0. \tag{7}
$$
If $jy\ge1$, concavity gives $\ln(1-t/(u+jy))\ge-\lambda t$ on $[0,1]$. Also $\ln((u+jy)/(u+j))\ge j\ln y/(u+j)$, proving (7).

For $jy<1$ the left side of (7) is concave in $t$. At zero it is nonnegative by the same log concavity. At $t=y$ it becomes
$$
 f(y)=\lambda y+\ln\frac{u+(j-1)y}{u+j}-\frac{j}{u+j}\ln y.
$$
On $0<y\le1/j$ we have $f''(y)\ge0$ because
$$
 \left(\frac{(j-1)y}{u+(j-1)y}\right)^2
 \le\frac1{(u+1)^2}\le\frac j{u+j}.
$$
Moreover
$$
 f'(1/j)=\lambda-\frac{(j^2-j+1)u}{(u+j)(u+1-1/j)}\le0
$$
except possibly for $(j,u)=(2,1)$. Indeed $\lambda\le1/u$, and for $j\ge3$ use
$$
 (1+j/u)(1+(1-1/j)/u)\le (1+j)(2-1/j)\le j^2-j+1.
$$
For $j=2,\ u\ge2$ the product is at most $5/2<3$. Thus $f(y)\ge f(1/j)\ge0$, using the already proved case $jy=1$.

Finally for $j=2,u=1$, the weighted arithmetic-geometric mean gives $(1+y)/3\ge (2y)^{1/3}/2$. Consequently
$$
 3f(y)\ge 3y\ln2-2\ln2-\ln y\ge 1+\ln(3\ln2)-2\ln2>0.
$$
The minimum of the middle expression is at $y=1/(3\ln2)$, and $\ln2>2/3$ suffices for the last sign. This proves (7), completing the proof.

## 5. Scope and replay

The [integer checks](check_chain.py) test (3) and the individual potential steps on small products, including cases with empty levels. They also test (1) directly on small generator lists. Run `python3 -IB check_chain.py | diff -u chain_checks.txt -` with Python 3.10 or later.

The proof uses uniform **Boolean** choices on all but one factor in (4). For a uniform longer chain the fibre comparison need not hold. For example on the chain $0,1,2$ the family $\{0,1\}$ has upper subset $\{1\}$. A uniform chain point lies above 1 with probability $2/3$, exceeding the upper subset's relative size $1/2$. Thus the argument does not give (1) for several chains. The unrestricted [averaged inequality](equivalence.md) remains open. This research draft and software were prepared with AI assistance for independent review.
