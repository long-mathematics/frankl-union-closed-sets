# Exact refinements of regular linear generator bounds

Research notes, 11 December 2026, extending [Two entropy laws for distinct unions](../README.md). The mathematical arguments and software were prepared with AI assistance for independent review.

The systems are finite and nonempty, with common generator size $k$, common positive point degree $d$, and pairwise generator intersections of size at most one. Count every distinct union once, including the empty union; the mean point frequency averages over the union of the generators.

| Generator size $k$ | Common degree $d$ | Lower bound on mean frequency |
| ---: | --- | ---: |
| 9 | 1 | $1/2$ (equality) |
| 9 | 2–31 | $0.5034$ |
| 9 | 32 and above | $1/2$ |
| 10 | 12–27 | $0.500835$ |
| 11 | 12–17 | $0.500835$ |

Together with the earlier theorem, this proves a mean of at least half when $k\le9$ or $d\le11$, and in the additional displayed ranges and earlier isolated cases. The results concern the family of distinct unions, not Frankl-completeness in all extensions.

Read [nine.md](nine.md) first for the incidence and fiber count and all positive degrees at size nine. [triangle.md](triangle.md) adds a three-generator correction, with a separate inequality for arbitrary pairwise overlaps. The finite-range arguments use explicit integer coefficient arrays, not floating-point optimization.

## Reproduction

Run the two scripts from this directory using Python 3.10 or later, with assertions enabled. No third-party packages are needed.

```sh
python3 -B verify_nine.py
python3 -B verify_triangle.py
```

The [nine-element checker](verify_nine.py) verifies 5,950 point cases and 56,130 fiber cases plus the large-degree capacity inequality. The [triangle checker](verify_triangle.py) verifies 4,450 point cases and 640,680 fiber cases. Their combined [recorded output](replay.txt) is also checked by the repository's [generator replay](../../check.sh). The checks verify the arithmetic certificates, not a formalization of the mathematical reductions.
