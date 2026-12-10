# Transferring the entropy certificate to another input law

[Full argument, Chapters 9–11](../frankl_entropy_extensions.pdf) · [Input laws](transfer.md) · [Changing the cap](boost2.md) · [Cartesian powers and collisions](clusters.md)

The following are research deductions using the componentwise estimates in [Asaka Astronage, *A strict 38.50905% frequency bound for union-closed families*, v1](https://hexagonmath.org/pdf/2612.00374v1). The published uniform-frequency statement alone would not imply this calculation. The change of law in Chapter 9 and the repricing in Chapter 10 require independent review. The generator results and the [finite counterexample bounds](../finite/README.md) are independent of this input.

Yang and Zhang report $p>0.38880$ for every finite union-closed family with nonempty union. That estimate exceeds the constant $Q$ below. The transfer also gives size-dependent and residual-family inequalities, which use the componentwise input. [Yang and Zhang, 10 December 2026](https://hexagonmath.org/2612.01098v1)

## Conclusions under the stated inputs

Let $m$ count distinct sets, $n$ count distinct nonzero columns and $p$ be the largest frequency fraction. The stronger rounded coefficient in Chapter 10 is

$$
Q=\frac{76115452359238129}{197655465900000000}>0.3850915633.
$$

- Every finite union-closed family with nonempty union has $p>Q$. For $H=\ln m\ge90$, the bound is $p>Q+0.075(\ln H)/H$.
- In a counterexample, remove the full union and the largest member avoiding each element after separating the columns. The same correction holds for the largest remaining frequency at $H=\ln(m-n-1)\ge90$.
- Combining this with [the residual bound for smaller sizes](../deletion/README.md) gives $m>(1+1/(1-2Q))n+1>5.351290596n+1$.

The proof uses a price-weighted inequality involving entropy, divergence from the uniform law and the entropy deficit of the union of independent samples. Chapter 11 also retains a spectral coupling term. The cluster calculation illustrates how a logarithmic correction arises from a transfer inequality. It uses the conservative coefficient 900. The larger admissible coefficient 950 already gives a higher constant baseline. The explicit finite correction above comes from the test function in Chapters 9–10.

## Reproduction

The additional checks use the unmodified [compressed price file](https://raw.githubusercontent.com/Asaka-Astronage/frankl-3850905/67375c795007517d947ea4bf97e092bfc8dc4fb9/certificate/clock0905.json.gz) from [revision 67375c79](https://github.com/Asaka-Astronage/frankl-3850905/tree/67375c795007517d947ea4bf97e092bfc8dc4fb9). Both price verifiers check the SHA-256 digest of the decompressed JSON before use. From the repository root, supply the local path as the only argument.

```bash
bash entropy/transfer/check.sh /path/to/clock0905.json.gz
```

Without an argument the script skips the external price inventory and the modified envelopes. It still checks the first transfer's scalar comparisons and both cluster calculations.

| Verification | Archived output |
| --- | --- |
| [Price totals and scalar inequalities](verify_prices.py) | [Totals](verify_prices.txt) |
| [Stage envelopes, low-group constants and transfer floors](verify_boost2.py) | [Bounds](verify_boost2.txt) |
| [Six clusters](verify_clusters.py) | [Maximum](verify_clusters.txt) |
| [Eight clusters](verify_eight.py) | [Maximum](verify_eight.txt) |

The checks do not replay the external Lean proofs or establish the original kernel, interpolation or column comparisons. No claim of formal verification is made for the transfer.
