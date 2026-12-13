# Exact regular frequencies at prescribed row counts

[Descent and the half case](README.md) · [Checks](check.py) · [Output](checked.txt) · [Research log](../../../research/ongoing.md)

**Research draft for independent review, 13 December 2026.** Let $c$ be the infimum of maximum frequencies over finite union-closed families with nonempty union. A family is regular if all its points have the same degree and separating if all its incidence columns are distinct.

**Theorem.** Fix a rational $c<r<1$. For every sufficiently large integer $N$ with $rN$ integral, there is a separating union-closed family of $N$ distinct sets, containing the empty set, with **every degree exactly $rN$**. The number of points can be taken to be $O_r((\ln N)^{10})$.

We use [Peng's Theorem 1.2](https://hexagonmath.org/pdf/2612.00255v1#page=2), which gives the closure of the regular frequencies as $[c,1]$. We only need one finite regular family of common frequency less than $r$. The basic regular collection of missing sets in §2 follows [Peng's Appendix E](https://hexagonmath.org/pdf/2612.00255v1#page=23). The variable counts in §3 allow exact length as well as exact degree.

By [strict descent](README.md#2-one-deficient-point), the regular frequencies below one are therefore precisely the rationals in $(c,1)$, together with $c$ itself if $c=1/2$. Frequency one is realized by a single nonempty set. At frequency half, [the equality result](README.md#4-what-equality-at-half-would-mean) describes both alternatives for the row counts. We do not know which alternative holds.

The proof also works uniformly as $r$ varies over a fixed closed interval contained in $(c,1)$. Thus one can prescribe the common degree anywhere in that interval times $N$, subject only to integrality for sufficiently large $N$.

## 1. What adding rows must accomplish

Suppose the current family has $m$ rows, $n\ge1$ points and the same **omission count** $d$ at each point. Replace each point by a nonempty block of copies, so old rows use whole blocks. Add the complements of $L$ distinct nonempty missing sets. Require the following properties.

* Each missing set is properly contained in one block.
* The missing sets together with the empty set are intersection-closed and include every singleton.
* Every new point lies in exactly $t$ missing sets.

Then the enlarged family is separating and union-closed, has $m+L$ rows, and has omission count $d+t$ at every point. Indeed a new row united with an old one gives that new row or the top. Two new rows are handled by intersecting their missing sets. All the new rows are distinct from all old rows. Complements of singletons separate the points.

Here is the precise amount of freedom we will use. Put $h=2+\lceil\log_2(t+1)\rceil$.

**Lemma.** For all integers $t\ge32$ and
$$
                   L\ \ge\ 2t h^6+4nt h^2,                         \tag{1}
$$
all three requirements can be met with at most
$$
                          2h^6+h L/t                               \tag{2}
$$
new points in total. The blocks are chosen as part of the construction.

## 2. A collection with one prescribed degree

In §§2–3 we list only the nonempty missing sets, always adjoining the empty set for intersections. For each $1\le u\le t$, construct a collection $A(u)$ on
$$
                          R=2h^2
$$
points, viewed as $2h$ rows of $h$ points. It includes the singletons, has degree $u$ everywhere, and has no set larger than $h$.

On $h$ cyclically ordered points start with the singletons. Adjoin the remaining sets in order of increasing size, one orbit under cyclic translation at a time. The family with the empty set remains a downset. The degree stays constant across the points and each increment is at most $h$. The full cube reaches $2^{h-1}\ge t$. Stop before first exceeding $u$, or upon reaching it, with degree $u_0$ where $0\le u-u_0<h$. Use the same choice on every horizontal row.

In each vertical column of $2h$ points add the edges of a simple regular graph of degree $u-u_0$. For degree $2a$ use both directions of cyclic distances $1,\ldots,a$. For degree $2a+1$ also use the antipodal matching. Distinct edges meet in at most a singleton, as do an edge and a horizontal set. This proves intersection closure and the required degree. In particular $a(t)=|A(t)|$ satisfies
$$
                       Rt/h\le a(t)\le Rt                           \tag{3}
$$
by counting incidences.

## 3. Varying the number of sets at fixed degree

For each $3\le s\le k=1+\lfloor\log_2 t\rfloor$, use $v_s=s(s-1)^2$ points. The following two choices both have degree $w_s=2^{s-1}$, contain all singletons and are closed under nonempty intersections.

1. Take the nonempty sets within each of $(s-1)^2$ disjoint groups of size $s$.
2. Take $s$ disjoint squares of side $s-1$. In each square take all nonempty sets within each row and within each column, counting the singletons only once, and the whole square as one additional set.

The second degree is $2\cdot 2^{s-2}-1+1$. Subtracting the first count from the second gives
$$
 \Delta_s=s[2(s-1)(2^{s-1}-1)-(s-1)^2+1]-(s-1)^2(2^s-1)
          =(s-1)(2^s-s^2)+1 .
$$
Thus $|\Delta_s|$ starts with $1,1,29,141$ at $s=3,4,5,6$.

For each $s$ make an array with $v_s$ rows and $R$ columns. On every row use $A(t-w_s+1)$ from §2. Independently in each column choose one of the two collections above. The duplicate singletons are counted just once and any row set and column set intersect in at most one point. This gives degree $t$ everywhere, and the count can change by $j|\Delta_s|$ above its minimum for any $0\le j\le R$.

Use disjoint arrays for the different $s$. Their total count can vary by **every integer** from zero to $R\sum_s|\Delta_s|$ above its minimum. Indeed $R\ge29$, and each successive step size is at most 29 times the preceding one. For $s\ge6$ this follows from $2^s-s^2\ge(7/16)2^s$ and $\Delta_{s+1}\le s2^{s+1}$, and the first steps were listed explicitly. If the choices so far cover all integers through $b$, then adding zero through $R$ copies of a step of size at most $b+1$ leaves no holes. Since $k\ge6$ and $\Delta_k\ge2^k>t$, the available interval has length at least $Rt\ge a(t)$.

The arrays have altogether $R\sum_s v_s\le2h^6$ points, since $k\le h$ and $v_s\le s^3$. Their minimum count $L_0$ is at most $2th^6$ by counting incidences. Start also with two disjoint copies of $A(t)$ per old point. By (1) and (3) this fits within $L$. Add more disjoint copies of $A(t)$ until the remaining difference from $L$ is smaller than $a(t)$, and use the arrays to fill that difference exactly.

Put the two designated copies in each old point's block and allocate each remaining array or copy wholly within some one block. No missing set can equal a whole block. Intersections across the disjoint components are empty. The copies of $A(t)$ use at most $hL/t$ points by (3). This proves the lemma.

## 4. Matching a prescribed size and degree

Fix an initial regular family with common frequency below $r$, adjoining the empty member if needed. This preserves regularity and can only lower frequency. Write $m\ge2$ for its size and $q$ for its common omission probability. Put $z=1-r$, so $q>z>0$. We must produce $N$ rows with common omission count $zN$.

We will use the lemma twice. The first application constructs factors of nearly specified sizes with exactly the same frequency. The second uses the remaining room in both the row count and the omission count.

Choose constants
$$
       1<\lambda<\mu<q/z,\qquad k\ge2,\qquad
                        m\lambda^{k-1}<\mu^{k-1}.
$$
For all large $N$ choose $J$ with
$$
              \lambda^{k-1}\le \frac{zN}{qm^J}
                     <m\lambda^{k-1}<\mu^{k-1}.
$$
Write $J=ka+j$, $0\le j<k$, $D=m^a$, $U=m^j$. Thus $m^J=UD^k$ and $N=\Theta(D^k)$. For $k$ factors choose multipliers $c_i$, with $j$ of them equal to $m$ and the rest one. Their product is $U$. Start with powers of the initial family of sizes $c_iD$, with $O(\ln D)$ points each.

Let $\theta,\xi>0$ be sufficiently small constants, chosen in this order below. Put
$$
 T=\left\lfloor \frac{\theta D}{(\ln D)^6}\right\rfloor,\qquad
 B=\left\lfloor
   \left(\frac{zN-\xi N/(\ln N)^9}{U(qD+T)}\right)^{1/(k-1)}
                  \right\rfloor .
$$
The bounds on $zN/(qm^J)$ show that, for all sufficiently large $N$,
$$
                         (1+\lambda)/2 < B/D <\mu .                 \tag{4}
$$
The two small corrections in the formula for $B$ have relative size $o(1)$ and the rounding changes the ratio by at most $1/D$.

**First application.** In factor $i$ add $L_i=c_i(B-D)$ rows with omission increment $t_i=c_iT$. Condition (1) holds for small enough fixed $\theta$ and all sufficiently large $N$. Indeed $h_i=O(\ln D)$ with a constant independent of $0<\theta\le1$, and the old number of points is $O(\ln D)$. Thus the right side of (1) is at most $C c_i\theta D$, whereas $L_i>c_i(\lambda-1)D/2$ by (4). Each new factor uses $O((\ln D)^7)$ points by (2). Its size is $c_i B$ and its omission probability is exactly
$$
                           q'=(qD+T)/B .
$$
The multiplier $c_i$ cancels. All factors have the same omission probability, so their Cartesian product has
$$
        P=U B^k\ \text{rows},\qquad
        q'P=U(qD+T)B^{k-1}\ \text{omissions per point}.
$$
There are $O((\ln N)^7)$ points. Since $q'>q/\mu>z$ and $q'P\le zN$, at least a fixed positive fraction of the requested row count remains.

**Second application.** Use the lemma with
$$
                           L=N-P,\qquad t=zN-q'P .
$$
These are integers. From the floor defining $B$,
$$
  \frac{\xi N}{(\ln N)^9}\le t<
  \frac{\xi N}{(\ln N)^9}
        +U(qD+T)\big((B+1)^{k-1}-B^{k-1}\big).
$$
The last term is $O(D^{k-1})=o(N/(\ln N)^9)$. Consequently $t\sim \xi N/(\ln N)^9$. For fixed $\theta$, the right side of (1) is at most $C'\xi N$ for large $N$, since now $h=O(\ln N)$ and $n=O((\ln N)^7)$ with constants independent of $0<\xi\le1$. Choose $\xi$ sufficiently small in view of $L\ge(1-z\mu/q)N$. The result has exactly $N$ rows, common omission count $zN$, and $O((\ln N)^{10})$ points by (2). The empty row has been retained throughout. This proves the theorem.

For uniformity on a closed interval of target frequencies in $(c,1)$, choose the initial family below the lower endpoint and take $\mu$ using the largest allowed $z$. All uses of $z$ are then bounded away from zero and $q$ by fixed margins, and the estimates and choices of constants above are uniform.

## 5. An asymptotic consequence for all row counts

Let $\varphi(N)$ be the least possible maximum degree over families of $N$ rows with nonempty union, without a bound on the ground. Then
$$
                              \lim_{N\to\infty}\varphi(N)/N=c.
$$
The lower bound is immediate. In any closed interval of positive length inside $(c,1)$ there is a fraction with denominator $N$ for all large $N$, and the uniform version realizes it. Take intervals arbitrarily close to $c$. The same argument works with the minimum taken only over regular separating families once $N$ is large. In particular, to prove Frankl it would suffice to find an unbounded sequence of sizes on which the minimum regular maximum frequency tends to at least half. The proof gives no such sequence.
