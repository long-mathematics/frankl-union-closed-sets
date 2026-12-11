# Fifteen remaining balanced sizes on eight coordinates

Write $E(k)=\sum_{j=0}^{k-1}\operatorname{popcount}(j)$ and let $e(A)$ count the undirected internal edges. If a balanced set $A\subseteq Q_8$, $k=|A|\le128$, violates the proposed inequality, then
$$
 k\in\{38,40,42,44,46,\ 82,84,86,88,90,\ 102,104,106,108,110\},
 \qquad e(A)=E(k)-k/2+1 .
$$
In particular 49 of the 64 positive even sizes are excluded. A surviving integer spectrum specifies necessary data for a violation. Whether any actual set realizes it remains open here.

Use the [affine spectrum generator](../affine/check.py) and the [eight-vertex graph enumerator](../eight-residues/check.cpp). For each enumerated candidate let $U_l=\sum_{|S|=l}s_S^2$, where $s_S=\sum_{x\in A}(-1)^{S\cdot x}$. The number of internal edges is $e=\sum_l(8-2l)U_l/512$. We retain a tuple only if the *same* graph histogram passes its level-residue tests and the aggregate three-coordinate tests. There are 3,280 distinct graph histograms after forgetting the marked coordinate.

## Simultaneous level residues

For each $l$, split its coordinate subsets by the parity $p$ of the number of graph edges they induce. If $|S|=l$ then $s_S\equiv k(1-l)+4p\pmod8$ as in the [residue proof](../eight-residues/). Taking the absolute representative of least magnitude for each of the two residues gives a lower bound $L$ on $U_l$. When the residues are $2,6$ modulo 8, $U_l-L$ is divisible by 32. In the other case, coefficients in the zero class have squared values divisible by 64, and those in the four class have squared values congruent to 16 modulo 128. Thus $U_l-L$ is divisible by 64, or by 128 when the zero class is empty. At level two the two-coordinate sections also give an upper bound on each square, as in the residue proof. Reject if no graph histogram satisfies all of these necessary conditions together.

## Three-coordinate sections

For a triple $T$, let $u,v,w$ be its three signed pair coefficients and $z=s_T$. With $a,b,c\in\{1,-1\}$ the eight sector sizes are
$$
 x_{abc}=(k+ab\,u+ac\,v+bc\,w+abc\,z)/8 .
$$
This follows from the Fourier inversion formula on the three chosen coordinates since all singleton coefficients vanish. Enumerate the pair values allowed by the two-coordinate edge bound and require these eight values to be integers from 0 through 32. Permuting the three coordinates realizes every permutation of the pairs. Reversing all three signs interchanges $z$ and $-z$ without changing the pair values or edge bounds. These facts justify the two enumeration shortcuts in the checker.

The triple contributes $P=u^2+v^2+w^2$ and $Z=z^2$. The counts of edges in $A$ outside the three directions and inside them have respective upper bounds
$$
 J=\sum_{a,b,c} E(x_{abc}),\qquad L=\sum_{y\sim y'}\min(x_y,x_{y'}),
$$
where each adjacent pair is taken once. Require $J+L\ge E(k)-k/2+1$. The induced graph parity of this triple is $p=(3k+u+v+w)/4\pmod2$, since the intersection size of any two marked coordinates with pair coefficient $u$ is $(k+u)/4$.

For integer prices $(a,b,c,d,f)$ with $c,d\ge0$, maximize $aP+bZ+cJ+dL+fp$ over these finite possibilities, obtaining $H$. Sum over all 56 triples. Each coordinate pair occurs six times. Each actual edge of $A$ has its direction outside 35 triples and inside 21 triples. If $h_3$ triples have odd induced graph parity, the resulting necessary inequality is
$$
 6aU_2+bU_3+(35c+21d)e+fh_3\le56H .
$$
Five explicit price vectors for sizes 18, 20, 22 and 26 suffice. They were chosen with the aid of numerical convex hulls. The checker recomputes every upper bound $H$ by integer enumeration and uses exact integer comparisons on the spectra.

## Reproduction

Use Python 3.10 or newer and a C++17 compiler. The graph enumerator emits the unmarked histograms to the Python checker. Each program uses one thread.

```sh
g++ -O3 -std=c++17 -Wall -Wextra -pedantic ../eight-residues/check.cpp -o /tmp/frankl-eight-residues
python3 -B check.py /tmp/frankl-eight-residues | diff - replay.txt
```

[Integer checker](check.py) · [Recorded output](replay.txt)
