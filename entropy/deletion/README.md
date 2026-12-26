# Entropy and coordinate deletion

[Omission labels](omission/) · [All sizes](all-sizes/) · [Underlying paper](frankl_general.pdf) · [Markdown source](frankl_general.md) · [Extensions, Chapters 5–8](../frankl_entropy_extensions.pdf) · [Run the checks](check.sh)

Let $m$ be the family size and $n$ the number of distinct nonzero incidence columns. Delete the full union and the $n$ maximal avoiding sets from a separating counterexample, and write $N=m-n-1$. The residual family need not be union-closed. Entropy bounds for the unions of residual inputs use the original family as the output space.

## Results and their scope

- **Frequency.** [The overlap test](quadratic.md) combines a two-column entropy gain with an upper bound on the second moment of a weighted intersection. It gives $`p_*>0.405`$ through $`e^{75}`$ members and $`p_*>0.4001`$ through $e^{105}$. The [weighted-pairs paper](../README.md) has a stronger bound for some smaller ranges.
- **Finite residual range.** Sections 1–2 and Appendices A–B of the underlying paper give $m>6n+1$ for $N\le e^{90}$. The overlap test raises the cutoff to $e^{105}$. Section 6 of the [weighted-pairs paper](../frankl_entropy.pdf) covers $9\le\ln N\le106$, so the combined range is $N\le e^{106}$. The small cases use the twelve-element theorem and Hu’s bound through 50 members.
- **Smallest counterexample.** Section 3 proves that, after minimizing first $m$ then $n$, every direction has at least five pairs differing in that coordinate alone and two of these pairs survive the deletion. These are the hypotheses used in the [finite profiles](../finite/README.md).
- **Conditional asymptotics.** The [directional proof](edge_entropy.md) strengthens the earlier asymptotic comparison under explicit edge assumptions. The table concerns sequences of separating counterexamples with $n\to\infty$, with the indicated number of pairs in **every** direction. Zero means no residual requirement. There is no effective cutoff.

| Full pairs | Residual pairs | $\liminf m/n$ exceeds |
| ---: | ---: | ---: |
| 5 | 2 | 12.295 |
| 5 | 0 | 11.850 |
| 4 | 0 | 10.283 |
| 3 | 0 | 8.377 |
| 2 | 0 | 6.981 |

## Reproduction

Run `bash entropy/deletion/check.sh` from the repository root. The script uses standard Python 3.10 or later, and compiles the small residual search with C++17, signed 128-bit support and the undefined-behavior sanitizer.

| Result | Programs |
| --- | --- |
| Original frequency and residual intervals | [Main comparison](verify_frequency.py) · [Short range](short.py) · [Small integer cases](tiny.cpp) |
| Earlier directional comparison | [Polynomial signs](verify_polynomials.py) · [Scalar estimate](verify_scalar.py) |
| Quadratic test | [Interval verifier](verify_quadratic.py) · [Output](verify_quadratic.txt) |
| Directional extension | [Kernel](verify_kernel.py) · [Ratio calculation](verify_linear.py) · [Output](verify_linear.txt) |

The general [transfer calculation](../transfer/README.md) uses additional external estimates. The results listed here are independent of that calculation.
