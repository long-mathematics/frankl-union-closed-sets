# Triple-free orders at 145 members

All 145-, 147- and 149-member cases containing at least one triple are excluded for a normalized smallest counterexample on every relevant ground. A smallest counterexample below 151 would therefore have **no three-element member** after normalization. [One-triple certificates](../../sixteen151/structure/disjoint-stars/README.md) · [Multiple-triple certificates](../../universal143/interval-multiple/README.md)

At 145 members the prefix bound gives at most twenty points. The sixteen-point result gives at least seventeen. The table starts with normalized partitions, whose largest part is at most $n-3$, and removes a further 41 orders per ground with an impossible omission on at most seven points. In a triple-free family it could contain at most 65 of the required 73 members omitting the point.

| Ground size | Eligible orders | Excluded by integer packing | Additional orders excluded numerically | Orders left by these checks |
| ---: | ---: | ---: | ---: | ---: |
| 17 | 252 | 130 | 22 | 100 |
| 18 | 340 | 167 | 18 | 155 |
| 19 | 445 | 257 | 21 | 167 |
| 20 | 582 | 321 | 261 | 0 |

On 17 and 19 points the additional exclusions come from the full conditional marked Gram model on groups of orders. On 18 points the antichain order closes after splitting the four-set count. On 20 points 20 grouped and two fixed-order cone inputs cover the entire remainder. A surviving order still needs a realizability argument or an explicit family. [17- and 19-point records](runs.json.gz) · [18-point partial proof](../next18/README.md) · [Complete 20-point proof](../next20/README.md)

Run `python3 -B check.py` here to verify the 17- and 19-point inventories, or `python -B check.py --rebuild` with MOSEK Fusion to regenerate the numerical inputs. [Checker](check.py)
