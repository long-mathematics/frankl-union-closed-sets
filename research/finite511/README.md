# At least 511 sets in a strict counterexample to Frankl's conjecture

Computer-assisted research draft for independent review, 14 December 2026

**Claim.** If a finite union-closed family of distinct sets has nonempty union and every point belongs to fewer than half of its members, then it has at least **511 members**. Count the empty set if present.

## Proof and verification guide

The [501-set verification](../finite501/README.md#proof-and-verification-guide) covers sizes through 500. For the extension let $n$ count distinct nonzero incidence columns, merging points that occur in exactly the same sets. The next three calculations apply to all strict failures on the indicated grounds. The last one assumes a minimum.

| Odd sizes | Columns excluded | Argument | Reference output |
| --- | --- | --- | --- |
| 501–599 | $n\ge30$ | [Omission witnesses and trimming](columns/30/README.md) | [Three trees](columns/30/replay.txt) |
| 501–599 | $26\le n\le29$ | [Witnesses in a common fibre](columns/26/README.md) | [Two trees](columns/26/replay.txt) |
| 501–599 | $n=25$ | [Separated initial pair](columns/25/README.md) | [One tree](columns/25/replay.txt) |
| 501–509 | $15\le n\le24$ | [Modified tilt and dimension correction](#1-change-the-input-law) | [Final tree](replay.txt) |

At even size $2k$, deleting a minimal member preserves union closure and leaves degrees at most $k-1$ among $2k-1$ members. Thus the last row also excludes a minimum of size 510. The **601-member** conclusion requires at least **25 distinct nonzero columns**. Neither the unrestricted 601-member bound nor the fifteen-point case follows here.

### Reproduce the calculation

From the repository root, run the [verification script](verify.sh) with Bash, Python 3.10 or later, GNU sha256sum and diff. Keep assertions enabled.

~~~bash
bash research/finite511/verify.sh
~~~

This checks the 401-set calculation, the seven stages through 501 and the four directories above, including checksums and comparisons with the recorded outputs. Use `WORKERS=4` to change the default of eight worker processes. If the [501-set checks](../finite501/README.md#reproduce-the-calculation) have already passed, use `bash research/finite511/verify.sh --extension` for the four new directories only. Each directory retains the inputs needed for its own replay.

The replays check the numerical certificates. They assume the written reductions, the [fourteen-point theorem](../../entropy/finite/fourteen/README.md) and the entropy inequality cited in the [401-set proof](../finite401/README.md). The mathematical arguments and their implementation await independent review.

## Reduction to the final interval

Suppose there is a failure through 510. Choose a smallest one, then minimize the size of the ground. The [501-set proof and prerequisites](https://github.com/long-mathematics/frankl-union-closed-sets/tree/9e1a276f876c5bf62be0746a54cedaa12193889a/research/finite501) give the normalization, odd size $501\le m\le509$, no singleton or pair, five complete edges in each direction and at least 15 distinct nonzero incidence columns. By the separate [601-set result for at least 25 columns](columns/25/README.md), whose hypotheses do not require minimality, the number $n$ of columns is at most 24. That result uses the earlier 501-set proof. There is no use of the present bound in its derivation.

We give the changes to the 501-set argument. All entropy and divergence terms are in nats. The three comparison tables are identical to those in the cited commit. Their prefix inequalities concern distributions and distances on the active columns, independently of which decreasing tilt supplies the law.

## 1. Change the input law

Use $L=1.78,\ K=3.27$, $F(s)=\exp(-Ls-Ks^2)$ throughout, with the same simplex optimization on maximal columns as before. The optimality condition again gives equal tilted marginal $p$ on positive-weight columns, and marginal at most $p$ on all columns. Write $S$ for the score, $h=E_U F(S)$ for the uniform normalizer and $W$ for the tilted second moment. Then
$$
 H(X)=\log(mh)+Lp+KW,\qquad
 h\ge \exp(-(L+K)/2)>.070 .
$$
For the latter use $S^2\le S$, Jensen for the exponential and $E_U S\le1/2$. Decreasing $F$ gives $p\le1/2$ and $p^2\le W\le p$, justifying the initial box.

The logarithmic slope has magnitude at most $8.32$. The bounds $|F'|\le9$ and $|F''|\le80$ therefore still suffice for the price interpolation. Every exponent of $F$ on the two grids used here is exact at scale $10^{16}$. For a score increase by $t$, with the final score at most $1-b$, the mass ratio is at least
$$
 \exp(-(L+2K)t+Kt^2+2Ktb).
$$
We recompute the selection tests with $2K=6.54$ also in the last term. In the earlier high-coordinate estimate an upper bound $x\ge0$ on the starting score permits the weaker lower ratio $\exp[-t(L+7x+Kt)]$, since $7\ge2K$.

As in the [separated prefix calculation](../finite501/Frankl-separated-prefix.md), when $.370\le p\le.416$ and $p-W\ge.150$, one can retain an initial pair of entropy at least 1.029. Even using $\log 515<6.245$, at most 5.216 remains. This is below 5.220, 5.262 and 5.280, and $(5.216+4.5)/12<.832$. Outside that regime the earlier direct entropy checks use the new $L,K$. The empty-output correction uses $1/(501 h_-^2)$ as an upper bound for $1/(mh^2)$. Final charges use $M=509$.

## 2. Pay for the dimension with the additional witnesses

Take all $n$ distinct omission witnesses. Their total score deficit is at most one. In the notation of the [avoidance moment estimate](../finite501/stages/433/README.md), put $D=n-1$, $u=1-S$, $J_k=\binom k2$ and let $\beta\ge0$ be the price on $u^k$. For the two squares in that estimate use tangent parameters $ah$ and $(D/14)ch$. The resulting linear lower estimate for the output moment is
$$
 2h E_\nu\left[a u^k+\frac{J_k c}{14} S u^{k-1}\right]
 -h^2\left(a^2+\frac{D J_k c^2}{14^2}\right).
$$
The score-dependent part is common to every dimension. Its expansion in $u^k,u^{k-1}$ has nonnegative coefficients because $14a\ge J_k c$. Thus the same envelope works for all $15\le n\le24$.

Let $c_0,c_2$ be the computed upper allowances for an ordinary row and a marked row after the linear deficit price, respectively. Each extra witness saves $(c_0-c_2)/m$ in the final lower estimate. Each extra dimension costs $h^2 A$, where
$$
 A=\sum_k \beta_k J_k c_k^2/14^2
$$
with a separate summand for each power price. Relative to the 15-point computation the total adjustment is therefore bounded below by
$$
 9\min\left(0,\frac{c_0-c_2}{m_*}-h_+^2 A\right)
$$
where $m_*=509$ if $c_0\ge c_2$ and $501$ otherwise. This is the correction in check.py. It remains valid for rounded upper allowances because these same allowances are used throughout the row accounting. Complete-edge lower endpoints other than the designated omission witness cannot be any other omission witness, so the unused ordinary credits are still available. The initial simplex may have zero weights.

## 3. Extend the signed triangle comparison beyond its upper endpoint

Consider one of the 60 [Gram comparisons](../finite501/Frankl-gram-triangles.md), using the [signed triangle notation](../finite501/Frankl-signed-triangle.md). Put $r=p-W=E d$, $M_g=E[d(d-C)_+]$, $N_g=E[d(C-d)_+]$, $k_0=2+\tau r_1$, and $x=(G_*+a(p))/B\ge0$ for the chosen maximum prefix gain. Retain $r\ge r_0$ and the original interval for $p$. The verified pointwise three-bit inequality uses the constant $r_1$ in its coefficients. It was checked over all admissible three-bit laws. The covariance comparison only needs $r\ge r_0$. In the averaging step keep the actual mean $r$ in the term $\tau d x^2$. The same substitution, Gram positivity and Jensen argument give
$$
 2M_g^2\le(2-\tau r_1)xM_g+\tau r x^2+k_0xN_g.
$$
In particular for any $R\ge r_1$ and $r\le R$,
$$
 (M_g-x)(2M_g+\tau r_1 x)\le k_0 xN_g+\tau(R-r_1)x^2 .
$$
If $M_g\le x$ the conclusion below is immediate. Otherwise $2M_g+\tau r_1 x\ge k_0 x$. For $x=0$ the inequality already forces $M_g=0$. Hence
$$
 E d^2-Cr=M_g-N_g\le\frac{2+\tau R}{2+\tau r_1}x .
$$
It suffices to replace $B$ by any positive $B'\le B(2+\tau r_1)/(2+\tau R)$, leaving $C$ and $a(p)$ unchanged. Negative left-hand sides are harmless. The verifier rounds $B'$ down to a thousandth. Only the new price comparison uses $B'$. The original three-bit check and its substitution use $B$. The separated prefix choice also survives because it applies before averaging.

## 4. Replay

The tree covers the whole interval 501–509 together. There are 1,090 tested parameter boxes and 49 further boxes empty by the moment constraints. Six extended comparisons are used on ten boxes. All other reductions, including the last-direction feedback calculation, are those of the 501-set proof with the substitutions above. This excludes a minimum through 510. The [trimming argument](../finite501/stages/425/README.md) also gives a third largest degree at least 255 among distinct nonzero columns of any strict failure.

The final directory alone checks the SHA-256 digests of the three earlier comparison tables, regenerates the extended rates and checks the new tree. The small-support power comparisons are supplementary tests. To check just this step from `research/finite511`, run

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py 5 | diff -u replay.txt -
~~~

The replay requires only the standard library. SciPy and HiGHS were used for discovery. The analysis, implementation and prerequisite calculations still require independent review.
