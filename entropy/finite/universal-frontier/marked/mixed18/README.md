# Eighteen points, 139 members and no triple

For a normalized smallest counterexample on 18 points with 139 members and no three-element member, **all 20 star partitions surviving the orbit LP have a numerical infeasibility verdict**. The marked-count tree first reduced the 381 partitions to 118. The fixed-order LP with marked incidences, closure and degree constraints reduced those to 20. The final test used all ten harmonic Gram blocks with both residual and marked rank vectors, together with the rank-dependent Shannon inequality. The zero-triple hypothesis allows minimum nonempty size four or higher. [Tree](../tree.md) · [Orbit tests](../../size139/README.md) · [Mixed Gram model](../mixed_cones.py)

| Solver outcomes on identical CBF input | Number of partitions | Indices where only one solver gives a verdict |
| --- | ---: | --- |
| MOSEK primal infeasibility certificate and COPT infeasible | 13 | |
| MOSEK primal infeasibility certificate and COPT numerical stop | 4 | 362, 370, 375, 376 |
| MOSEK unknown and COPT infeasible | 3 | 334, 361, 367 |

MOSEK 12.0.1 and COPT 8.0.7 ran serially with one solver thread on logical CPU 1 and a 12-second limit per solve. Their optimization times across the 20 initial cases were 20.205 and 12.469 seconds respectively, excluding model construction and input reads. The highest harmonic block has dimension one. The exporter encoded it as a nonnegative scalar to allow both solvers to read the same CBF bytes. The recorded SHA-256 digests agree for each pair. Further runs on the seven single-solver cases used alternate MOSEK solve forms or COPT barrier, dualization, scaling and presolve settings, with eight-second limits. Those retries remained inconclusive. These are floating-point solver results. Exact integer or rational infeasibility certificates for these 20 inputs remain outstanding. [Paired records and retry settings](runs.json.gz)

Run the inventory check with the Python standard library. The example reproduces index 334, the first of the 20 surviving orders. The export and MOSEK solve use the MOSEK Python environment, and the COPT solve uses its own Python environment. The other partitions can be read from the paired records.

~~~sh
python3 -B check.py
taskset -c 1 python -B ../mixed_cones.py case334.cbf 18 139 0 \
    4 3 2 1 1 1 1 1 1 1 1 1 --scalar-psd
taskset -c 1 python -B ../../../fifteen/solver/conic_solve.py mosek case334.cbf --seconds 12
taskset -c 1 python -B ../../../fifteen/solver/conic_solve.py copt case334.cbf --seconds 12
~~~
