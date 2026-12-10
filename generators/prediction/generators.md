# Counting generators under two different laws

**Theorem 3.** Suppose the generators are linear and $k$-uniform and each point has degree $d$. The **mean** $P=|V|^{-1}\sum_{v\in V}p_v$ satisfies
```math
\begin{array}{c|c|c|c}
 d& k& P\text{ exceeds}&\text{upper estimate used}\\ \hline
 3&4&.51135&\text{local prediction}\\[0pt]
 3&\ge5&.5307&\text{Shearer}\\[0pt]
 4&5&.5315&\text{local prediction}\\[0pt]
 4&\ge6&.5122&\text{Shearer}
\end{array}
```
Every line implies that some point occurs in more than half the unions. With symmetry transitive on points the bound holds at every point. The change in the numerical bounds at $k=6$ reflects a change in the estimate. We make no monotonicity claim about actual frequencies.

Write $g=|\mathcal A|$, $m=|\mathcal F|$. The quantity to compare is $J=(\ln m)/g$. The lower bound uses a random subcollection of generators selected independently. Its union need not be uniform. The upper bound uses a uniform union and chooses one representation of it. All entropies in this section are in nats.

## Lower bound from ambiguity

Choose a random selection vector $I$ of independent Bernoulli bits of parameter $x$, and let $U$ be its union. Since $U$ is a function of $I$,
```math
\ln m\ge H(U)=g h(x)-H(I\mid U).
```
Here $h$ is binary entropy. Apply the chain rule for $I$ in a uniformly random order independent of $I$. At a generator $e$, condition on the order, the union and every earlier indicator. A bit is ambiguous if both values are still possible. Outside the ambiguous observations its conditional entropy is zero.

For a local state $G$, defined below, let $a_i$ bound the conditional probability that the bit equals $i$ and is ambiguous. The mean conditional entropy within that state is at most
```math
F(a_0,a_1)=(a_0+a_1)\ln(a_0+a_1)-a_0\ln a_0-a_1\ln a_1,
```
with $0\ln0=0$. To see this, average the conditional probabilities over the ambiguous observations only and use concavity of $h$. Then use that $F$ is increasing in each argument. Thus we can bound the ambiguous masses under coarse conditioning while defining the ambiguity using full information.

Retain $k_0\le k$ fixed points of $e$. The $D=d-1$ other generators through each of these points form its star. By linearity the $k_0$ stars are disjoint. At each star record $(l,r)$, the numbers of later generators and of selected earlier generators. Let $G$ be the multiset of these pairs and let $m_c$ be the multiplicity of each pair $c$. Set $u=\sum_G(D-l)$, $v=\sum_G r$ and $n=k_0D$. The probability of this state is
```math
\Pr(G)=\frac{k_0!}{\prod_c m_c!}\,
 \frac{x^v(1-x)^{u-v}}{(n+1)\binom nu}
 \prod_{(l,r)\in G}\binom Dl\binom{D-l}{r}.
```
Indeed the relative rank of $e$ among the relevant bits is uniform and its predecessors at that rank are a uniform subset. Within a state we may first condition on which points have which counts. The bounds used below are invariant under this assignment.

If $I_e=0$ is ambiguous, each retained point without an earlier selection has to be covered by a later selection. Thus
```math
a_0=(1-x)\prod_{(l,0)\in G}\big(1-(1-x)^l\big)
```
is an upper bound. The trivial choice $a_1=x$ already gives useful results at large sizes. The next lemma improves it using the exterior points of the late candidates. In summary,
```math
J\ge h(x)-\sum_G\Pr(G) F(a_0,a_1). \tag{L}
```
The lemma below writes $k$ for $k_0$. If actual generators are larger, use just the retained stars and at least $k_0-1$ exterior points per candidate. All other, unexamined selection bits can be left independent for this probability bound. Failure at a retained star is still sufficient to preclude ambiguity.
