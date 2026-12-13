# Linear inequalities for the rank counts of an interval

[Channel proof](closure.md) · [Exact calculation](ranks.py) · [Output](ranks.txt)

**Research draft, 12 December 2026.** The inequalities below apply before a search has assigned point labels to all rows. They illustrate a difference between two rank tests. They do not establish a new minimum size for a counterexample.

Take any $z\subseteq C$, put $d=|C\setminus z|$ and work in $G=\mathcal F\cap[z,C]$. Write $r(x)=|x\setminus z|$ and let $n_r$ count its rows of rank $r$. Let $I_{rs}$ count the pairs $x\subseteq y$ in $G$ of ranks $r,s$, including $I_{rr}=n_r$. For any $0<t<1$ put $u=t/(1-t)$ and
$$
 D_x=\sum_{y\in G:\,y\supseteq x} u^{r(y)-r(x)} .
$$
Adding points in $C$ independently with probability $t$ makes the probability of staying in the family from $x$ equal to $(1-t)^{d-r(x)}D_x$. Canceling this factor in the [normalized channel inequality](closure.md#1-normalize-by-the-chance-of-staying) gives
$$
 \sum_{x\in G}\frac{t^{r(x)}}{D_x}\le1. \tag{1}
$$

## Two relaxations

A bound on the number of extensions of each row separately gives
$$
 B_r(u)=\sum_{s\ge r}\min\left(n_s,\binom{d-r}{s-r}\right) u^{s-r},
 \qquad
 \sum_{r:n_r>0}\frac{t^r n_r}{B_r(u)}\le1 . \tag{2}
$$
This ignores limits on how many rows can use the same extension.

For a stronger test take upper bounds $M_{rs}$ on $I_{rs}$. The choice using only counts is
$$
 M_{rs}=\min\left(n_r n_s,\ n_r\binom{d-r}{s-r},\
                          n_s\binom{s}{r}\right).
$$
The last bound counts from the upper end. Cauchy–Schwarz within each rank in (1) yields
$$
 \sum_{r:n_r>0}
 \frac{t^r n_r^2}{\sum_{s\ge r} u^{s-r}M_{rs}}\le1 . \tag{3}
$$
This choice gives a left side at least that of (2).

For a linear inequality choose constants $c_r\ge0$ and use $1/D\ge2c_r-c_r^2D$ in (1). Then
$$
 \boxed{\displaystyle
 \sum_r t^r\left(2c_r n_r-c_r^2\sum_{s\ge r}u^{s-r}M_{rs}\right)\le1.} \tag{4}
$$
Here one can use actual incidence variables, or independently choose either of the two linear binomial bounds at each $(r,s)$. Any stronger valid upper bounds from a partial assignment also work. For a trial rank vector, choose the smaller available linear bound and set $c_r=n_r/\sum_{s\ge r}u^{s-r}M_{rs}$ on occupied ranks. Freeze these choices before testing other vectors. This gives a linear inequality attaining the value in (3) for the chosen bounds at the trial vector. A rounded version is valid if each coefficient of a nonnegative count is rounded down.

## A strict separation on fifteen positions

Consider the test vector in increasing rank order
$$
 (1,0,0,0,150,1,5,5,15,0,0,0,10,0,15,1).
$$
It has 203 entries when counted with multiplicity. This is an example for comparing the tests only. There is no claim that it survives the other conditions used in the finite search.

It passes (2) for **all** $0<t<1$. Substitute $t=u/(1+u)$ and multiply one minus the left side by
$(1+u)^{15}\prod_{r:n_r>0} B_r(u)$.
The [integer expansion](ranks.txt) has 73 positive coefficients and no negative coefficients.

Take $t=9/25$, $u=9/16$, $c_4=2/5$ and all other $c_r=0$ in (4). Use the upper-end count through $s=13$ and the lower-end count for the last two ranks. This gives
$$
 t^4\left[\tfrac45 n_4-\tfrac4{25}
       \left(\sum_{s=4}^{13}\binom{s}{4}u^{s-4}n_s+
                       (11u^{10}+u^{11})n_4\right)\right]\le1 .
$$
The test vector gives more than $1.02679$. Even the following small-integer relaxation excludes it, giving $10169$ on the left.
$$
 106 n_4-76 n_5-128 n_6-168 n_7-189 n_8-191 n_9
 -179 n_{10}-159 n_{11}-134 n_{12}-109 n_{13}\le10000 .
$$

Run from this directory with Python 3.10 or newer

~~~sh
python3 -IB ranks.py | diff -u ranks.txt -
~~~
