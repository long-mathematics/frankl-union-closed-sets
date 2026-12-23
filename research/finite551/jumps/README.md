# How many conditional entropies can jump on erasing a point?

Research draft for independent review, 23 December 2026.

The [low-bit test](../seven-low/README.md) prepends bits one at a time. A problem is that several low entropies might all rise past the middle range after an erasure. We give a bound for a single erasure under the [tilted input law](../README.md). It rules out some transitions on the [test box](../empty-input/cell.json). It does not complete that box or change the size bound.

## A simultaneous bound

Let $X$ have the tilted law on a finite union-closed family, with nonnegative weights $w_i$ summing to one. Use nats. Write $b_i$ for the entropy of bit $i$ given every other bit, and $b_i^{(-e)}$ for its entropy given all except $i,e$. Let $p_e=\Pr(e\in X)$, and set
$$
 L(a,b)=(a+b)\log(a+b)-a\log a-b\log b,\qquad
 C_i=\exp(8.32w_i-3.27w_i^2),
$$
using the continuous extension at zero. For any list $K$ of $k$ distinct points other than $e$,
$$
 \sum_{i\in K}(b_i^{(-e)}-b_i)
 \le L(k(1-p_e),p_e)+b_e\sum_{i\in K}C_i. \tag{1}
$$

The first term is essential in general. In the family consisting of the empty set and a two-point set, the two columns determine each other. Both fully conditioned entropies vanish while either erasure leaves positive entropy.

### Proof

Fix $i$ and a pattern on all other points except $i,e$. Write $a_0,a_1$ for the two row probabilities with $i$ absent, and $d_0,d_1$ with $i$ present, subscripted by the value of $e$. Missing rows have mass zero. The contribution to the jump is
$$
 J=L(a_0+a_1,d_0+d_1)-L(a_0,d_0)-L(a_1,d_1).
$$
Skip patterns where one side of the $i$ split has zero mass. For each complete $i$-edge, $1\le a_j/d_j\le C_i$ by the tilt $F(s)=\exp(-1.78s-3.27s^2)$ and $s\le1-w_i$ at the lower endpoint. The analogous monotonicity holds for $e$.

* If $a_0,d_0>0$, concavity and the tangent at $(a_0,d_0)$ give $J\le(a_1+d_1)\log(1+C_i)$. Since $a_1\le a_0$ and $d_1\le d_0$, the quantity $L(a_0,a_1)+L(d_0,d_1)$ is at least $2\log(2)(a_1+d_1)$. Thus $J$ is at most $C_i$ times this entropy contribution.
* If $a_0=0$ and $d_0>0$, closure forces $d_1>0$. By decreasing increments in the second argument, $J\le L(a_1,d_0)\le C_i L(d_1,d_0)$, using monotonicity and homogeneity.
* If $d_0=0$, decreasing increments in the first argument give $J\le L(a_0,d_1)$. Retain just the cases with $a_0>0$.

For fixed $i$ the first two charges together cost at most $C_i b_e$. In the last case each row of mass $a_0$ is used at most once per direction. Each row of mass $d_1$ is used at most once **across all directions**. Indeed, if that row is $U\cup\{e\}$, two charges would require both $U\setminus\{i\}$ and $U\setminus\{j\}$ present with $i,j$ distinct in $U$, but $U$ absent. Their union is $U$. Summing by superadditivity and monotonicity of $L$ proves (1).

## Application on one box

Suppose $p_e\le.406$ and $b_e\le.018$. The first term of (1) increases with $p_e$ up to .406. To see this put $x=p_e/(1-p_e)\le1$. The derivative is $\log(1+k/x)-k\log(1+x/k)$, positive for $k\ge2$ since the first term is at least $\log3$ and the second at most one. For $k=1$ use the binary entropy derivative.

Each line bounds the **average** entropy after erasure if all $k$ points meet both stated caps. In particular at least one stays below .400.

| $k$ | Weight cap | Initial entropy cap | Upper bound on average after erasure |
|---:|---:|---:|---:|
| 3 | .070 | .018 | .39959 |
| 4 | .200 | .018 | .39045 |
| 7 | .060 | .155 | .37999 |
| 8 | .120 | .155 | .37931 |
| 9 | .150 | .155 | .37633 |

For example, if $e$ is selected first and four other initially low points have weights at most .200, a stop immediately after $e$ leaves at least one middle bit among those four. Further erasures require control of the projected mass ratios before reusing (1). The projected support is still union-closed, but its masses may no longer have the original tilt.

The [rational check](verify.py) uses 60 terms of the inverse hyperbolic tangent expansion for logarithms with the remaining terms bounded by a geometric series. The exponential series remainder starting at degree 20 is at most twice its first term for arguments between zero and two. The final column is rounded upward in units of $10^{-5}$.

```bash
python3 -IB verify.py
```
