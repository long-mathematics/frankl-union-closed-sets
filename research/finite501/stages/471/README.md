# A signed triangle comparison and a proposed 471-set bound

[501-set proof and replay guide](../../README.md) · [Stage log](replay.txt)

Computer-assisted research draft for independent review, 13 December 2026

**Claim.** Any union-closed family of distinct finite sets with nonempty union, all of whose element frequencies are strictly below one half, has at least **471 members**. This count includes the empty set when present.

Start with the [461-set calculation](../461/README.md), including its analytic and computational prerequisites. Among failures with at most 470 members minimize size, then ground size. As before, normalize to include the empty set. Deleting a minimal member at even size preserves failure, so the size $m$ is odd and $461\le m\le469$. By the fourteen-point theorem and the second tree of the [425-set calculation](../425/README.md), the ground size lies between fifteen and nineteen inclusive. Keep fifteen omission witnesses and five complete edges per direction.

We use the tilt and entropy argument of the [451-set calculation](../451/README.md), with the changes below.

## 1. A sharper sufficient condition for the triangle comparison

Use the definitions of $p,r,B,C,g_d,L_d,R_d,x$ in §1 of the 461-set calculation. In particular $g_d=d(d-C)_+$, $r=E d$ for the random column distance $d$, and $x$ is the gain on the three columns plus the interpolated price $a(p)$, divided by $B$. Put $n_d=d(C-d)_+$ and $K_*=2+\tau r_1$. In the weighted comparison it suffices to show
$$
 \sum_{\rm cyc}\left[
 g_d(g_e+g_f)-R_d(x)
 +\frac{[g_d(g_d+\epsilon)-R_d(x)]_+}{L_d-d}(e+f-L_d)
 \right]\le K_*x\sum_{\rm cyc}n_d.
$$
Indeed the right side is nondecreasing and the left side nonincreasing in $x\ge0$. Use the maximum prefix value $x_*$ in place of $x$, then take expectations over three independent indices. With $M=E g_d$ and $N=E n_d$, the covariance bound and Jensen step of the 461-set calculation now give
$$
 (M-x_*)(2M+\tau r_1 x_*)\le K_*x_*N.
$$
If $M>x_*+N$, the left side is strictly larger than the right, even when $x_*=0$. Consequently $E d^2-Cr=M-N\le x_*$, as required. See also the [separate note](../../Frankl-signed-triangle.md).

Each of the 64 weighted comparisons beyond the original 401-set data is rechecked using this sufficient condition and the encoding of the 461-set proof. To bound $n_d$ below on an interval, take the lesser endpoint value, using concavity of $d(C-d)$ before taking the positive part. Multiply the resulting sum by $K_*$ and the nonnegative lower bound on $x$, rounding down. In weighted.py this produces pay at scale $10^{32}$, so the second test at scale $10^{48}$ uses pay times $10^{16}$. The direct convolution diagnostic checks the same inequality independently on sampled laws.

The parameter bounds now permit $p_+\le.446$ and $r_1\le.245$. The needed conditions $p_+<2r_0$, $V>r_0$, $\tau r_1<2$ and $L_d>d$ are checked separately. The domain of the initial entropy calculation need not coincide with the more restricted range of the final-bit tests.

## 2. Keeping a separated pair

When $.370\le p\le.416$ and $p-W\ge.150$, the [prefix argument](../../Frankl-separated-prefix.md) allows the maximizing prefix to be chosen among lists containing a pair at distance at least .150. Here $W$ is the second score moment. In the signed test a sampled triple with no edge longer than $C$ has nonpositive left side and nonnegative right side even after substituting the restricted maximum. Otherwise it qualifies, since $C\ge.150$. Therefore the averaging step still uses all triples.

The input entropy on this prefix exceeds 1.029 nats, by the four vertex checks in prefix.py. As $H(X)\le\log499<6.213$, at most 5.184 nats remain. This suffices for the 5.220, 5.262 and 5.280 budgets of the earlier final-bit tests. When separation is unavailable, the previous entropy limits still apply to the two- and three-bit tests. All marginal and gain limits of those tests remain in force.

For the one-bit test require separation or $p\ge.395$, always with $.370\le p\le.416$. In the latter case the first active bit alone gives entropy at least $H_2(.395)>.670$. The average of fully conditioned input entropy plus 4.5 times weight over twelve remaining coordinates is at most
$$
 (6.151-.670+4.5)/12<.832
$$
since $\log469<6.151$. This also holds with separation. Use the 461-set one-bit selection with this same upper bound.

## 3. Size interval and verification

Use dimension bound 19, hence denominator 18 in the [power moment inequality](../433/README.md). Use $1/(461 h_-^2)$ as upper bound on $1/(mh^2)$ in the empty output correction and 469 as the upper size in the final credits. Minimize the remaining size term over the real interval $[461,469]$ as before. The tree has 3,297 tested leaves, including 1,752 on the half grid, plus 100 empty boxes. Of the tested leaves, 1,332 use weighted comparisons beyond the original 401-set data. The calculation is independent of the newer [fixed-entropy gain](../../Frankl-fixed-entropy.md).

From this directory, run the following with Bash and Python 3.10 or later. Leave assertions enabled.

~~~sh
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py 12 | diff -u replay.txt -
~~~

The [reference log](replay.txt) records the integer tests. The replay requires only the Python standard library. Numerical search used SciPy and HiGHS. Independent review of the proof and the translation to the integer checks is still needed.
