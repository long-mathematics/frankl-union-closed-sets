# Replaying the numerical conic model

Install the packages in `requirements-diagnostics.txt` in a separate Python environment. From this directory, run:

~~~sh
for n in 16 17 18 19 20 21; do
    python3 -B experiment.py "$n" --exact --gap 2 --empty-weight 1
done
~~~

These six numerical runs gave status Solved, with the following normalized primal residuals:

| n | Primal residual |
| ---: | ---: |
| 16 | 2.15471851579085e-11 |
| 17 | 7.539920883908214e-11 |
| 18 | 1.2961133475595934e-10 |
| 19 | 1.7651203768001438e-11 |
| 20 | 1.1411202248418463e-10 |
| 21 | 1.2435219324938747e-11 |

The source uses the existing cap model in the parent directory instead of vendoring the upstream modules. Its parameter range is restricted to the six relevant grounds. The `--save` option writes the solver vector and summary to a specified file. This is a relaxation diagnostic only; a numerical solution is not a union-closed family, and no numerical infeasibility result is an exact certificate.
