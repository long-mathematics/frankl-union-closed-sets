# Distance from a power set in Reimer's inequality

[Omission witnesses](../ranks/) · [Marked sets](../../../density/marked/) · [Enumeration](check.cpp) · [Constants](check.py) · [Output](checked.txt) · [Research log](../../../research/ongoing.md)

**Research draft for independent review, 23 December 2026.** Let $F$ be a nonempty union-closed family on a finite set $V$. The empty member is optional. Write $w(F)=\sum_{A\in F}|A|$, $m=|F|$, and use binary logarithms with $0\log 0=0$. Define

$$
 D=\frac{2w(F)}m-\log m,\qquad
 d=\min\left(1,\min_{T\subseteq V}\frac{|F\triangle 2^T|}m\right).
$$

The cap allows the empty family as a comparison. The cube on the empty ground has one member.

**Claim.** With $C=2+1/(3\log 3-4)$,

$$
 D\ \ge\ \max\left\{\frac dC,\ \psi(d)\right\},\qquad
 \psi(d)=(1+d)\log(1+d)-d\log d-2d. \tag{1}
$$

The second bound is attained for infinitely many positive distances tending to zero. In particular $d\le (1+o(1))D/\log(1/D)$ as $D$ tends to zero through positive values. Indeed the first bound forces $d=O(D)$, and $\psi(d)=d\log(1/d)+O(d)$.

[Jaime Nistal's Theorem 1](https://conjectures.nist.al/papers/all-m-uc-stability/paper.pdf) compares a family with the extremizer of its own cardinality using the excess above the exact minimum weight. Here the comparison is with a full power set of variable cardinality and the excess is measured from Reimer's bound. We use the upper subfamily estimate in Nistal's Lemma 4 below.

## 1. Transferring distance from a downset

Order the points and identify sets with binary integers. For each $A\in F$ let $R_A$ be the least integer $R$ for which $A$ is the largest member disjoint from $R$. The choice $V\setminus A$ is available. Whenever any member avoids $R$, the largest such member exists by union closure. Put $K=\{R_A:A\in F\}$. These witnesses are distinct and form a downset, as in the [joint rank bound](../ranks/). Indeed for $S\subseteq R_A$ let $B$ be the largest member avoiding $S$. If $R_B$ were smaller than $S$, replacing $S$ in $R_A$ by $R_B$ would decrease the integer and preserve the avoiding members, a contradiction.

The intervals $[A,V\setminus R_A]$ are disjoint since each set in the interval determines $A$ as its largest contained member. Summing their relative sizes and applying Jensen gives $w(F)+w(K)\ge m\log m$. In particular

$$
 D_K=\log m-2w(K)/m\le D.
$$

For $B=R_A$ put $E(B)=\{i\notin B:B\cup\{i\}\in K\}$. Then $E(B)\subseteq A$, since otherwise a larger witness would have the same largest avoiding member. Also $\sum_{B\in K}|E(B)|=w(K)$ by counting edges in the downset.

Fix $T\subseteq V$. In each group of witnesses with the same intersection with $T$, a maximal witness $B$ has $E(B)\subseteq T$. The number of groups is $|K\cap 2^T|$ by downward closure. Thus

$$
 |F\setminus 2^T|\le |K\setminus 2^T|+w(F)-w(K),\qquad
 |F\triangle 2^T|\le |K\triangle 2^T|+m(D+D_K). \tag{2}
$$

We give the downset estimate for completeness. Split $K$ at a point into $K_0\supseteq K_1$, with that point erased, of sizes $a,b$. Set $x=b/m$. With $H$ the binary entropy and $D_i$ the corresponding downset deficits,

$$
 mD_K=aD_0+bD_1+m(H(x)-2x).
$$

This gives $D_K\ge0$ by induction. The empty branch contributes zero. Write $u_i$ for the absolute distance of a nonempty child to a nearest power set. The parent can omit the split point at cost $u_0+b$, or duplicate the better child cube at cost at most $2\min(u_0,u_1)+a-b$, by nesting and the triangle inequality. When $b>0$ the smaller cost is at most

$$
 u_0+u_1+\min(b,a-b)\le u_0+u_1+\frac{m(H(x)-2x)}{3\log 3-4}.
$$

The last inequality follows by concavity between consecutive points $0,1/3,1/2$. When $b=0$ simply use the first child. The zero-dimensional case is exact. Induction gives distance at most $mD_K/(3\log 3-4)$. Apply (2) to that cube to get $d\le CD$.

## 2. Counting the holes and the exterior rows separately

For $0<d\le 3/4$ fix a nearest cube $2^T$. Put

$$
 k=|T|,\quad N=2^k,\quad A=F\cap 2^T,\quad a=|A|,\quad
 t=(N-a)/m,\quad s=(m-a)/m,\quad h=N/m=1+t-s.
$$

Then $a>0$, $s+t=d$. There are $r=mt$ holes. Apply the interval count inside $T$ to $A$ with witness downset $K_A$. Each interval has integer dimension $\ell$ and size at least $1+\ell$. Thus $w(A)\ge ka-w(K_A)-r$. Reflecting $2^T\setminus K_A$ by complementation gives a downset of size $r$ and weight at most $r\log(r)/2$ by Section 1. Consequently

$$
 2w(A)\ge ka+r\log(N/r)-2r. \tag{3}
$$

For each nonempty exterior trace $x\subseteq V\setminus T$ that occurs, put $G_x=\{B\subseteq T:B\cup x\in F\}$ and $g_x=|G_x|$. Then $G=G_x$ is upper in the union-closed family $A\cup G$. With $g=|G|$, Nistal's Lemma 4 gives

$$
 2w(G)\ge 2g\log a-g\log g. \tag{4}
$$

Indeed the disjoint witness intervals for $G$ lie in its upward closure, of cube measure at most $g/|A\cup G|$ by the [upper subfamily comparison, equation (5)](../../../research/full-conjecture/union-products/pivotal.md). Jensen gives $w(G)+w(K_G)\ge g\log a$ and the downset bound finishes (4).

Adding (3) and (4), including the exterior sizes, gives

$$
 D\ge \log h+t\log(h/t)-2t+2s\log((1-s)/h)
       +\sum_x\frac{g_x}m\big(\log(N/g_x)+2|x|\big).
$$

The sum is at least $s\log(h/s)+2s$ since $g_x\le ms$. It is also at least $3s$. Indeed every exterior singleton has $g_x\le N/2$ by comparing with the cube on $T\cup x$, and for $|x|\ge2$ the exterior size alone suffices.

## 3. Optimizing the split

Hold $d$ fixed, let $0\le s\le d$, and set $t=d-s$. Use continuous endpoint values.

For $d\le 1/3$ the first estimate gives

$$
 D\ge f_1(s)=h\log h-t\log t-s\log s+2s\log(1-s)+2s-2t.
$$

This is concave since
$$
 (\ln 2) f_1''(s)=4/h-1/t-1/s-2/(1-s)-2/(1-s)^2<0
$$
using $h\ge1-s$. At zero it equals $\psi(d)$. At the other end,
$$
 f_1(d)-\psi(d)=4d+(1+d)\log((1-d)/(1+d))\ge0
$$
by concavity in $d$ and equality at $0,1/3$.

For $1/3\le d\le3/4$ the second estimate gives

$$
 D\ge f_2(s)=(h-s)\log h-t\log t+2s\log(1-s)+3s-2t.
$$

For concavity multiply $f_2''(s)$ by $h\ln 2$ and write $u=t/(1-s)>0$, $v=s/(1-s)$. We obtain

$$
 8+4s/h-h/t-2h/(1-s)-2h/(1-s)^2
 =3-1/u-4u+v\left(4/(1+u)-2(1+u)\right).
$$

The first three terms sum to at most $-1$. If the coefficient of $v$ is positive, then $u<\sqrt{2}-1<3/7$ and $v\le3-4u$ by $s+t\le3/4$. Substitute this upper bound and multiply by $u(1+u)$ to get

$$
 -1+8u-21u^2+6u^3+8u^4<-(1-4u)^2\le0,
$$

since $6u+8u^2<5$. Hence $f_2$ is concave. We have $f_2(0)=\psi(d)$ and

$$
 f_2(d)-\psi(d)=5d+\log(1-d)-(1+d)\log(1+d)+d\log d.
$$

Its second derivative times $\ln 2$ is $1/(d(1+d))-1/(1-d)^2\le0$. The values at $1/3$ and $3/4$ are zero and strictly positive respectively, the latter by $2^{15}3^3>7^7$.

Finally $\psi$ decreases from $1/3$ to $1$, $C<10/3$ and $\psi(3/4)<9/40$ by the [integer checks](check.py). For $d>3/4$ the linear estimate suffices. For $d=0$ the family is a cube. This proves (1).

## 4. Sharpness and a consequence for Frankl

From a $k$-cube delete the $r=2^j$ sets $\{i\}\cup B$ with $B\subseteq J$, $|J|=j\le k-2$, $i\notin J$. A union giving a deleted set would have an input containing $i$ within that set, also deleted. The full cube is nearest since every proper subcube has at most $2^{k-1}$ members. Thus $d=r/(2^k-r)$, and the deleted sets have average size $1+j/2$. Substitution gives $D=\psi(d)$.

Every Frankl counterexample must have

$$
 d>101/199,\qquad D>0.224149.
$$

Indeed it has $m\ge3$ and cannot be within the stated distance of the cube on the empty ground. For a nearest nontrivial cube at distance $d\le101/199$ the density $a/N=(1-s)/(1+d-2s)$ is at least $1/(1+d)\ge199/300$. Apply the [marked set theorem](../../../density/marked/). For larger distances up to $3/4$ use $\psi(d)\ge\psi(3/4)>0.224149$, and beyond that use the linear estimate. The deficit conclusion alone also follows with the earlier $2/3$ density threshold and $d>1/2$.

## Checks

Run the following here with Boost headers and assertions enabled.

~~~sh
python3 -IB check.py
g++ -std=c++20 -O3 -Wall -Wextra check.cpp -o /tmp/cubecheck
/tmp/cubecheck
~~~

The [output](checked.txt) counts every nonempty union-closed family on five labelled points once by decreasing insertion order. For $j=md$ the nonlinear inequality is checked as $2^{2w(F)+2j}j^j\ge(m+j)^{m+j}$ with $0^0=1$. The program checks the exterior count in (2) for every $T$ and the mean on each nonempty $T$ within distance $1/2$. The enumeration tests the formulas in small dimension. The general claim rests on the proof above.
