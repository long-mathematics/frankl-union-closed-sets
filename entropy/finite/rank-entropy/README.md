# Rank counts and entropy in union-closed families

[Read the proof](frankl_rank_entropy.pdf) · [Typesetting source](rank.tex) · [Run all checks](replay.py) · [Nonuniform rank weights](tilt.md)

Let $m$ count all distinct members, including the empty set if present. Let $n$ count distinct nonzero incidence columns after identifying points that always occur together. Member sizes in the reduced family are counted after those identifications. Let $K$ count members of sizes three, four and five together.

## Results

For a **separating** counterexample on fifteen points, $K\ge 21$. This proof uses no smaller-ground-set computation. In particular a separating fifteen-point family with every nonempty member of size at least six satisfies Frankl's conjecture.

The following conclusions use Frankl’s conjecture through fourteen points. This is Theorem 2.7.1 in Koňařík’s thesis. A separate replay of the public Asaka-Astronage proof checks its thirteen- and fourteen-point certificates. [Thesis](https://hdl.handle.net/11025/57294) · [Workstation replay and assumptions](../fourteen/README.md)

| Scope | Necessary conditions for a counterexample |
|---|---|
| Any number of points | $m\ge135$ |
| $n\le16$ | $m\ge137$ |
| $n=15$ | $m\ge143$ and $K\ge30$ |

The subsequent extension raises the member bounds in the table to **137, 139 and 147** respectively. On fifteen points it also gives **55** members of sizes 3 through 6. The table records the results in the archived manuscript. [Fixed-size certificates](../rank-extension/README.md) · [Interval extension](../fifteen/ranks-through-six/README.md)

It remains open in this analysis whether $n\ge16$. In particular, counterexamples with smallest nonempty member of size three, four or five have not been excluded on fifteen points. The statement that a counterexample must have more than fifteen distinct points is different from any bound on $m$.

The proofs use [Chase and Lovett, Corollary 3.2](https://arxiv.org/abs/2211.11689) and the arguments linked in [the prefix verification guide](large/replay.md). The finite checks here include the smaller sizes and do not require a previously reported lower bound on $m$.

For comparison, Yancheng Jason Peng reports a certificate-based proof for all families with at most 62 members. Asaka-Astronage reports a separate verification through 68 members, using the thirteen-element result. These bounds count family members, including the empty set if present, and apply to families with nonempty union of any size. [Peng](https://doi.org/10.5281/zenodo.24386036) · [Asaka-Astronage](https://github.com/Asaka-Astronage/frankl-union-closed/blob/f6c5304624a72fa9197aeb635c99405a8d496ed9/README.md)

## Reproduction

Use Python 3.10 or later in normal mode and a C++17 compiler called `g++` supporting signed 128-bit integers and GCC bit operations. The verifier uses only the Python standard library. It builds temporary executables and runs entirely offline.

```sh
python3 replay.py
```

The last line should read `All checks passed.` The certificates were found by numerical linear optimization. Verification treats their entries solely as candidate integer data, with rigorous enclosures for the logarithms. These are computer-assisted mathematical arguments. Verification checks the inequalities and finite searches, while their derivations appear in the paper and accompanying notes.

| Component | Role |
|---|---|
| [verify.py](verify.py), [dual](dual), [output](fixed.txt) | Direct small-size entropy comparison, local enumerations and all 189 fixed-size certificates on 15–18 points. A final integer in a filename after the first two numbers denotes the number of triples in that case. |
| [profiles.cpp](profiles.cpp), h3 through h6 | Enumerate rank profiles of trace families containing their top. Check each proposed inequality on every profile. No assumption about completeness of the inequality lists is needed. |
| [Overlap lemma](overlap/overlap.md) and [checker](overlap/check_overlap.cpp) | Intersecting triples at small $m$. The computation examines 810,370 labeled fibers. A [separate argument](../fourteen/context/frankl_restrictions.md) strengthens the lower bounds on $m$ by parity. |
| [interval.py](interval.py), [intervals](intervals), [output](intervals.txt) | Verify the two lists of twelve interval certificates, covering all residual sizes from 1 through 32,768. The uncompressed proof is independent of the fourteen-point theorem and of the overlap lemma. |
| [Larger ground sets](large/replay.md) | Rebuild and rerun the prefix search for $19\le n\le67$, odd $51\le m\le133$. The source and invocation are pinned in the audit. |
| [Nonuniform sampling](tilt.md) | An additional entropy inequality for arbitrary positive weights by rank. The main results only use uniform residual sampling. |

To check just the all-sizes small-member calculation, run `python3 interval.py`. For the fixed-size calculations run `python3 verify.py` followed by `python3 large/audit135.py --replay`. The full driver compares the outputs with the archived results as well.

## Typesetting

XeLaTeX with P052, Lato and Latin Modern Math builds the paper. Adding running heads and folios uses ReportLab and pypdf.

```sh
xelatex -halt-on-error rank.tex
python3 layout.py rank.pdf frankl_rank_entropy.pdf
```
