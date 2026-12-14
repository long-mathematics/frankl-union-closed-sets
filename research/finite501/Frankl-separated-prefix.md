# Keeping a separated pair in the initial entropy calculation

Research note for independent review, 13 December 2026

The entropy tests on the final coordinates use a budget for the entropy remaining after revealing the initial columns. In the calculations based on [weighted triangles](../finite401/README.md#3-entropy-gains-and-the-projected-triangle-test), we can often decrease that budget by at least .342 nats.

Use the tilted input law, active-column marginal $p$, second score moment $W$ and distances $d_{ij}$ of the [451-set proof](stages/451/README.md). Write $G_I$ for the entropy of the union on the prefix $I$ minus $\phi(1-p)$ times the input entropy on $I$. Suppose
$$
 .370\le p\le .416,\qquad p-W\ge .150 .
$$
When a triangle comparison is used, suppose its coefficient $C$ satisfies $C\ge .150$. Then we can require the prefix supplying the gain to contain two active columns at distance at least .150. Its length remains at most three.

**Proof.** Under the optimizing weights the mean pair distance is $p-W$, so a pair of maximum distance qualifies. This suffices when using zero gain or the direct diameter estimate. In the projected triangle proof a positive maximum of the auxiliary quadratic form is witnessed on a support with all distinct distances greater than $C$. The pair or triple comparison therefore already qualifies. If the maximum is zero, use the maximum-distance pair and nonnegativity of its gain.

For the weighted proof take the largest $G_I$ on qualifying prefixes in the definition of $x_*$. For any sampled triple having an edge longer than $C$, the usual substitution in (3b) is valid. For every other triple all three $g$ terms vanish. Then the correction terms also vanish and the left side at the common $x_*$ is $-\tau(d+e+f)x_*^2\le0$. Thus one may still average over all triples, with the same conclusion. In particular no conditioning on the sampled distances is used in the averaging step.

For the qualifying pair the four probabilities are $p-d,d,d,1-p-d$. Entropy is concave in $(p,d)$, so on $.370\le p\le.416$, $.150\le d\le p$ its minimum is attained at one of four vertices. The least of the four entropies exceeds 1.029 nats. Consequently for every family with $m\le499$,
$$
 H(X)-H(X_I) < \log 499 - 1.029 < 5.184.
$$
This meets all three remaining entropy limits 5.220, 5.262 and 5.280 of the earlier arguments. This substitution concerns only entropy remaining after the prefix. The bounds on marginal probabilities and the case analysis for the final bits must still be checked.
