# Small members of union-closed families on fifteen points

The [feedback research note](../../../research/feedback/frankl_feedback.pdf) strengthens the bounds to **$K_5\ge27$ and $K_6\ge39$** for every separating fifteen-point counterexample. With the fourteen-point theorem they become **$K_5\ge33$ and $K_6\ge59$**. Principal-filter inequalities lift into the existing incidence variables, and 62 exact rational certificates cover every family size. [Proof, hypotheses and replay](../../../research/feedback/ranks/README.md)

## Small-members preprint

The manuscript proves lower bounds on the number of small members of every separating fifteen-point counterexample. Write $K_b$ for the number of members of sizes three through $b$, measured after identifying duplicate incidence columns. [Paper](small-members.pdf) · [pdfLaTeX source](small-members.tex) · [Proof and reference audit](publication-audit.md)

| Hypothesis | $K_5$ | $K_6$ |
|---|---:|---:|
| Separation on fifteen points | 21 | 31 |
| Also assuming Frankl’s conjecture through fourteen points | 30 | 55 |

The two through-five bounds have twelve interval certificates each. The new unconditional through-six bound uses seventeen certificates, the unconditional through-five result and Pulaj’s theorem on triples. The conditional through-six bound has eleven certificates and additionally uses the earlier exact fifteen-point size bound of 143 and pairwise disjointness of triples through size 230. All four bounds are checked by rational arithmetic. [Unconditional six-rank checker](small_members.py) · [Multipliers](separating-six.json.gz) · [Output](separating-six.txt) · [Conditional six-rank checker and proof](../fifteen/ranks-through-six/README.md)

From this directory, run the following to check all four interval tables, including the local trace enumeration. Use Python 3.10 or later with assertions enabled and a C++17 compiler.

```sh
python3 -B interval.py
python3 -B small_members.py
python3 -B ../fifteen/ranks-through-six/check.py
```

To build the paper, run `pdflatex small-members.tex` twice. The technical manuscript below supplies the earlier fixed-size results and their dependencies.

## Archived rank and entropy manuscript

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

The first subsequent extension raises the member bounds in the table to **137, 139 and 147** respectively. On fifteen points it also gives **55** members of sizes 3 through 6. The table records the results in the archived manuscript. Later member-count results are tracked in the [finite results index](../README.md). [Fixed-size certificates](../rank-extension/README.md) · [Interval extension](../fifteen/ranks-through-six/README.md)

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

## Typesetting the archived manuscript

XeLaTeX with P052, Lato and Latin Modern Math builds the paper. Adding running heads and folios uses ReportLab and pypdf.

```sh
xelatex -halt-on-error rank.tex
python3 layout.py rank.pdf frankl_rank_entropy.pdf
```
