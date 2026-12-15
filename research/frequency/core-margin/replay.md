# Checking the frequency correction

[Proof](README.md) · [Projection consequences](projections.md)

The reference is [Shao and Zhou, v1](https://aixiv.online/html/2612.04396v1). We used the [upstream certificate at commit 89ce975](https://github.com/Puniru01/frankl-4042/blob/89ce975f63f5c2d6680535bca9ca1281b4c7088a/certificate.zip), SHA-256

~~~text
d63b7a6ecab39c20d0a2e7b691bac3b1b0ffc04c6edf47bb51590fe44dc2116c
~~~

The archive contains third-party Python and C++ code. Review it before running it in an isolated checkout. Use Python 3.10 or later with assertions enabled, a C++17 compiler with 128-bit integers and UBSan, and a temporary directory allowing execution. Run from this directory, setting the archive path to the local copy.

~~~sh
set -eu
archive=/absolute/path/to/certificate.zip
tmp=$(mktemp -d)
echo "d63b7a6ecab39c20d0a2e7b691bac3b1b0ffc04c6edf47bb51590fe44dc2116c  $archive" | sha256sum -c -
python3 -IB check.py > "$tmp/scalar"
diff -u checked.txt "$tmp/scalar"
python3 -IBS margins.py "$archive" > "$tmp/rates"
diff -u margins.txt "$tmp/rates"
unzip -q "$archive" -d "$tmp"
(cd "$tmp/certificate" && python3 -BS verify.py) > "$tmp/upstream"
grep '^group' "$tmp/upstream" > "$tmp/pairs"
diff -u pairs.txt "$tmp/pairs"
tail -1 "$tmp/upstream"
~~~

The last command should print the original fraction. The upstream final arithmetic uses the original common rate. Our change is in how the certified local estimates are combined.

* [margins.py](margins.py) verifies the archive hash before extracting and importing its checkers. It calls the upstream tail comparison, recording the exact gap returned by both types of moment check. For the region below all table bands we repeat the small-end inequalities at the larger local reserve. The script then checks the core, observing the rates after the strip mixing. It requires the stated floors for all eight tables. See [rates and moment checks](margins.txt).
* The [pair counts](pairs.txt) come from the upstream C++ comparisons on 46 groups. They cover 46,841,663 unordered template pairs. In our run we invoked the upstream tail and core routines separately, then used the upstream grouping and pair routines with the UBSan build. The additional margin checks repeat the Python comparisons. These runs use the same upstream implementation.
* [check.py](check.py) uses the [order-mixture scalar routines](../../../tensor/amplification/descent/orders/check.py). It verifies the product bounds by adaptive chord subdivision, the rational transfer constants and the projection consequences. The first and second lines of [the output](checked.txt) use omission mean .5958. The third uses the lower bound 2/3 on the omission mean. The Reimer application also uses the [stability checks](../../../tensor/decision-trees/stability/checked.txt).

These computations check inequalities and arithmetic. The passage from the entropy identities to the checked expressions, the label extension and the projection argument remain mathematical proof obligations for reviewers.
