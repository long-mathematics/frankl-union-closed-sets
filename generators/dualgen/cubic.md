# Mean frequency for the cubic linear case

**Theorem.** Let a finite nonempty collection of triples be linear, with each ground point belonging to exactly three triples. Let $\mathcal U$ be the family of all distinct unions, including the empty one. For a uniform $U\in\mathcal U$, the mean point frequency satisfies
```math
\frac{\mathbb E |U|}{|\bigcup\mathcal U|}\ge\frac{1111}{2182}=0.50916590284\ldots.
```

The classical three-triple criterion of Vaughan already gives the existence of a point of frequency at least one half in this case. See [Bruhn, Charbit, Schaudt and Telle, Theorem 14](https://arxiv.org/abs/1212.4175). Here we use a local inequality involving the frequencies of several patterns and then average over centers.

## Traces on seven points

Fix a point as center. Its incident triples form three pairs of other points, each joined to the center. By linearity these six points are distinct. Fix the part of a union outside these seven points in any way that occurs, and let $\mathcal A$ be the resulting nonempty family of traces on the seven points. Each trace corresponds to one distinct union in the fiber.

Write $c$ for the indicator that the trace contains the center, $i$ for the number of pairs with exactly one point present, and $j$ for the number with both points present. The local inequality is
```math
\sum_{A\in\mathcal A}
\left[4364c-2222+621(i+2j-6c)+13\big(2j(1-c)-ci\big)\right]\ge0. \tag{1}
```

To obtain the theorem, sum (1) over all fibers and centers. For any individual union, $i+2j$ counts occupied neighbors of the center. Each occupied point is counted as a neighbor six times, so the sum of $i+2j-6c$ is zero. The last term also sums to zero. Only triples containing exactly two occupied points contribute, and their contributions are $2$ from the absent center and $-1$ from each occupied center. The terms left are $4364|U|-2222|\bigcup\mathcal U|$. Averaging proves the result.

## Proportion of points above half

For any $k\ge3$ and point degree three, [the resampling identity](../root.md) gives $1-p_v=1/(8w)$. Here $w<1$. Selecting all exterior generators while omitting the three through the root is canonical. Restoring just one of the latter covers the other two because each of their other points lies on an exterior generator. This noncanonical outcome has positive probability.

Thus $p_v<7/8$. Write $a$ for the fraction of points with $p_v>1/2$. The mean bound gives $a>0$, so $\bar p<(1-a)/2+7a/8$. Consequently

$$
a>\frac83(\bar p-1/2)\ge\frac{80}{3273}.
$$

The [mean estimates for individual sizes](dual.md) give $a>.0792$ for $k\ge4$ and $a>.5096$ at $k=8$. At $k\ge13$ the direct pointwise estimate gives $a=1$. These lower bounds on $a$ remain valid if the empty union is removed.

## Integer certificate for the local inequality

Use bits $0,1$ for the first pair, $2,3$ for the second, $4,5$ for the third and bit $6$ for the center. Identify each trace with its mask $`m\in\{0,\ldots,127\}`$. Let $f_m$ be its membership indicator in $\mathcal A$. The three incident triples have masks $67,76,112$. Write $\vee$ for bitwise union. The following rules all hold for the fiber.

1. Every trace with center present contains at least one entire pair, since every representation of the union uses an incident triple. Set all other center-present indicators to zero. Also $f_{127}=1$ by adjoining the three incident triples to any trace.
2. Union closure gives $f_x+f_y-f_{x\vee y}\le1$. For any incident triple $T$, adjoining it gives the stronger $f_x-f_{x\vee T}\le0$.
3. Let $\mathcal D$ consist of the seven nonempty unions of the incident triples. For each allowed $y$ with center present,

   ```math
   f_y\le\sum_{x<64:\ \exists T\in\mathcal D,\ x\vee T=y} f_x.
   ```

   Indeed choose a representation by generators and drop every incident triple. This preserves the outside part and removes the center. The remaining trace is a predecessor on the right, even when the remaining union is empty.
4. Swapping endpoints independently and permuting the three pairs leaves the score unchanged. Sort the single-point trace indicators within each pair and then order pairs by their larger indicator. Thus we may assume $f_1\ge f_2$, $f_4\ge f_8$, $f_{16}\ge f_{32}$, $f_1\ge f_4\ge f_{16}$.

The program `verify_cubic.py` reconstructs the rows of rules 2–4. Write them as $Af\le b$, and write $s$ for the score vector in (1). The file `cubic.json` contains a binary tree with seven leaves. Each internal node lists a mask and the two branches $f_m=0$ and $f_m=1$. Each leaf provides a positive integer $d$ and nonnegative integer multipliers $\lambda$ for selected rows. The verifier computes the minimum of
```math
d\,s^\top f+\lambda^\top(Af-b)
```
over the coordinate box fixed by the branch and rule 1. This is the constant term plus the fixed-coordinate contributions plus the negative free coefficients. Every minimum is nonnegative. Since $\lambda^\top(Af-b)\le0$ on feasible traces, this proves (1). Run `python3 verify_cubic.py` with the accompanying JSON file. No optimization software is needed for verification.
