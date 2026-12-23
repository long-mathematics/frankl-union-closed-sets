# Tests for the fifteen-point model

23 December 2026. Research notes, pending independent review.

## Limit of random sections

Write p_i for the unweighted marginal on m distinct rows and choose k points S. Every exact trace fibre is union-closed after erasing S. Reimer gives the conditional entropy in bits H(X | X_S) at most twice the sum of marginals off S. Averaging this inequality over random S just gives the same bound with each marginal multiplied by its probability of being outside S. Using only k bits as an upper bound on the trace entropy and p_i < 1/2 gives log2 m < 15 for k < 15.

The [weighted version](https://github.com/long-mathematics/frankl-union-closed-sets/tree/c5f8c76dec11af78152b6fde354de157aa490a17/tensor/decision-trees/moments) on each fibre with 0 < z < 1 gives the sum over rows of z to the power of their size off S at most L^(1-a) m^a. Here a = log2(1+z) and L counts occupied traces. This follows by concavity applied to the fibre sizes. Jensen gives a lower bound m times z to the power of the sum of marginals off S. With L at most 2^k, the resulting upper bound on log2 m is k + (15-k)(-log2 z)/(2(1-a)). This exceeds 15 by the strict arithmetic-geometric mean inequality. A useful improvement needs more trace data or a different weighting. See also the [anchor inequality](https://github.com/long-mathematics/frankl-union-closed-sets/blob/c5f8c76dec11af78152b6fde354de157aa490a17/research/full-conjecture/conditioned-counts.md).

## Parity supplies signed pair witnesses

In an odd strict failure m = 2D+1 on fifteen points in the normalization of the 521 proof, both sections obtained by conditioning on column j and erasing it have nonempty union. There are no singletons and more than half the rows omit j. On each section the fourteen-point theorem supplies an abundant i different from j. The same conclusion holds in a size minimum on any ground by size minimality. In particular if d_j is odd some i has joint degree d_ij at least (d_j+1)/2. If d_j is even some i has d_i-d_ij at least (m-d_j+1)/2.

More generally put r equal to the odd section size and u=m-r. A witness for the odd section occurs at most (u-2)/2 times in the even section. Its absolute covariance with j is at least ru/m^2 times (1/(2r)+1/u), or (m+r)/(2m^2). The sign is positive for odd d_j and negative for even d_j. The even section also supplies a different witness of opposite sign, with covariance magnitude at least u/(2m^2). For the even-section witness this follows from probability at least one half there and at most (r-1)/(2r) in the odd section. Thus each vertex has both colours and the two incident absolute values sum to at least 1/m. Summing over vertices, each pair counted at most twice, gives a total absolute off-diagonal covariance over unordered pairs at least n/(2m). The signed bounds are small near half. Whether they improve the symmetrized moment model is open.

## Selecting free sets

For the application to the [five-coordinate calculation](README.md), the bare statement that every eight of twelve points contain a free five permits the weight bound 5/9 and no smaller constant. Give nine points weight 1/9 and three weight zero. Declare the five-sets inside the nine to be the free ones. Every eight contain such a five. This is an abstract covering example only. The entropy proof instead uses the improved weight bound on every shorter suffix, keeping all five positions in the same cumulative estimate.

## Four-sets inside a marked set

[Liu, Section 6 and Appendix D](https://hexagonmath.org/pdf/2612.04284v2#page=20) reports that FC(4,9) equals 16. Taking the classification as an external input, let c(r) bound the number of four-sets inside any r points of a strict failure. Then c(9) = 15 is admissible. Every four-set survives r-4 single-point deletions, so c(r) = floor(r c(r-1)/(r-4)) is admissible from r = 10 onwards. Starting with the earlier eight-point cap 11 alone gives 19, 31, 48, 72, 104, 145, 197 from 9 to 15. Using Liu gives 15, 25, 39, 58, 83, 116, 158. The local counts can matter even with much stronger bounds on the global four-set count.

For a missing r-set, the union of its contained members is proper. Thus the four-set count there is at most c(r-1), improving the unconditional estimate. These bounds can be multiplied by nonnegative membership indicators and averaged over the marked set. None of the counts here enters the 551-member proof.
