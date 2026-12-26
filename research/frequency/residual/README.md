# Sharp entropy bounds for union-closed families at small frequencies

Christopher D. Long, 26 December 2026. [Draft PDF](main.pdf) · [LaTeX](main.tex) · [Source bundle](source.zip) · [Research log](../../ongoing.md)

**Research draft for independent review.** This answers the small-frequency limit question in [Ganz, §9](https://hexagonmath.org/pdf/2612.07043v1#page=12) and establishes his proposed formula on an interval. The full conjecture remains open.

Let $h$ be binary entropy in nats. For a probability law $P$ on a finite union-closed family $F$ of at least two rows with each point present with probability at most $u$, let $E(u)$ be the supremum of $H(P)/\ln |F|$ over such pairs. Zero-probability rows count. Let $U$ be the unique solution in $(0,1/2)$ of $10h(U)=\ln(1/U)$, so $0.07310<U<0.07311$. The draft proves

$$
 E(u)=\frac{h(u)}{\ln 2}\qquad
 \left(0<u\le U \quad\text{or}\quad u=1-2^{-1/k},\ k=2,3,\ldots\right).
$$

* Equality requires a power set with independent bits of bias $u$ after deleting unused points and merging identical incidence columns.
* The limit of $E(u)/(u\ln(1/u))$ at zero is $1/\ln 2$. Only independent unions are needed for this limit and for the discrete caps.
* For the minimum fraction of entropy left in a uniform family of size $m$ after revealing every point of frequency at most $u$, one has $R_m(u)>1-h(u)/\ln 2$ for each finite $m$. Equality holds in the limit by [Ganz, Theorem 1.1](https://hexagonmath.org/pdf/2612.07043v1#page=2).

## Method and its limitation

Use $k$ copies of the row with $(1-u)^k$ just below one half. Take the first $k-2$ copies independently and couple the last two, bit by bit, to bring the probability of omission as close to one half as possible after the fixed-entropy comparison. A tangent inequality handles arbitrary dependence between their forecasts. The finite checks concern scalar variables. They are independent of the ground set and family size. Taking independent unions first reduces the continuum of small caps to the cases $10\le k\le20$.

The obstruction in §6 comes from allowing independent forecasts, each occasionally zero. A local estimate using only the entropy conditional on all individual pasts would require $k h(u)\le\ln(1/u)$. This explains the endpoint for ten inputs. It leaves the formula at larger caps and the unrestricted frequency bound undecided.

The [earlier elementary proof](elementary.md) covers $0<u\le1/400$ by a direct variance estimate without the interval calculation.

## Verification

The standard-library [rational certificate](band.py) and its [output](band.txt) cover the inequalities in §5. The [second implementation](audit.py) and its [output](audit.txt) use 128-bit SageMath real intervals and direct differentiation with a different subdivision. The Sage check uses exact power nodes enclosed by intervals and a slightly wider lower endpoint for $k=10$. Both implementations were written during the same investigation. These checks cover the numerical inequalities. They do not constitute independent mathematical review or formal verification.

~~~sh
python3 -IBS band.py | diff -u band.txt -
python3 -IBS check.py | diff -u checked.txt -
# In a SageMath Python environment
python -B audit.py | diff -u audit.txt -
~~~

The [source bundle](source.zip) contains the paper, the rational certificate and its output. In a clean directory after extraction, run the first command above and then

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~
