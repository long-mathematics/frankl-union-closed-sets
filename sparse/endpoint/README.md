# The Liu–Jiang endpoint and a finite frequency correction

Let $p$ be the largest element frequency divided by the size $m\ge2$ of a finite union-closed family. Throughout, logarithms are natural. This note uses the scalar certificate of [Deep Bhattacharjee and Ushashi Bhattacharya, version 1.2.1](https://zenodo.org/records/23645724), denoted by BB, in the entropy method of [Jiang](https://arxiv.org/abs/2609.08291). Its endpoint is specific to the two scalar inequalities (K) and (M). There is no assertion here that the constant is optimal for other couplings or for union-closed families.

## Exact parameters

The equation

$$
(1-x)\log(1-x)+x\log(1+x)=0
$$

has exactly one root $x_*$ in $(0,1)$. The left side vanishes at zero, its derivative there is $-1$, its second derivative on $(0,1)$ is $1/(1-x)+1/(1+x)+1/(1+x)^2>0$, and its limit at one is $\log2$. Put

```math
\mu=\frac12+\frac{(1-x_*)\log(1+x_*)}{2\log2},\qquad
C_*=1-\mu,\qquad w_0=\frac1{2\mu}.
```

BB use the letter $m$ for the parameter called $\mu$ here. Their exact identity $\mu w_0=1/2$ gives $w_0=0.810222099010467390\ldots$. The decimal $0.8102221287\ldots$ next to the identity in the [tagged source](https://github.com/anaxia-research/eUUR/blob/v1.2.1/paper/main.tex) differs. The authors' program uses the exact product. The [parameter check](parameters.py) encloses the root by a sign change on a rational interval of length $10^{-24}$, and encloses $C_*=0.382885259966797796\ldots$ and $w_0$ by rational intervals of length $10^{-18}$. It uses the odd-power series for the logarithm with a geometric remainder.

With $n$ the number of distinct nonzero columns, the [sparse argument](../Slim.md) gives

```math
m>R_*n,\qquad R_*=1+\frac1{1-2C_*}=5.269317422027741805\ldots
```

for every counterexample, subject to the stated inputs. For comparison, the [earlier certificate](../Sharp.md) uses $C=0.38288525$ and gives $R=5.269317058696705\ldots$. The change in the coefficient is about $3.63\cdot10^{-7}$. The finite size exclusions have separate proofs.

The transfer needs an argument because removing the largest avoiding rows need not preserve union closure. In the residual law, both pairs of inputs are sampled independently across the two copies for their first four coordinates. Conditional independence given the past common randomness survives this change. Thus (K) and (M) apply to the tail, where the support of the union is bounded by the **original** family. The independent fourth bit incurs a cost below $0.0011$. The [box verifier](../Slim.cpp) certifies the remaining inequality, including its unbounded range.

## A correction from the rank of the union

Define

$$
v_j=\frac{2j-1}{m^2},\qquad
\Delta_m=\sum_{j=1}^m v_j\log(mv_j).
$$

We claim that

$$
p\ \ge\ C_*+\frac{\Delta_m}{2\log m}.
\tag{1}
$$

This deduction uses the BB scalar certificate alone. In particular it uses no small-family exclusion.

**Proof.** Let $Z_0$ be the union of two independent uniform members, and $Z_4$ the union under the second sampling rule of BB. For the full family the weighted chain rule gives

$$
\frac{1-p}{\mu}\log m
\le w_0 H(Z_0)+(1-w_0)H(Z_4).
$$

For completeness, for a coordinate let $S$ be its conditional probability of absence given the preceding bits of a single uniform input. For the independent pair its conditional output entropy averaged over both input histories is $\mathbb E h(SS')$ with $S'$ an independent copy and $h$ the binary entropy. For the second pair, (K) and conditional independence given past common randomness give a lower bound $(\mathbb E\psi(S))^2$ by Jensen. Averaging (M) on independent histories yields a weighted lower bound $`\mu^{-1}\mathbb E S\,\mathbb E h(S)`$. Sum over coordinates using $\mathbb E S\ge1-p$ and the chain rule. Both outputs are supported on the family.

Order the family by any linear extension of inclusion and let $J$ be the rank of $Z_0$. It is at least the larger of the two input ranks. This maximum has law $v$ since its cumulative distribution is $j^2/m^2$. The function $\log v_j$ is increasing. Relative entropy against $v$ and then stochastic dominance give

$$
H(Z_0)=H(J)\le-\mathbb E\log v_J
\le-\sum_j v_j\log v_j=\log m-\Delta_m.
$$

The other output has entropy at most $\log m$. Substitution and $\mu w_0=1/2$ prove (1).

Since $\Delta_m$ is the midpoint sum for $2x\log(2x)$ on $[0,1]$, it tends to $\log2-1/2$. Thus the gain in (1) is asymptotic to $0.09657359\ldots/\log m$. It exceeds the explicit correction in BB's Theorem B for every $m\ge2$. Indeed, for $a=\lfloor m/2\rfloor/m\in[1/3,1/2]$, the two probabilities of the first $\lfloor m/2\rfloor$ ranks under $v$ and the uniform law are $a^2$ and $a$. Data processing and Pinsker give $\Delta_m\ge2(a-a^2)^2\ge8/81$. Hence

$$
\frac{\Delta_m}{2\log m}\ge\frac4{81\log m}>
\frac1{32m^2}\ge\frac{\log^2(2m-1)}{128m^2\log^2 m}.
$$

## A stronger large-size correction from two coordinates

For $`m\ge30\,000`$ one can replace $\Delta_m$ in (1) by $0.251-1/m$. Indeed the resulting bound is below $0.4001$ since $\log m>10$. Assume $p\le0.4001$ and put $t=1-p$. Then $0.5999\le t\le0.61712$ by the BB frequency bound. The most frequent second element among members avoiding a most frequent first element has conditional frequency at least $C_*>c=0.38288$. The avoiding subfamily has at least two members and is union-closed.

Use [the two-coordinate rank test, Section 2](../frequency/README.md), substituting $c$ for $p_0$ in its lower bound on the mass of block $01$. The derivative in $v$ remains positive because $3/2-2(1-c\cdot0.5999)\log(5/2)>0$. That test gives

```math
\log m-H(Z_0)\ge
[1-(1+2c-c^2)t^2]\log(5/2)+\tfrac32(1+c)t-\tfrac{11}8-\tfrac1m
>0.251-\tfrac1m .
```

The last estimate uses concavity in $t$ and the two endpoint checks in [parameters.py](parameters.py). Substitution into the same weighted chain inequality proves the assertion. The [separate proof through 30,000 members](../frequency/README.md) avoids BB entirely.

## Reproduction and scope of the checks

Run `python3 parameters.py` here and [the linear checks](../README.md) from the parent directory. The following optional commands use an external checkout of [BB v1.2.1](https://github.com/anaxia-research/eUUR/tree/v1.2.1). Set `BB` to the checkout path. Use Python 3 with assertions enabled.

```sh
set -eu
BB=$(cd "$BB" && pwd)
src="$BB/checks/python"
test "$(git hash-object "$src/verify_exact.py")" = b202638fdd70859c5ceee1202c325864688b7820
VERIFY_OUT=$(mktemp -d)
export VERIFY_OUT
python3 "$src/verify_exact.py" scalars bridge kernel mixture
PYTHONPATH="$src" python3 check_tangency.py
```

The authors' scalar, bridge, kernel and mixture runs passed. The bridge had 20 accepted boxes. The kernel had 789 leaves, including 53 in the tangency region. The mixture had 4,101 leaves, including 23 in that region. The program reports the following SHA-256 digests of its leaves.

| Check | Digest |
| --- | --- |
| Bridge | `da37ab8bd3184995e68a5a3915b626b2f9044cb2142e050526fc710e2ee6710a` |
| Kernel | `d537a15bb45c6c5ff61da20daa8a1dae10beb2c26bae6988736f0be95a2ba1e6` |
| Mixture | `8b68722a92adaee8ff6a9d07a57e334e54e080c83e776657abb7f068a70c05e8` |

[check_tangency.py](check_tangency.py) implements the derivatives separately using the interval operations of BB. On the square of radius $0.008$ about $`(x_*,x_*)`$ it checks positive definiteness on $40^2$ rectangles for each gap. For the kernel it treats the branch $\min(x,y)=x$ on the **entire** square, so the other branch follows by symmetry. At the center the kernel argument is $1/2$, the profile has value $\sqrt{\log 2}$ and derivative zero, and both gaps and gradients vanish by the root identity and the exact weights. The curvature check therefore proves nonnegativity on that square given the formulas of BB. We used this check in place of running the separate Arb script.

The replays check the indicated computations. The global reduction, analytic parts of the interval proof and correspondence between the program and the stated profiles are external inputs. No SAT result from BB is required.
