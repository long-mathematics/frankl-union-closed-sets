# Asymptotic half frequency under a conditional independence hypothesis

[Conditional biases](bias.md) · [Projection and product estimates](fibres.md) · [Arithmetic checks](signals.py) · [Output](signals.txt) · [Research log](../../../../research/ongoing.md)

**Research draft, 25 December 2026.** We give a sufficient condition for Frankl's conclusion up to a vanishing error. A low-information signal may account for common dependencies among the bits of a row. If little total correlation remains, coupling within and across classes gives the half bound. A hypothetical counterexample with a fixed frequency gap needs polynomially many product components for an accurate approximation in relative entropy. The sufficient condition can fail even for a product of three-member chains. We give a version that allows arbitrary internal dependencies among points of very small conditional frequency, with a bound on their information about the remaining points.

## 1. Statement

Let $F$ be union-closed, $m=|F|\to\infty$, $L=\ln m$ and $P$ its maximum point frequency. Take a uniform row and let $X$ denote its restriction to **any fixed choice of columns** preserving $L-o(L)$ entropy. Let $B$ be any finite signal with $I(X;B)=o(L)$. Equivalently the combined requirement on the projection and signal is $H(X\mid B)=L-o(L)$. The choices can vary with the family. Use nats.

For signal value $b$ write $x_i=\Pr(X_i=1\mid B=b)$, $q_i=1-x_i$ and $H_b$ for entropy under this conditional law. Write $h$ for binary entropy and
$$
 C_b(S)=\sum_{i\in S}h(x_i)-H_b(X_S)
$$
for total correlation. This is the relative entropy from the product with the same marginals. It increases under adding coordinates.

**Theorem.** Fix $0<\delta\le1/4$. Take $S_b=\{i:x_i\ge\delta\}$. Assume
$$
       \mathbb E_b\left[C_b(S_b)+I_b(X_{S_b};X_{S_b^c})+\sum_{i\notin S_b} I_b(X_i;X_{S_b})\right]=o(L).       \tag{H}
$$
Then
$$
                              \liminf P\ge 1/2.                    \tag{1}
$$
In particular one may take $\delta=1/4$. The hypothesis follows from $o(L)$ expected total correlation on the whole projection. It permits a large sum of individual entropies on the omitted part of the test, even if that part consists of many copies of a rare event. The signal need not come from a partition or leave a uniform distribution in each class.

The proof needs just a common support of size at most $m$ for the unions we form. For the stated application every union of two projected rows lies in the projection of $F$.

In (H) the first two terms together equal $\sum_{i\in S}h(x_i)-H_b(X_S\mid X_{S^c})$. The first and third together are at most $C_b(V)$ on the whole projected ground $V$, by conditional subadditivity on $S^c$. Thus the hypothesis follows from the stated total correlation condition. The third term matters because two coupled rows can share information that makes a formerly rare point frequent.

## 2. Where the entropy lies

Fix $0<\epsilon<1/8$. In each class write
$$
 T=S^c,\quad M=\{i:\delta\le x_i<1/2-\epsilon\},\quad
 A=\{i:x_i\ge1/2-\epsilon\}.
$$
We show
$$
     \mathbb E_b |M|=o(L),\qquad
     \mathbb E_b\sum_{i\in A}h(x_i)=L+o(L).                         \tag{2}
$$
All constants in the proof may depend on the fixed cutoffs. In each experiment, the conditional entropy of the union, averaged over the chosen class or class pair, is at most $L$.

**Intermediate frequencies.** In class $b$ draw the bits outside $M$ identically for the two rows. Then generate the remaining bits in order, coupling the next two Bernoulli laws of means $r,s$ given their respective histories. Use the feasible union mean nearest to $1/2$ in $[\max(r,s),\min(1,r+s)]$. The marginal transition of each row uses only its own history, so this gives the right input laws. The conditional output entropy given the two pasts at this step is the entropy of that chosen mean. This lower bounds the output increment after averaging, since both pasts determine the union past.

Replacing $r,s$ here by $x_i,x_i$ costs $o(L)$ in total. Indeed for either arm the sum over $M$ of the expected binary divergences of the forecasts from $x_i$ is
$$
 \sum_{i\in M}h(x_i)-H_b(X_M\mid X_{M^c})
 \le C_b(S)+I_b(X_S;X_T).
$$
Use the chain rule on $A$ before $M$ to see the inequality. Also $\mathbb E |M|=O(L)$ by (H) and the positive minimum of $h$ on the indicated interval. Pinsker bounds the total expected number of forecasts deviating by a fixed amount by $o(L)$. Uniform continuity of the chosen union entropy as a function of $(r,s)$ and then sending that amount to zero justifies the replacement.

The minimum $g$ of $h(\min(2x,1/2))-h(x)$ on $[\delta,1/2-\epsilon]$ is positive. The union reveals the common exterior exactly. Thus
$$
 L\ge\mathbb E_b\left[H_b(X_{M^c})+\sum_{i\in M}h(x_i)+g|M|\right]-o(L)
 \ge H(X\mid B)+g\mathbb E_b|M|-o(L).
$$
This proves the first assertion.

**Very small frequencies.** Now draw $X_S$ identically, with independent completions on $T$ conditional on $b,X_S$. Write $v_i$ for the conditional membership probability given $b,X_S$, and $e_i$ for the entropy increment on $T$ in this conditional law. For $v_i\le1/3$, the [independent estimate (4)](bias.md#3-scalar-details) bounds the corresponding union increment from below by $(2\varphi/3)e_i$, where $\varphi=(1+\sqrt5)/2$. At $v_i>1/3$ use zero. The total expected missed input entropy is $o(L)$ since $e_i\le\ln2$ and
$$
 \sum_{i\in T}\Pr_b(v_i>1/3)\le
 \frac{\sum_{i\in T} I_b(X_i;X_S)}{2(1/3-\delta)^2}.
$$
This is Pinsker with $x_i<\delta$. In particular the estimate is made **after** conditioning on the shared bits. Hence
$$
 L\ge\mathbb E_b[H_b(X_S)+(2\varphi/3)H_b(X_T\mid X_S)]-o(L).
$$
Since $2\varphi/3>1$, the last conditional entropy averages to $o(L)$. Adding $I_b(X_T;X_S)$ from (H) gives the crucial conclusion
$$
                       \mathbb E_b H_b(X_T)=o(L).                 \tag{3}
$$
This estimate is on the whole pattern, without summing its bit entropies. Now (H) and the bound on $M$ prove the rest of (2).

## 3. Two independent class names

Take independent $b,b'$ and use $x_i,y_i$ for their membership probabilities. Denote the sets of §2 by $A,M,T$ and $A',M',T'$. We seek the entropy contribution
$$
 D=\sum_{i\in A}(1-y_i)h(x_i)+\sum_{i\in A'}(1-x_i)h(y_i).
$$
By independence and (2), $\mathbb E D\ge 2(1-P)(L+o(L))$. Terms at positions in $M\cup M'$ cost $o(L)$ in expectation and may be dropped.

Here is the coupling for this comparison. First draw the input words on $E=A\cap T'$ in the first row and $E'=A'\cap T$ in the second row independently, each with its correct law. Next read the points
$$
 R=\{i\in A\cap A':\max(x_i,y_i)\le1-\theta\}
$$
for fixed $0<\theta<1/4$. Use the same fresh uniform number in both arms at each step, entering a one if it is below that arm's forecast. Finish with any independent conditional completions. Each arm has its original law even given the **other** arm's initial word. This follows inductively since the transition marginal in an arm depends only on its own past. In particular on $E$ and $E'$ the two bits at the same position are independent.

Consider the word consisting of the two clean initial words followed by the actual union bits on $R$. Its entropy given the class names, averaged over them, is at least
$$
 \mathbb E\left[\sum_{i\in E}h(x_i)+\sum_{i\in E'}h(y_i)
                         +\sum_{i\in R}h(\max(x_i,y_i))\right]-o(L).
                                                                    \tag{4}
$$
Indeed the deficits on the initial words are bounded by $C_b(S)+C_{b'}(S')$. For the later increments condition on both histories. The actual union mean there is the maximum of the forecasts. The replacement argument of §2 works since $E\cup R\subseteq S$, $E'\cup R\subseteq S'$ and the expected size of $R$ is $O_\theta(L)$.

**Shared points.** For $x\le y$ in $[1/2-\epsilon,1]$,
$$
       (1-y)h(x)+(1-x)h(y)\le(1+2\epsilon)h(y).
$$
If $x+y\le1$ use $h(x)\le h(y)$. Otherwise $x\ge1-y$ and the decrease of $h(u)/u$ gives $(1-y)h(x)\le xh(y)$, with endpoints by continuity. Thus on $R$ the shortfall in (4) from $D$ is at most $2\epsilon$ times the sum of the two marginal entropies. On $(A\cap A')\setminus R$ suppose $y>1-\theta$. There the target is at most $(\theta+h(\theta))h(x)$ since $1-x\le h(x)$ for $x\ge3/8$ by concavity. Use the symmetric bound if $x>1-\theta$. These positions can be dropped with this cost, irrespective of their number.

**Points present in only one of the two lists.** Write $U,V$ for the two input words. Reveal the two masks $V_E,U_{E'}$. Their joint entropy is at most $H_{b'}(X_{T'})+H_b(X_T)$, averaging to $o(L)$ by (3). The actual union then displays $U_E$ wherever $V_E=0$, and similarly on the other side. The remaining entropy cost of recovering $U_E$ is at most
$$
                  \sum_{i\in E} y_i h(x_i).
$$
Indeed at a masked position condition just on $V_i=1$ and use independence of $U_i$ and $V_i$ there. For the other initial word the cost is at most $\sum_{i\in E'}x_i h(y_i)$. No independence between the two masks is needed. This recovers the word in (4) from the actual union with exactly the allowed deductions on these positions, up to $o(L)$ for the masks.

Using (2) for both lists and the size bound on the union support gives
$$
    L\ge2(1-P)L-2(2\epsilon+\theta+h(\theta))L-o(L).
$$
First let the family size grow, then send $\theta,\epsilon$ to zero. This proves (1).

**A variant.** The same conclusion follows if one can choose any $S_b$ with $\mathbb E_b[C_b(S_b)+H_b(X_{S_b^c})]=o(L)$, with no frequency restriction. In fact one can append the bits on $S_b^c$ to the signal. This costs $o(L)$ and the remaining expected total correlation is at most $\mathbb E_b[C_b(S_b)+I_b(X_{S_b};X_{S_b^c})]$, by the chain rule. Apply the theorem with this augmented signal.

## 4. A necessary condition in terms of mixtures

For each $0<\eta<1/2$ there is a constant $c_\eta>0$ such that **every** family with $m>1$ and $P\le1/2-\eta$ satisfies
$$
 L-H(X)+\ln K+D_{\rm KL}(\mathcal L(X)\Vert Q)\ge c_\eta L           \tag{5}
$$
for every fixed projection $X$ and every mixture $Q$ of $K$ product laws on its bits. There is no requirement that $Q$ be supported on projected rows. Thus any approximation losing $o(L)$ in projection entropy and $o(L)$ in relative entropy needs at least $m^{c_\eta-o(1)}$ components.

Indeed if the ratio of the left side to $L$ tends to zero, take the posterior component name given $X$ under $Q$, using the **true** input law for $X$. Its information is at most $\ln K$. The joint relative entropy from the model with its component name is unchanged by this common conditional kernel. By the chain rule it bounds the average divergence of the true conditional distributions from their corresponding product components. This in turn bounds expected total correlation, since the product of the marginals minimizes divergence over product laws. The theorem gives a contradiction if $L\to\infty$. If necessary first take growing Cartesian powers, with independent copies of the projection and the model. The ratio and maximum frequency stay fixed and log size grows. This proves (5) without a minimum size assumption beyond $m>1$. The following calculation makes one value explicit.

### An explicit constant at the target

At $P\le .425$ one can take $c_{.075}=2\cdot10^{-10}$. This is a weak quantitative bound. To verify it, use the posterior construction and put
$$
       W=L-H(X\mid B)+\mathbb E_b C_b(V),
$$
bounded above by the left side of (5). Take $\delta=1/4$, $\epsilon=.02$, $\theta=.006$. The following estimates use the full total correlation in $W$.

* With $k=2\varphi/3$, the small-frequency proof bounds $\mathbb E H_b(X_T\mid X_S)$ by $(1+72k\ln2)W/(k-1)$. Adding $\mathbb E I_b(X_T;X_S)$ costs at most $W$, giving $\mathbb E H_b(X_T)\le800W$.
* In the first coupling, call a step bad if either forecast deviates by more than $.01$ from its mean in the class. Pinsker bounds the expected bad count on $M$ by $10^4 W$. Otherwise $r+s\ge.48$ and $\max(r,s)\le.49$. If $x_i\ge.26$ then $r+s\ge.5$, giving gain at least $h(.49)-h(.48)$. For $x_i<.26$ the gain is at least $h(.48)-h(.26)$. Both are at least $.0006$ by $-h''\ge4$. A bad step reduces this lower estimate by at most $\ln2+.0006<.701$. Hence $\mathbb E|M|\le(1+.701\cdot10^4)W/.0006\le12\cdot10^6 W$. It follows that
$$
            L-9\cdot10^6 W\le\mathbb E\sum_A h(x_i)\le L+W.
$$
* In §3 the expected target is at least $1.15(L-9\cdot10^6W)$, trivially also when the latter is negative. Dropping both charges on $M\cup M'$ costs at most $4(\ln2)12\cdot10^6 W$. Initial word deficits and the two masks cost at most $2W+1600W$.
* On $R$, the expected count with either forecast off by more than $.0001$ is at most $10^8 W$. These steps cost at most $(\ln2)10^8W$ in the replacement. Else the entropy of the maximum changes by at most $.0006$ since $|h'|<6$ on $[.4799,.9941]$. This costs at most $.02$ times the sum of the marginal entropies there, since $h(.006)>.03$. Including $2\epsilon$ gives a factor $.06$. On shared positions outside $R$ the factor $\theta+h(\theta)$ is also below $.06$. The two sets are disjoint, so the combined proportional cost is at most $.12(L+W)$.

Putting the estimates together gives $.03 L\le 120\cdot10^6 W$, which suffices. The [rational checks](signals.py) include the numerical comparisons.

## 5. Why the hypothesis is a real restriction

Take the Cartesian product of $n$ copies of the chain $\{\varnothing,\{1\},\{1,2\}\}$ on disjoint grounds. The independent blocks $Z_j$ have entropy $\ln3$ each. Any fixed projection preserving $n\ln3-o(n)$ entropy must retain both bits on $n-o(n)$ blocks, since losing a bit costs at least $\ln3-\ln2$ on its block.

On the intact blocks $\sum_j I(Z_j;B)\le I(X;B)$ by independence. By data processing the sum of the individual bit informations on these blocks is at most $2I(X;B)$. Thus for a signal of information $o(n)$ the expected total correlation of the projection is at least
$$
       (n-o(n))[2h(1/3)-\ln3]-o(n),
$$
a positive linear amount. In fact (H) itself fails for every fixed $\delta\le1/4$. The expected number of intact blocks with a conditional probability below $\delta$ on either bit is $o(n)$ by Pinsker. Discarding them loses at most $2\ln2$ each from the lower bound obtained by summing individual bit entropies and subtracting the whole projection entropy.

The [zero-or-at-least-half hypothesis](bias.md#1-a-bound-for-any-description) fails as well. On each intact block the second bit has mean $1/3$. If its conditional probability is always zero or at least $1/2$, its conditional entropy averages at most $(2/3)\ln2$ by the decrease of $h(u)/u$. This costs at least $h(1/3)-(2/3)\ln2>0$ information per block.

These families have maximum frequency $2/3$. They disprove both proposed structural hypotheses in general, while leaving open the possibility of proving them on an appropriate sequence approaching a hypothetical infimum below half. The calculation gives no unconditional increase of the global bound.

## Verification

Run `python3 -IBS signals.py | diff -u signals.txt -` in this directory. The rational comparisons cover the scalar estimates and the chain example. A finite coupling test also checks the independence used for the two initial words. The general argument awaits independent review.
