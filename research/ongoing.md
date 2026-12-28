# Ongoing research on Frankl’s conjecture

[Main results](../README.md) · [Research by topic](#research-by-topic) · [Manuscripts and verification](../RESULTS.md)

[521-set manuscript](finite521/manuscript/README.md) · [521-set verification](finite521/README.md) · [401-set paper](finite401/manuscript/frankl401.pdf) · [401-set replay](finite401/README.md) · [203-set proof](finite203/README.md) · [Height manuscripts](height/README.md) · [Approaches to the full conjecture](full-conjecture/README.md)

Frankl’s conjecture remains open. This page tracks the latest research drafts, their computational checks and the cases still to be decided. The [submitted manuscripts](../RESULTS.md#hexagon-submissions) retain their original claims and version numbers.

## 28 December 2026 UTC — Reading generators backwards

The [decoding argument](full-conjecture/decoding/) gives a decreasing density on generators and an edge payment for simultaneous changes. Its section inequality excludes a profile allowed by both projection tests in [Huang's paper](https://hexagonmath.org/2612.10095v1), which reports a threshold below 4%. The [finite checks](full-conjecture/decoding/checked.txt) passed. We have no new numerical threshold or unrestricted resolution from this comparison.

## 26 December 2026 UTC — Frankl at cube density 1/20

The [nested shadow argument](frequency/nested-shadows/) lowers the sufficient density from 3/50 to **1/20** with the same weighted conclusion and partition exceptions. It counts edges leaving larger generator levels and uses sign sums over several suffixes of the coordinate order. The [exact replay](frequency/nested-shadows/checked.log) gives at most 3,243 sets for an odd counterexample on 16 points and 3,230 for an even one, counting the empty set. Independent mathematical review is pending.

## 26 December 2026 UTC — Frankl at cube density 3/50

The [3/50 preprint](https://hexagonmath.org/2612.08301v2) strengthens [Aguilera’s 5/48 threshold](https://hexagonmath.org/2612.08211v1) by truncating the transfer inequality and coupling consecutive sections. It gives a strict majority except for all unions of blocks of a partition. The [proof and exact replay](frequency/shadow-density/) include increasing weights and an upper limit of 3,897 sets for a counterexample on 16 elements, counting the empty set.

## 26 December 2026 UTC — Frankl at cube density 8/25

The [cube density paper](frequency/cube-density/main.pdf) gives a strict majority at $25|\mathcal F|\ge8\cdot2^n$, on the family's nonempty union, except for the whole cube and the cube with one pair of coordinates constrained to agree. This covers [the one-third case](../density/one-third/). For a strict counterexample with $m$ sets and maximum degree $d$, it implies $25(m-d)<4\cdot2^n$. The proof combines a bound on the overlap of two sections with a simultaneous bound on the three pair coefficients of a triple. The [integer interval checker](frequency/cube-density/) passed on the full parameter ranges. Independent review is pending. The unrestricted frequency problem remains open.

## 26 December 2026 UTC — Conditioning a biased cube

The [weighted density paper](frequency/biased-density/main.pdf) classifies union-closed events of probability at least half under independent coordinate biases in $[0.47,0.5]$. If conditioning raises no marginal, the event is certain, forbids one bit, or requires two bits to agree. The [checks](frequency/biased-density/) cover the proof constants and all families on at most four points at three biases per point. Independent review is pending. The unrestricted frequency guarantee is unchanged.

## 26 December 2026 UTC — A frequency bound at every union density

For any family of $m$ sets let $s$ be the fraction of ordered pairs whose union lies in a target of at most $m$ sets. The [density paper](frequency/union-density/main.pdf) proves maximum frequency at least $((3-\sqrt5)/2)s-O(1/\sqrt{\ln m})$. Equality at a positive limiting density is possible exactly at reciprocals of integers. The paper characterizes the resulting partitions up to $o(m^2)$ pairs and gives a bound and equality criterion for $k$ inputs. The [checks](frequency/union-density/) passed. Independent review and the exact minimum at other densities remain open.

## 26 December 2026 UTC — How far can almost all principal ideals take us?

The [partial joins paper](full-conjecture/partial-joins/main.pdf) studies families where each row is the greatest row avoiding its witness and the witnesses form a downset. With frequencies capped at $p$ and $m^{o(1)}$ points, the least asymptotic exponent of the number of principal ideals failing union closure is $1-p$ for $0<p<(3-\sqrt5)/2$. A condition on the covering numbers of the incidence columns suffices more generally. With unrestricted ground size the exponent is $1-p+O(p^2)$ as $p\downarrow0$. The [checks](full-conjecture/partial-joins/) passed. Independent review is pending. The result concerns a relaxation of the conjecture.

## 26 December 2026 UTC — The cost of exact family size near half frequency

The [integer multiplicity paper](frequency/window/main.pdf) gives a conditional logarithmic correction for [Ganz’s exact-size question](https://hexagonmath.org/pdf/2612.07043v1#page=12). Write $s=2\delta^2\ln(m)/\ln 2$ for a cap of $1/2-\delta$. Assuming Frankl, the minimum residual entropy is $s+\ln s+1+o(1)$ when $s\to\infty$ and $\delta s\to0$. The upper constructions are unconditional. The paper also proves eventual zero cost near half if Frankl fails. The [checks](frequency/window/) passed. Independent review and the full fixed-$s$ limit remain open.

## 26 December 2026 UTC — When a uniform union forces Boolean structure

The [meet matrix paper](full-conjecture/union-roots/main.pdf) proves that with incomparable irreducible generators, a uniform union of three independent identically distributed members forces every generator to have a private point. The paper gives the sharp exponent, explains the two-draw exceptions and proves an abundance criterion on restrictions retaining at least half the family. The [exact checks](full-conjecture/union-roots/) passed. Independent review is pending. The general conjecture remains open.

## 26 December 2026 UTC — The small-frequency question of Ganz

The [residual entropy paper](frequency/residual/main.pdf) proves $E(u)=h(u)/\ln 2$ up to the root of $10h(u)=\ln(1/u)$, between $0.07310$ and $0.07311$, and at all $u=1-2^{-1/k}$ for integers $k\ge2$. It answers the small-frequency limit question in [Ganz, §9](https://hexagonmath.org/pdf/2612.07043v1#page=12) and characterizes finite equality. The [two numerical checks](frequency/residual/#verification) passed. The paper explains why a ten-input local estimate fails above the root. Independent review and the full formula below half remain open.

## 26 December 2026 UTC — Half frequency with dependence inside pairs

The [two-point coupling theorem](full-conjecture/union-products/couplings/) gives an entropy inequality for all increasing probability laws on union-closed supports on two points. A [transfer argument](full-conjecture/union-products/couplings/blocks.md) gives asymptotic half frequency if a low-information signal leaves $o(\log m)$ total correlation between blocks of one or two columns on a projection preserving almost all entropy. A [further coupling on paths and cycles](full-conjecture/union-products/couplings/cycles.md) allows each class to choose its own pairing. The result includes products of three-member chains. The [cycle replay](full-conjecture/union-products/couplings/cycles.txt) includes 4,944 four-point examples. The [exact checks](full-conjecture/union-products/couplings/checked.txt) cover 53,824 ordered pairs of input laws. The proofs await independent review. The unrestricted frequency bound is unchanged.

## 25 December 2026 — Conditional half frequency and product mixtures

The [two coupling arguments](../tensor/amplification/descent/blocks/signals.md) give asymptotic half frequency when a signal carrying $o(\ln m)$ information leaves $o(\ln m)$ total correlation on a projection retaining almost all entropy. A weaker sufficient condition allows dependencies among rare bits. At maximum frequency at most $.425$ the draft gives an explicit [necessary lower bound on approximation by product mixtures](../tensor/amplification/descent/blocks/signals.md#4-a-necessary-condition-in-terms-of-mixtures). Products of three-member chains show that the signal hypothesis can fail in general. The [arithmetic and coupling checks](../tensor/amplification/descent/blocks/signals.txt) passed. Independent review is pending. The global bound is unchanged.

## 25 December 2026 — Conditional bias and a sharp limit of the independent-union argument

If a signal carrying $o(\ln m)$ nats makes every point either absent or at least half frequent, the [conditional frequency argument](../tensor/amplification/descent/blocks/bias.md) gives maximum original frequency at least $1/(4-\varphi)-o(1)=.41982127\ldots-o(1)$. Below that threshold, large trace cells contain nearly independent lists with conditional frequencies bounded away from zero and half on the low side. A scalar example explains why this argument allows conditional frequency $1/2$ at $.425$. The [rational checks](../tensor/amplification/descent/blocks/bias.txt) passed. Independent review is pending. The unrestricted frequency bound is unchanged.

## 25 December 2026 — Multiplicity of all traces near the infimum

Suppose the true infimum satisfies $.4\le c<1/2$ and a sequence of families has maximum frequency $p\to c$ with $m\to\infty$ rows. The [new trace argument](../tensor/amplification/descent/blocks/fibres.md) selects $k\to\infty$, $k=o(\ln m)$ named points of frequency at least $c-O_c(p-c+k/\ln m)$ on which every pattern has at least $m\exp(-O_c(k))$ witnesses. For $k=o(\sqrt{\ln m})$ a second selection admits a conditional product approximation after revealing $o(\ln m)$ other bits. The [exact checks](../tensor/amplification/descent/blocks/fibres.txt) test finite counting and entropy identities. Independent review is pending. The argument leaves the value of $c$ open.

## 24 December 2026 UTC — Hexagon submissions

* [Conditional entropy](frequency/conditional/) — Under review at Hexagon
* [Noncompact extremizers](compactness/) — Under review at Hexagon
* [Tight families](equality/tight/) — Under review at Hexagon

Hexagon received the [uniform threshold revision](fc-leading/revision/) at 03:02 UTC. It is under moderator review. [Version 1](https://hexagonmath.org/2612.04927v1) remains public.

## 23 December 2026 — Conditional entropy, compactness and two revisions

* [Conditional entropy](frequency/conditional/) identifies the exact threshold for a positive proportion of entropy after all less frequent coordinates are revealed. The proportion can approach zero at the frequency infimum itself. The Das–Wu equivalence and the finite rank estimate are due to Jaime Nistal.
* [Noncompact extremizers](compactness/) answers Question 39 of Bruhn and Schaudt as printed. The sizes with an essential noncompact optimizer have lower density at least one half. Existence of a compact optimizer at every size remains open.
* [Tight families](equality/tight/) now includes the equivalence of Conjectures 2 and 3 of Kabela, Polák and Teska in Section 6. This uses all finite grounds. The van der Hout–Roos equivalence and the quantitative reduction are in the same manuscript.
* [Proposed revision of the uniform threshold paper](fc-leading/revision/) proves an error of order $n^{k-3}$ for fixed $k\ge4$. The [original version](fc-leading/) remains available.

## 23 December 2026 — Tight families and odd counterexamples

[Van der Hout and Roos](https://doi.org/10.23952/jano.8.2026.1.02) asked whether Conjectures 6.1–6.3 are each equivalent to Frankl. The [equality theorem](equality/) supplies the missing implication. A [new draft and checks](equality/tight/) give a quantitative reduction from a separating tight family other than a power set, with $m$ rows and $n$ used points, to an odd strict counterexample on $O(nm\log^2 m)$ points. The equivalence leaves the conjectures open. The quantitative argument awaits independent review.

## 23 December 2026 — Entropy with the point names visible

Suppose the true frequency infimum is $.4\le c<1/2$. Along every sequence approaching $c$, the [named-column argument](../tensor/amplification/descent/blocks/visible.md) gives fixed lists of any growing length $k=o(\ln m)$ with frequencies tending uniformly to $c$, concentrated row density and a positive conditional entropy at every step. A common weighting also limits prediction from any signal of sublinear information. The [scalar checks](../tensor/amplification/descent/blocks/visible.txt) give a threshold of $.0007$ nats when $c<.405$. This conditional result awaits independent review and does not establish independence.

## 23 December 2026 — Dense traces on distinct columns

From any universal frequency bound $d$, the [block argument](../tensor/amplification/descent/blocks/) selects $k=\lfloor\epsilon\log_2 m\rfloor$ distinct points where all but at most $m\exp(-k\epsilon^2/2)$ rows have density at least $d-\epsilon$, for $0<\epsilon<d$ and sufficiently large $m$. A single weighting gives a lower tail at all scales and works for arbitrary row laws. The [finite tests](../tensor/amplification/descent/blocks/checked.txt) cover 16,485 mixed omission moments. Independent review is pending. Neither result raises the unrestricted constant.

## 23 December 2026 — Global frequency above 0.40421396851

[Using the same entropy and minimizing index at both early clock nodes](frequency/core-margin/joint/bands/blend/) raises the proposed guarantee to $935723/2314920$, a gain above $0.00000082940$. The [core](frequency/core-margin/joint/bands/blend/checked.txt), [posterior](frequency/core-margin/joint/bands/blend/posterior-checked.txt) and [tail](frequency/core-margin/joint/bands/blend/tail.txt) checks pass. The [deletion bound](../entropy/deletion/omission/) now gives $m>1+6.21996779969n$ for distinct nonzero columns, and the [asymptotic frequency correction](../entropy/deletion/omission/rate/) has coefficient above $0.28294977$. The proofs depend on Shao and Zhou and the labelled extension. Independent review is pending.

## 23 December 2026 — Global frequency above 0.40421313910

[Moving the entropy boundaries and averaging additive surpluses](frequency/core-margin/joint/bands/clock/) raises the proposed frequency bound to $3742892/9259699$, a gain above $0.00000125138$. The [core checks](frequency/core-margin/joint/bands/clock/checked.txt) and [tail checks](frequency/core-margin/joint/bands/clock/tail.txt) cover the new comparisons. The updated [omission argument](https://github.com/long-mathematics/frankl-union-closed-sets/tree/7a6f382aa8965ace49602f00c1c6f83814d0fc83/entropy/deletion/omission/) gives $m>1+6.21992260057n$ at every size, and the [asymptotic correction](https://github.com/long-mathematics/frankl-union-closed-sets/tree/7a6f382aa8965ace49602f00c1c6f83814d0fc83/entropy/deletion/omission/rate/) has frequency coefficient above $0.28294919$. These drafts depend on the labelled extension of Shao and Zhou's argument. Independent review is pending.

## 23 December 2026 — Frequency and deletion from two trace lengths

With $b=11228676/27779183$, the [two-trace argument](https://github.com/long-mathematics/frankl-union-closed-sets/tree/2a6262bdb37569c5426ea886281a37278f4c3578/entropy/deletion/omission/rate/) gives $\liminf(p-b)\ln m/\ln\ln m\ge .70 b>.28294832$ for maximum frequency and the same correction after deletion in a counterexample. The corresponding coefficient for the ratio of sets to distinct columns exceeds $15.41891$. The [scalar checks](https://github.com/long-mathematics/frankl-union-closed-sets/blob/2a6262bdb37569c5426ea886281a37278f4c3578/entropy/deletion/omission/rate/checked.txt) cover both cases. This draft uses the labelled bound and awaits independent review. It gives no explicit cutoff or change in the global constant.

## 23 December 2026 — More than 6.21985 sets per distinct column at every size

[Revealing one omitted point](https://github.com/long-mathematics/frankl-union-closed-sets/tree/b06ea869ccdadc5bdbaeedc85c2aa8ce08f71e3c/entropy/deletion/omission/) gives $m>1+(33101014/5321831)n$ for any counterexample with $n$ distinct nonzero columns. The stronger size-dependent form permits at most 82 such columns at 521 sets. The [scalar checks](https://github.com/long-mathematics/frankl-union-closed-sets/blob/b06ea869ccdadc5bdbaeedc85c2aa8ce08f71e3c/entropy/deletion/omission/checked.txt) accompany the proof. This draft depends on the labelled frequency estimate and the earlier finite calculations and awaits independent review.

## 23 December 2026 — Global frequency above 0.40421188772

The [revised tail estimate](frequency/core-margin/joint/bands/tail/) raises the proposed global bound to $11228676/27779183$, a gain of more than $0.00000178853$. It keeps the reporting cost and the moment in the same calculation and gives the same entropy gain on the core and the tail. The [rational replay](frequency/core-margin/joint/bands/tail/checked.txt) covers all 637 moment bands. The argument uses Shao and Zhou's certificate and the earlier core calculation. Independent mathematical review is pending.

## 23 December 2026 — A linear bound at every size

For $n$ distinct nonzero incidence columns the [new deletion argument](../entropy/deletion/all-sizes/) gives $m>(93466/15341)n+1>6.0925624144n+1$ in any counterexample. A test function decreasing above twice the tilt parameter controls the deleted rows in both union experiments. The [new checks](../entropy/deletion/all-sizes/checked.txt) cover the changed short interval and large-size constants. The proof uses the 401-set, weighted-pairs and ordered entropy calculations and awaits independent review.

## 23 December 2026 — Arbitrary row laws and the exact limiting ratio

The [entropy argument](../tensor/amplification/descent/weights/masks/) allows arbitrary probability laws on the rows. It gives a [sharp relation](../tensor/amplification/descent/weights/masks/consequences.md) between maximum frequency and the limiting number of distinct columns per row. In particular the unrestricted $0.425$ goal is equivalent to a lower bound of $23/3$ on the limiting inferior of sets per distinct nonzero column in growing counterexamples. Near the true infimum, [a common high-entropy destination](../tensor/amplification/descent/weights/masks/transport.md) is reachable by moving rows upwards from either of two arbitrary dense groups. The [small checks](../tensor/amplification/descent/weights/masks/checked.txt) supplement the proof, which awaits independent review.

## 23 December 2026 — Covariance and convergence to the infimum

If the true frequency infimum $c$ is below half, the [covariance argument](../tensor/amplification/descent/orders/counts/covariance/) raises the lower bound for $\liminf (p-c)\ln m/\ln\ln m$ from $(4c/5+3/50)(1-2c)$ to $(4c/5+9/50)(1-2c)$. The same covariance matrix controls the variability of union counts and the entropy saved by predicting bits. The [rational replay](../tensor/amplification/descent/orders/counts/covariance/checked.txt) covers 160,000 parameter boxes. Independent proof review is pending. This gives no explicit finite cutoff or change to the unrestricted guarantee.

## 23 December 2026 — Transport between the two sides of a split

The [new necessary condition](../tensor/amplification/descent/orders/transport/) requires a high-entropy law on the rows hitting a set of points that can be reached by moving rows upwards from either side. It gives lower bounds on intersections with arbitrary upper events, including [finite tests](../tensor/amplification/descent/orders/transport/checked.txt) at 521 and 523 rows. The [simultaneous version](../tensor/amplification/descent/orders/transport/simultaneous.md) retains the conditional input laws after further observations. The proofs await independent review. The global frequency bound is unchanged.

## 23 December 2026 — Global frequency above 0.40421009919

The [new argument](frequency/core-margin/joint/bands/) chooses a comparison according to the uncertainty remaining after the tail shift. It also uses the greater conditional entropy of earlier coordinates in a random order. This raises the proposed unrestricted guarantee by more than $0.00000321131$ over the preceding fraction. The [supplementary replay](frequency/core-margin/joint/bands/checked.txt) covers 254,232 corners and the posterior bounds. The mathematical argument awaits independent review.

## 23 December 2026 — Global frequency above 0.40420688787

The [joint forecast comparison](frequency/core-margin/joint/) raises the proposed unrestricted bound by more than $0.00000172632$. It uses the same ordinary forecast law in the marked and unmarked experiments before minimizing. The [exact replay](frequency/core-margin/joint/checked.txt) checks 115,560 new corners and the other 75 middle strips. This draft builds on the Shao–Zhou certificate and the earlier labelled argument. Independent review is pending.

## 23 December 2026 — Failed deletions and a frequency cap

The [new entropy estimate](../tensor/decision-trees/stability/credits/) gives $2m\log_2m\le3s+e$ for total set size $s$ and $e$ pairs differing by one element. Under a frequency cap of $0.425$ it gives $\log_2 m<0.827903n$ on $n>0$ points, improving $0.829854n$. The [checks](../tensor/decision-trees/stability/credits/checked.txt) cover constants and small families. The proof awaits review and the unrestricted frequency bound is unchanged.

## 23 December 2026 — Allocations that depend on the source row

The [adaptive criterion](feedback/adaptive/) gives an exact FC threshold for all $k$-subsets of regular $(k+1)$-point blocks meeting pairwise in at most one point. The required block degree is at least $(2^k-k-1)/(k(k-1))$. The [integer verifier](feedback/adaptive/checked.txt) and [direct search](feedback/adaptive/direct.txt) also certify a six-point system beyond the previous allocation test. The proofs await independent review.

## 23 December 2026 — A local criterion exact for triples

The [restricted allocation test](feedback/links/) proves Frankl-completeness for arbitrary ranks when feasible. It is also necessary for triple systems, using the [path classification](triple-systems/). The [integer checks](feedback/links/checked.txt) cover all 17 positive systems including M3 and M4. The same argument supplies a second proof of the finite input for the uniform-family estimate below. Independent review is pending.

## 23 December 2026 — A smaller error for uniform families

The [common-extension argument](fc-tail/) gives a draft proof of $\mathrm{FC}(k,n)=\tfrac12\binom n{k-2}+O_k(n^{k-3})$ for every fixed $k\ge4$. In particular it gives the $O(n^2)$ error left open for five-sets in the [earlier paper](fc-leading/). The [replay](fc-tail/checked.txt) checks the transfer inequalities on small families and samples for the six relevant triple patterns. The general proof awaits independent review.

## 23 December 2026 — Optional blocks and entropy weights

The [new composition rule](full-conjecture/union-products/upper/blocks/) preserves one entropy inequality on every upper subfamily when a new block is available above an increasing condition. Under the stated correlation hypothesis an arbitrary $n$-row block may be used up to availability $1/(1+\sqrt n)$. The [checks](full-conjecture/union-products/upper/blocks/checked.txt) include a sequence of two conditions. The result awaits independent review and leaves the global frequency bound unchanged.

## 23 December 2026 — Finite corrections for triple paths

The [finite triple bounds](triple-offset/) force at least 3,533 members in a counterexample containing the four-triple path with single intersections and at least 6,345 for the path with a double intersection. The [integer replay](triple-offset/checked.txt) finds exact minimum contributions from rows contained in the marked support. The argument uses the sharp triple paper and awaits independent review.

## 23 December 2026 — A dual test for local allocations

The [ordered-pair inequalities](feedback/prices/) give a common system of prices that must exist for all members of a counterexample. In the other direction the local allocation bound gains an explicit positive term for minimal members. [Exact integer witnesses](feedback/prices/checked.txt) distinguish the 15 positive triple patterns covered by the local method from the two requiring stronger arguments. The general proof awaits independent review.

## 23 December 2026 — Block predictions and recent literature

The [block prediction argument](../tensor/decision-trees/prediction-moments/) gives a finite test for charging entropy to adaptive groups of coordinates. It can use the same stable families as the uniform threshold proof. The [reading notes](literature/2026-12-23.md) include a quantitative rounding argument for increasing laws and the scope of a recent obstruction to scalar entropy methods. These drafts leave the unrestricted frequency guarantee unchanged.

## 23 December 2026 — Strict abundance for minimal triples

In any of the seventeen minimal Frankl-complete triple systems, [one triple minimal among nonempty rows forces strict abundance](triple-equality/) on the support. The argument also covers increasing row probabilities. A smallest obstruction in this weighted version would have a strongly connected graph of minimal members through each point. The [equality checks](triple-equality/checked.txt) use the two new papers below and leave their submitted versions intact. The proof and replay await independent review.

## 23 December 2026 — Equality and marked frequencies

The [equality paper](equality/) proves the missing implication in Bouchard’s question by sampling fibres without replacement. The equivalence concerns all finite grounds. It leaves the unrestricted half-frequency bound open.

The [triple-systems paper](triple-systems/) gives exact infima in the seven non-FC connected cases. The five programs in its source bundle verified the positive witnesses, 471 extensions, minimality, strict bounds and constructions. The separate [uniform threshold paper](fc-leading/) answers Liu’s question for fixed $k\ge5$.

## 23 December 2026 — Sharp stability near a power set

The [distance estimate](../tensor/decision-trees/cube-distance/) gives the sharp leading term in the error when approximating families close to equality in Reimer's theorem by power sets. Combined with the marked set result, a counterexample must have twice its average size more than $0.224149$ above the binary logarithm of its cardinality. The [enumeration](../tensor/decision-trees/cube-distance/checked.txt) checks all 2,771,103 nonempty union-closed families on five labelled points. The proof awaits independent review.

## 23 December 2026 — Dense configurations on a marked set

A collection containing at least $199/300$ of a nonempty marked power set [forces an abundant point there](../density/marked/) in every union-closed extension. The draft uses Reimer's rising map, a Fourier estimate and a coloring of missing sets. The same nonempty subset of marked points works by averaging in every exterior fibre. The [exact checks](../density/marked/checked.txt) cover the constants and small examples. The proof awaits independent review. This threshold concerns the density of a subfamily and leaves the global frequency bound unchanged.

## 16 December 2026 — Four final coordinates and a 521-set lower bound

The [521-set manuscript](finite521/manuscript/README.md) uses four light points whose subsets contain no nonempty member. Choosing the final coordinates backwards lets us bound the entropy gained in their union. A single [parameter tree](finite521/replay.txt) treats all required sizes. The mathematics and computation await independent review. The general fifteen-point case remains open.

## 14 December 2026 — A proposed 511-set lower bound

The [511-set draft](finite511/README.md) first excludes failures through 600 members on [at least 25 distinct columns](finite511/columns/25/README.md). For the remaining grounds it changes the input weights and uses every omission witness to pay for the dimension in the moment bound. A [single tree](finite511/replay.txt) covers odd sizes 501–509. The proof and verification require independent review. The unrestricted 601-set bound and the fifteen-point case remain open.

## 14 December 2026 — Global frequency above 0.40420516155

The [global frequency draft](frequency/core-margin/) keeps the spare margin in Shao and Zhou's 637 tail intervals and combines it with a lower bound for independent union entropy. This gains more than $0.00000457954$ over their v1 bound. The [labelled projection inequality](frequency/core-margin/projections.md) and Reimer correction imply that at $p\le0.425$ the trace on points of frequency at most one third carries less than 39.536% of row entropy. The [numerical replay](frequency/core-margin/replay.md) uses their certificate. The entropy arguments await independent review. The unrestricted 0.425 target remains open.

## 14 December 2026 — Frequency above 0.42506 through a quadrillion members or on 60 points

The [new moment estimate](frequency/resampling/mixture/predictable/clipped/soft.md) gives $p>0.42613$ through $10^{14}$ members, a gain of $0.00092$, and $p>0.42506$ through $10^{15}$ members. The same $0.42506$ bound holds on at most 60 points by the Reimer correction below. The test keeps growing beyond its cutoff and uses pointwise information from the negative tilt. The [rational replay](frequency/resampling/mixture/predictable/clipped/soft.txt) covers 927 intervals. This computer-assisted draft depends on the ordered entropy argument and needs independent review. The unrestricted $0.425$ target remains open.

## 14 December 2026 — A frequency correction to Reimer's bound

The [entropy correction](../tensor/decision-trees/stability/) bounds the deficit in twice the average size by a sum of squared frequency gaps weighted by incidences. For maximum frequency at most $0.425$ it gives $\log_2 m<0.829854n$ on a nonempty ground. Two rows start independently and share randomness after a chosen prefix. The [exact checks](../tensor/decision-trees/stability/checked.txt) cover the constants and small instances including pairs of labelled families. The proof awaits independent review.

## 14 December 2026 — Information retained by blocks with few completions

For each block, count how many occupied rows give the same exterior trace on average. In a counterexample, group points under representatives of maximal incidence columns. The [block entropy argument](full-conjecture/union-products/block-entropy/) shows that blocks averaging fewer than four must retain at least $(161/75)(1-2p)\ln m$ nats of occupancy information given the remaining occupancy bits, where $p$ is the maximum frequency. At $p\le0.425$ this is at least 32.2% of row entropy. [Exact checks](full-conjecture/union-products/block-entropy/checked.txt) cover the scalar bounds and small compression examples. The general argument awaits review and gives no increase in the universal frequency.

## 14 December 2026 — A smaller linear term for the four-set threshold

The [four-set draft](four-sets/) gives $FC(4,n)\le1+\lfloor n^2/4+(3053/12)n\rfloor$ with unused points allowed. A weighted count through each pair cuts the light-set bound from 421 to 236 per pair. The [recursive version](four-sets/recursion.md) also certifies some five-uniform systems with a common pair. The finite certificates replay with exact arithmetic. The written argument awaits independent review and leaves the unrestricted conjecture open.

## 13 December 2026 — Frequency above 0.42521 through 100 trillion members

The [two capped moment estimates](frequency/resampling/mixture/predictable/clipped/) give $p>0.42521$ whenever $m\le10^{14}$. A change of measure relates the upper tail of the tilted union to the intersection of two uniform rows. It also controls all four posterior unions on the coordinates used by the tilt. The [rational checker](frequency/resampling/mixture/predictable/clipped/check.py) covers 812 intervals. This computer-assisted draft depends on the ordered entropy argument and needs independent review. For larger families, the [explicit formula](frequency/resampling/mixture/predictable/clipped/large.md) gives a correction with leading coefficient $b(1-b)$ on $\ln\ln m/\ln m$, including $p>0.40739$ at $10^{100}$ members. The unrestricted 0.425 target remains open.

## 13 December 2026 — Frequency above 0.40181760030

A [common coordinate order across labels](frequency/resampling/mixture/predictable/ordered.md) gives $p>2609805312/6494999995$. This gains about $0.000000114$ using a projection estimate near conditional entropy $0.625$. The [rational comparisons](frequency/resampling/mixture/predictable/ordered.txt) use the same integer table. This computer-assisted research draft awaits independent review.

## 13 December 2026 — A proposed 501-set lower bound

The [501-set draft](finite501/README.md) extends the published 401-set result through size 500 on arbitrary finite grounds. The final interval uses [Gram matrix bounds](finite501/Frankl-gram-triangles.md) and the joint entropy cost of the last two coordinates. The [verification guide](finite501/README.md#proof-and-verification-guide) links all stages and their reference logs. Independent review is needed. Excluding all families on fifteen points remains open.

## 13 December 2026 — A stronger rate from sampled counts

If $c<1/2$, the [sampled count argument](../tensor/amplification/descent/orders/counts/) gives $\liminf (p-c)\ln m/\ln\ln m\ge(4c/5+3/50)(1-2c)$. The number of sampled memberships lets us recover the full binary divergence for pairs. The [interval checks](../tensor/amplification/descent/orders/counts/checked.txt) verify the comparison against higher orders. This improves the earlier rate throughout the range of $c$ and gives no absolute finite cutoff.

## 13 December 2026 — One distribution for every union product

The [order characterization](../tensor/amplification/descent/orders/) gives one distribution of mean at most $1/c$ controlling all random families at the true infimum $c$. In particular, as $p\to c<1/2$, [the joint trace](../tensor/amplification/descent/orders/traces.md) on all points of frequency at most one third carries $o(\ln m)$ entropy. One change of row weights raises every frequency in $(1-1/\sqrt2,1/2)$ above half with entropy loss $o(\ln m)$. The [rational checks](../tensor/amplification/descent/orders/scalar.md) cover the scalar comparisons. The draft awaits independent review and leaves the uniform half bound open.

## 13 December 2026 — Frequency above 0.40181748618

The [shifted mean proof](frequency/resampling/mixture/predictable/shift.md) gives $p>13049022663/32474999500$. It uses the same pointwise certificate and [additional rational checks](frequency/resampling/mixture/predictable/shifted.txt) at a smaller omission mean. A single entropy multiplier on $[0.620,0.625]$ suffices. The gain of about $0.00000328$ also applies to the labelled trace bounds. The result is a research draft for independent review.

## 13 December 2026 — Joint rank interpolation for union tables

The [filtered table construction](../tensor/filtered-tables/) verifies the cover condition of [Vrana and Zuiddam](https://arxiv.org/abs/2611.34664) for every collection of spectral points of this model. It gives one finite optimization combining several graded ranks. On a 20-row chain the [joint bound](../tensor/filtered-tables/union.md) saves more than $0.00427$ nats over every single two-level rank test of the stated form for the entropy of the independent union. This gives a family-dependent test, with no change to the universal constant.

## 13 December 2026 — Raising many frequencies above half simultaneously

The [union trace argument](../tensor/amplification/descent/rate/lift.md) gives one increasing probability law with entropy loss at most $2(p-b)\ln(m)/b$ for any universal lower bound $b$. It raises every point whose uniform frequency is in $[(3-\sqrt5)/2,1/2)$ strictly above half. With the labelled baseline, the two-draw comparison also gives a joint projection constraint on all lower-frequency points. These results concern reweighted rows. The conjecture concerns uniform counting.

## 13 December 2026 — An improved rate at the true infimum

If the infimum $c$ of maximum frequencies is below half, [random traces with an absorbing row](../tensor/amplification/descent/rate/) give $\liminf (p-c)\ln m/\ln\ln m\ge(10c-1)(1-2c)/9$. This improves the coefficient in the [revised note](weighted-projections-20261213/infimum-revised.txt). The argument caps the exponential tilt and uses a small probability of the whole ground to handle high union orders. It requires no resampling certificate and still allows $c<1/2$.

## 13 December 2026 — A frequency bound above 0.40181420775

The [new certificate](frequency/resampling/mixture/predictable/) combines the refined information estimate at predictable coordinates with the [labelled comparison](frequency/resampling/mixture/predictable/labels.md). The research draft gives $p>43495283/108247250$ for every family with nonempty union. Its trace inequality also retains the entropy loss within each pair of fibres. The proof and numerical checks are available for independent review. The target of $0.425$ remains open.

## 13 December 2026 — Labelled resampling and the true infimum

The [research handoff](weighted-projections-20261213/README.md) records the revised true-infimum and weighted-projection manuscripts, their internal audit, sharp fixed-entropy product inequality, and numerical draft above 0.401777531457. The signal-selection repair and withdrawal of the earlier asymptotic interpretation are explicit. The general semiring claim and full Frankl conjecture remain open. The original source archive is not yet committed; the handoff contains complete extracted manuscript text.

## 13 December 2026 — Information from predictable bits

The [quadratic information bound](frequency/golden/tail.md) gives at least $0.846qe-15e^2$ nats of information about a parent from the union at a coordinate with omission probability $q$ and conditional entropy $e$ for iid parents. It strictly improves the golden-ratio term for small positive $e$. The [rational checks](frequency/golden/tail.txt) cover 57 interpolation intervals and the two unbounded ranges. The universal frequency bound is unchanged.

## 13 December 2026 — Resampling just one parent

The [fixed-parent proof](frequency/resampling/mixture/anchor/) raises the universal frequency guarantee to **$p>4634444101/11535000000>0.40177235379$**, a gain of about 0.0000918 over the ordered comparison. One row stays fixed while the other is redrawn subject to their union and a binary signal. The [new entropy inequality](frequency/resampling/mixture/anchor/fixed.md) exploits agreement on every point the fixed row omits. An [additional square](frequency/resampling/mixture/anchor/small.md) controls forecasts close to one. The [integer certificate](frequency/resampling/mixture/anchor/verified.txt) passed. This computer-assisted research draft awaits independent review. The target 0.425 remains open.

## 13 December 2026 — A sharp information bound for independent unions

For independent random sets, the [golden-ratio inequality](frequency/golden/) bounds the sum of their mutual informations with the union, retaining a projection term in the entropy bound. A single bit attains the constant. The argument allows the order of queries to depend on the union already seen, with a strict gain for a five-row family. The [rational check](frequency/golden/scalar.md) handles the scalar comparison including the equality point. The universal frequency bound is unchanged.

## 13 December 2026 — What a union can reveal about its parents

The [two-union inequality](frequency/resampling/marks/) charges for disclosing the number of parents that could still omit each point. It compares independent rows with a pair that agrees on the entire word of these indicators. For forecasts $0,a$ with mean at least $0.5983$ and $0.647\le a\le0.745$, the [rational checks](frequency/resampling/marks/checked.txt) give a positive term at every selected coordinate. Two further tests use mean $0.575$. Other coordinates can incur a cost, and the observed union can leave some indicators uncertain. This restricts the [local model](frequency/resampling/iteration/) without proving a new universal frequency.

## 13 December 2026 — A common weighting and a separator bound

A [weighting theorem](../tensor/amplification/descent/weights/) transfers any universal frequency bound to a single set of point weights valid on every upward subfamily. Its entropy form gives an additional term for differences between sorted probability lists. For a sequence approaching the true infimum with $m$ rows, any [balanced separator](../tensor/amplification/descent/weights/separators.md) of the comparability graph must have $m^{1-o(1)}$ rows. At 401 rows with the empty row and degree cap 200 the [finite test](../tensor/amplification/descent/weights/checked.txt) requires at least 13 removed rows. These structural restrictions leave the universal constant unchanged.

## 13 December 2026 — Strict frequency descent and exact regular sizes

[Frequency descent](../tensor/amplification/descent/) gives a larger family with a strictly smaller maximum whenever any used point has frequency below half. The decrease depends on the row count. Thus a sub-half infimum cannot be attained. Frankl is equivalent to the assertion that every separating family with all frequencies exactly half is a power set.

The [prescribed-size construction](../tensor/amplification/descent/sizes.md) uses Peng's regularization theorem. If Frankl fails then **every sufficiently large even size** occurs with all frequencies exactly half. Consequently, excluding infinitely many even sizes in this special case would prove the full conjecture. The [checks](../tensor/amplification/descent/checked.txt) cover the finite building blocks and 27 large arithmetic examples. These proofs await independent review.

## 13 December 2026 — A proposed 401-set lower bound

The [401-set paper](finite401/manuscript/README.md) treats arbitrary finite ground sets. In a smallest failure, every point has at least five pairs of members differing only at that point. Revealing a suitable point last lets the entropy comparison charge both endpoints of those pairs. This closes 271 parameter boxes in the upper interval. The [full replay](finite401/replay.txt) passed for the two intervals covering odd sizes 31–359 and 361–399. Deleting a minimal member handles even size 400. Independent review is needed. Hexagon received the revised manuscript as 2612.01184v6 on 13 December 2026. The [corrected verifier](finite401/weighted.py) rounds both chord endpoints up and reproduces the original counts.

## 13 December 2026 — Sharp counts for monotone maps that delete points

For an increasing map $f(X)\subseteq X$ on a fair cube, the [monotone map theorem](full-conjecture/union-products/monotone/) determines the largest possible mean number of retained points at every image size $m$. With $k=\lfloor\log_2m\rfloor$, twice this mean is at most $k-1+m/2^k$. Every upward restriction of density $d$ still reaches at least $d\,2^{2\mathbb E|f|}$ outputs. This strengthens the pivotal-generator bound and allows restrictions on the selected generators. The [integer checks](full-conjecture/union-products/monotone/checked.txt) cover every map through four points. Applying the result to arbitrary uniform rows remains open.

## 13 December 2026 — A frequency bound from ordered forecasts

The [ordered resampling proof](frequency/resampling/mixture/ordered/) gives a universal frequency strictly above **0.40168055558**, an increase of about 0.00000420 over the Gram comparison. A new [projection inequality](frequency/resampling/mixture/ordered/projection.md) shows that certain runs of conditional probabilities require entropy to remain in later coordinates. Applying it in two entropy ranges permits the [integer certificate](frequency/resampling/mixture/ordered/verified.txt) to use a smaller omission probability. This computer-assisted draft awaits independent review. The target 0.425 remains open.

## 13 December 2026 — Entropy on rows and omission witnesses

An [entropy allocation theorem](../tensor/decision-trees/moments/) assigns a common set of point weights that respects every projection entropy of both a random row and its omission witness. For increasing row laws each weight is at least twice the probability of marking the point and at most twice the point frequency. A consequence for every $m$-row family is $\sum_A z^{|A|}\le m^{\log_2(1+z)}$ for $0<z<1$, with equality only for a cube. The [checks](../tensor/decision-trees/moments/checked.txt) include 158,688 comparisons of projection costs. Obtaining a weighted mean point frequency of at least half remains open.

## 13 December 2026 — Sharp bounds on the whole list of member sizes

The [rank theorem](../tensor/decision-trees/ranks/) compares sorted sizes entry by entry with the extremal families of Balla, Bollobás and Eccles. One example for each row count simultaneously maximizes the number of members of size at most $t$ for every $t$. Sharp versions also hold for prescribed union size and for separating families. A joint inequality limits how many small rows can have short omission witnesses. The [integer checks](../tensor/decision-trees/ranks/checked.txt) cover all families on five points and those with at most eight rows on six points. The proof uses Frankl's skew two families theorem and Kruskal–Katona.

## 13 December 2026 — Matching by a single union

A [determinant identity](../tensor/union-matching/) matches complements of an upward family back to the family by adding one generator each, with prescribed usage counts. It gives an inequality on every Boolean interval and a [sharp average frequency](../tensor/union-matching/cores.md) for any prescribed common core, allowing arbitrary overlaps of the remaining sets. The [checks](../tensor/union-matching/checked.txt) cover 278 polynomial determinants and 867,825 interval inequalities.

This also bounds the number of small sets through **each** designated point at frequency at most 0.425. For fixed $k\ge4$ the sharp order is $n^{\lfloor k/4\rfloor-1}$ on $n$ such points. In particular the degree is bounded independently of $n$ for $4\le k\le7$. As in the counting theorem below, the examples use unrestricted exterior points.

## 12 December 2026 — Sharp counts on points of frequency at most 0.425

For fixed $k\ge4$, the [local counting theorem](frequency/local-counts/) gives order **$n^{\lfloor k/4\rfloor}$** for the largest possible number of $k$-sets contained in $n$ designated points of frequency at most $0.425$. The exponent is the same throughout $2/5<p<4/9$. Weighted block filling also gives a finite inequality on disjoint sets after deleting an arbitrary common set of coordinates. The [integer checks](frequency/local-counts/checked.txt) include 288,422 finite comparisons and four matching constructions. The examples have abundant points outside the designated set.

For four-sets the maximum at $0.425$ is exactly $\lfloor n/4\rfloor$. [Two intersecting four-sets](frequency/local-counts/two-fours.md) force a point of their union above $63/143$. The sharp infima for intersections of sizes two and three are $107/235$ and $5/11$. An [integer search](frequency/local-counts/two_fours.txt) classifies all 55 equality families needed to prove strictness.

## 12 December 2026 — What repeated resampling can prove locally

[Iterated resampling](frequency/resampling/iteration/) accounts for the entropy of a tree of posterior copies with any fixed selections of at least two rows. Two forecast laws put opposite demands on the same selections. In this local relaxation the frequency threshold is below **0.411078** even at arbitrary finite depth, or below **0.403991** if the initial bits are conditionally independent. The [rational checks](frequency/resampling/iteration/checked.txt) include the growth comparison at 0.425. These restrictions leave open methods using information across coordinates.

## 12 December 2026 — Charging for feedback across a whole row

The [whole-row comparison](frequency/resampling/whole-row/) couples exact copies of the input by scaling a Gram matrix of random masks. At frequency 0.425 it gives entropy growth if the cost of approximating the row law by a thinned mask is below 0.016291 bits per point. On a uniform 640-point test law the [verified gain](frequency/resampling/whole-row/checked.txt) exceeds 4.848632 bits. The example fails union closure. For an actual union-closed family a correction in (4) charges for missing smaller rows. The needed approximation bound is open.

A [sharper test](frequency/resampling/whole-row/closure.md) normalizes the random union channel by its probability of staying in the family. The exact addition probability cutoff for detecting every failure depends on the most balanced bipartition. The [integer check](frequency/resampling/whole-row/closure.txt) covers every nonempty family on four points. At frequency 0.425 a cyclic interval law defeats every subset in the independent thinning test, though a different positive semidefinite coupling gains one bit.

## 12 December 2026 — Gram matrices raise the universal frequency bound

The [resampling draft](frequency/resampling/mixture/gram/) gives **$p>0.4016763556$** with no size or generator restriction. It uses two Gram matrices, one to compare the experiments and one whose average under independent forecasts is a squared norm. The [integer replay](frequency/resampling/mixture/gram/verified.txt) covers 104,963,546 pairs of rectangles. The proof awaits independent review.

A [two-value forecast test](frequency/resampling/mixture/gram/limits.md) bounds the fixed local method below 0.40244 after dilution. With arbitrary weights on cross-unions and exchangeable posterior draws charged their conditional dependence, the ceiling is 0.41277 for prices at least three quarters. The test allows the common record to reveal the unordered forecasts. These limits concern the proof method. [Rational checks](frequency/resampling/mixture/gram/limits.txt)

## 12 December 2026 — A common weighting for all upper subfamilies

A [convex quadratic formulation](full-conjecture/union-products/upper/) makes Frankl equivalent to finding one point weighting and one function of subfamily size. A constant function works for distributive lattices with an arbitrary final increasing condition on a new point. Products and upper restrictions preserve the property. The [integer check](full-conjecture/union-products/upper/checked.txt) covers 4,455 upper subfamilies on four points.

A [separate perturbation](full-conjecture/union-products/dispersion/) strictly improves the optimized entropy comparison whenever an atom has nonuniform row probabilities, preserving every mean frequency. It gives a stronger equivalent inequality with an explicit correction and [475 arithmetic checks](full-conjecture/union-products/dispersion/checked.txt). The correction vanishes for uniform atoms.

## 12 December 2026 — Testing all splits against the same distribution

The [balanced reduction](full-conjecture/union-products/partners/) gives a simultaneous test for every partition of every family in an extremal violation. A related test applies inside any smallest counterexample. The [exact certificate](full-conjecture/union-products/partners/checked.txt) excludes a weaker system on four points. A [five-point example](full-conjecture/union-products/partners/#5-where-weaker-tests-fail) passes that weaker test and fails once balance is used. It has abundant points.

## 12 December 2026 — Products of cubes with optional points

The [optional point theorem](full-conjecture/union-products/optional/) proves the averaged product inequality for arbitrary mixtures of blocks with free bits and one additional bit allowed by any increasing condition. The two inputs can group their points differently. A single cube with an extra top row also admits a comparison with any union-closed partner. The [integer replay](full-conjecture/union-products/optional/checked.txt) includes 82,215 weighted pairs and 19,836 comparisons with arbitrary partners.

## 12 December 2026 — Predicting bits of a union-closed family

A [decision-tree entropy inequality](../tensor/decision-trees/) has two proofs, one matching rows and one using a tensor Gram determinant. It rules out the earlier 53,315-row example with no marked coordinates and a gap of over 0.4 bit per row. A different nonclosed family passes the whole-family entropy bound for every adaptive tree. The [integer checks](../tensor/decision-trees/checked.txt) include 29,754 constructions of omission witnesses.

## 12 December 2026 — At least thirteen generators

The [twelve-generator extension](full-conjecture/generator-masks/twelve.md) combines the 203-set bound, the three-occurrence result of Mira-Cult/math and the graph restriction argument. Counting three omissions and maximizing coverage by a pair of witness masks reduces the search to [785,018,663 node visits](full-conjecture/generator-masks/quick.txt) with no survivor. The new minimum concerns nonempty union-irreducible generators, with no upper bound on their sizes.

## 12 December 2026 — A forest bound for the sign determinant

The [column correlation argument](../tensor/marked-omissions/forest/) lowers the sum of the largest minimal omission witness sizes at 245 rows on fifteen points from 971 to **964** in a normalized minimum. Each witness may be chosen separately. The proof gives a general weighted forest inequality for cube edges and a determinant bound for square submatrices of a Walsh matrix. [Integer replay](../tensor/marked-omissions/forest/checked.txt)

## 12 December 2026 — Tracking the point labels in the algebra

The [normal form criterion](full-conjecture/normal-forms/) gives an abundant point under a connectivity condition on the minimal relations. A second test counts which letters each reduction could remove. It succeeds on all [1,339,662 reduced labelled examples on five points](full-conjecture/normal-forms/checked.txt). [Two six-point families](full-conjecture/normal-forms/README.md#dependence-on-the-order) show why the order can matter. For a normalized fifteen-point minimum of size 245, [canonical omission witnesses](full-conjecture/normal-forms/ranks.txt) have total size at most 900, forcing at least 945 distinct sets in the boundary count. The [sign determinant bound](../tensor/marked-omissions/) treats a separate optimization over the largest minimal witnesses.

## 12 December 2026 — All restrictions with at most two generators per point

[Grouping comparable generators](full-conjecture/union-products/graph-restrictions/pendants/) removes the last neighbor condition in the graph proof. If a restriction keeps at least half the rows and each retained point lies in at most two of its generators, some point occurs in at least half the whole family. The proof uses the entropy remaining after accounting for contained generators. It includes [22 new rational comparisons](full-conjecture/union-products/graph-restrictions/pendants/checked.txt). In a counterexample, omitting **any** point must leave a point in at least three surviving generators.

## 12 December 2026 — Fewer blocks in the two-family reduction

A [comparison on four positions](full-conjecture/union-products/affine/) controls every larger union product. For a suitably prepared list of $t$ families the construction can use $80t^2(t-1)$ blocks in place of $t!$ before final repetition. There is also a deterministic polynomial construction. For 16 positions with nine active entries the [explicit design](full-conjecture/union-products/affine/check.py) uses 5,760 blocks and passes all 65,536 subset checks. The reduction would turn a strict violation of the averaged inequality into a counterexample. No violation is known.

## 12 December 2026 — A counterexample needs at least 203 sets

The [203-set paper](finite203/manuscript/README.md) was submitted as a revision of [Hexagon v4](https://hexagonmath.org/2612.01184v4). On sixteen or more columns a quadratic tilt gives an entropy comparison sharpened by a triangle test. On fifteen columns 150 additional certificates cover the twelve odd sizes from 179 to 201. The [replay](finite203/README.md) includes both evaluations of each retained margin.

The [companion notes](finite203/companions/README.md) cover maximum-degree multiplicity, finite frequency and the fifteen-point problem. They are separate research drafts. The general three-maximum case in a smallest failure and the unconditional sixteen-point bound remain open.

## 12 December 2026 — A limit on the determinant approach

The [binary affine construction](../density/determinant-obstruction/README.md) disproves the proposed inequality $\Delta\ge N^{N-2d}$ even on a separating, point-transitive family. A sequence has every frequency tending to half from above and normalized determinant loss tending to a constant greater than 0.14. The [arithmetic replay](../density/determinant-obstruction/checked.txt) checks the explicit 14,400-point example by bounds and a smaller 646-row family by enumeration. The example has abundant points. Frankl’s conjecture remains open.

## 12 December 2026 — Reading generators in random order

The [forced-bit proof](full-conjecture/union-products/graph-restrictions/forced/) lowers the three-neighbor condition below to **two**. This excludes every large restriction with pairwise incomparable generators in which each point belongs to at most two generators. The information that a previously read vertex still needs support saves entropy at the supporting vertex. All [46 rational comparisons](full-conjecture/union-products/graph-restrictions/forced/checked.txt) pass. The grouped proof above handles a generator contained in one neighbor.

## 12 December 2026 — Restrictions with at least three neighbors

The [graph restriction theorem](full-conjecture/union-products/graph-restrictions/README.md) excludes a restriction retaining at least half the family if each point belongs to at most two generators and every generator without a private point meets at least three others. This works for arbitrarily many generators even if the fraction of distinct unions tends to zero. Counting deletions that leave a single vertex unsupported gives the extra saving. A [rational calculation](full-conjecture/union-products/graph-restrictions/check.py) verifies twelve entropy comparisons. The later arguments above handle unmarked vertices of degree one or two.

## 12 December 2026 — Two first-pair laws give frequency above 0.4016611

The [two-experiment proof](frequency/resampling/mixture/proof.md) combines independent rows with a pair whose joint law stays positive semidefinite. This lets one transfer a lower bound between the experiments at every coordinate. The draft gives **$p>0.4016611$** for every family with nonempty union. It passes the 0.40162 obstruction for the independent first-pair method by changing the first-pair law. The [replay](frequency/resampling/mixture/README.md) checks 104,963,546 pairs of rectangles across the experiments. The mathematics still awaits independent review.

## 12 December 2026 — Aligning the repeated pairs

The [matrix-scaling argument](frequency/resampling/alignment.md) pays for dependence between two pairs conditional on the common union. With unequal weights on the four cross-unions it gives a positive entropy contribution whenever the forecasts belong to $\{0,0.643\}$ and their mean is at least 0.598. This covers the forecast pattern of Mira’s local obstruction, including its mean of 0.59838. The [rational check](frequency/resampling/flags.py) covers all ten comparisons. This does not yet give 0.402 for unrestricted families.

## 12 December 2026 — Frequency above 0.4015606

The [new universal draft](frequency/resampling/proof.md) reweights the two unions in [Mira's resampling proof](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/paper/paper.tex). It raises the stated guarantee from 0.4010002 to **0.4015606** without a family-size hypothesis. At $\kappa=0.763$, the proof uses more closely spaced trial values and preserves earlier comparisons when adjusting the planes. The [integer verification](frequency/resampling/README.md) covers 461,448 low-entropy corner comparisons and 47,733,952 pairs of rectangles. The proof relies on Mira's analytic lemmas and awaits independent review.

## 12 December 2026 — At least twelve generators

The [incidence-mask proof](full-conjecture/generator-masks/README.md) excludes every system of at most eleven generators, independently of the lower bounds on family size and ground size. An injection forces at least three masks to cover the indices sharing a point with any one generator. Counting unions of masks then bounds the number of possible continuations. [Two implementations](full-conjecture/generator-masks/README.md#6-replay) found no survivors in 45 parameter cases. The argument is a research draft awaiting independent review.

## 12 December 2026 — Empty high traces

The [graph proof](restrictions/degree-two/README.md) establishes the strict half bound when every point of a large restriction belongs to at most two generators. A joint entropy estimate at a leaf allows unequal weights on intersecting generators. The proof partitions a graph into stars, pairs and odd cycles, then uses their joint distribution under fair independent bits. A variance estimate covers scores on at least 30 vertices. The [integer replay](restrictions/degree-two/scores.txt) covers 16,858 smaller profiles and a separate [mixed case](restrictions/degree-two/README.md#8-an-extension-to-mixed-components). The general antichain problem remains open.

## 12 December 2026 — Comparable generators and antichains

The [comparable-generator draft](restrictions/comparable/README.md) proves $a<2^{g-1}$ even for a single comparison and excludes equality. The [antichain draft](restrictions/antichains/README.md) gives $a<(59/100)2^g$ using additional entropy from private points. The two cases cover all large restrictions. With eight generators the ceilings are 127 and 151, respectively. The [restriction index](restrictions/README.md) gives the consequences and checks.

For the strict half bound, retain only points incident with three or more generators in each generator's trace. Section 12 allows two exceptional generators per component and a more general fractional allocation. Sections 13–15 cover classes of repeated traces. The general antichain case remains open.

## 12 December 2026 — A strict five-eighths bound

The [ordered entropy calculation](restrictions/five-eighths.md) strengthens the two-thirds draft below. A restriction keeping at least half of a strict counterexample has $a<(5/8)2^g$ rows for $g$ generators. [One strict containment](restrictions/comparisons.md) gives $a<(21/40)2^g$, and two or more give $a\le 2^{g-1}$. The later [strict half proof](restrictions/comparable/README.md) settles all containments. [Proofs and reproduction](restrictions/README.md)

A [conditional construction](restrictions/vanishing-fraction.md) starts from any counterexample and produces connected single-point omissions with $g\to\infty$ and $a/2^g$ bounded away from zero. Thus even a uniform $o(2^g)$ bound for those omissions would prove Frankl.

## 12 December 2026 — Repeated selections and large restrictions

The [restriction draft](restrictions/README.md) uses the entropy of repeated selections to adjust the generator packing. In a strict counterexample, every restriction retaining at least half the family has fewer than $(2/3)2^g$ rows for $g$ generators. At least two order ideals are missing from the generator representation. [Proof](restrictions/frankl-restrictions.pdf) · [Checks](restrictions/README.md#replay)

The [height-seven calculation with a triple](restrictions/height_triple.md) reduces the upper bounds to 11,017 sets and 162 columns. The [size-179 calculation](restrictions/finite179.md) excludes five-set separations in certain branches on 18–22 columns. The lower bounds of 179 and 199 are unchanged.

## 12 December 2026 — A draft lower bound of 179 sets

The [179-set manuscript](finite179/manuscript/README.md) extends [Hexagon v3](https://hexagonmath.org/2612.01184v3) and appeared as [Hexagon v4](https://hexagonmath.org/2612.01184v4). It counts ordered pairs in principal ideals and uses 1,201 retained certificates for the nine additional odd sizes. A counterexample with 178 members would yield one with 177 by minimal deletion.

The [replay guide](finite179/README.md) explains the [marked-output correction](finite179/notes/MARKED-OUTPUTS.md) to intermediate calculations and the 42 replacement cases. The correction leaves the v3 proof unchanged.

## 12 December 2026 — Splitting one family in the two-family formulation

The [one-sided split criterion](full-conjecture/union-products/splits.md) gives the exact range in which two layer sizes and the minimum size in the absent layer guarantee the entropy comparison against every partner. Explicit union-closed examples show the two requirements are individually necessary. These examples concern the proof step only.

A separate [stable split](full-conjecture/union-products/splits.md#5-a-necessary-ordered-decomposition-in-a-smallest-counterexample) partitions any smallest counterexample by the first selected point present. The resulting layers must still violate the averaged product inequality. [Arithmetic and small-family checks](full-conjecture/union-products/split_checks.txt) passed. The positive layers need not support another stable split. The argument awaits independent review.

The [two-coordinate descent](full-conjecture/union-products/traces.md) lets us erase any chosen point and a suitable partner in a smallest counterexample, yielding a distribution on at most four families on two fewer points that violates the averaged inequality. The [realization theorem and triple example](full-conjecture/union-products/traces.md#4-exact-realization-of-trace-proportions-with-all-products-full) show why negative pair correlations alone do not guarantee a third erasure. The example has abundant exterior points. [Exact checks](full-conjecture/union-products/trace_checks.txt)

## 12 December 2026 — Fewer than $2^{32}$ nonempty members at height seven

A [weighted count of short generating lists](full-conjecture/entropy-cubes/trimming.md) brings the previous $2^{80}$ cutoff down to $2^{32}$, including families without a triple. Removing low ranks from the input improves the frequency inequality while keeping all original rows available as outputs. A long line in the complementary family forces almost half the inputs to share that line, which saves two steps in the partition for those rows.

The [rational checks](full-conjecture/entropy-cubes/trimming_checks.txt) cover 541 pieces of the two probability simplices and three tables of stopping thresholds. Height seven remains open. The argument needs independent review.

The [bound for overlapping subfamilies](full-conjecture/entropy-cubes/profiles.md) applies at all heights. At height seven with at least $2^{29}$ nonempty members, every five distinct columns in a counterexample must include a pair omitted together at least a fifth of the time. Every such pair has complementary closure of rank at most three. [Checks](full-conjecture/entropy-cubes/profile_checks.txt)

## 12 December 2026 — Height seven with a three-element member

A [count using lines and local column classes](feedback/triple-lines.md) bounds a strict counterexample containing a triple at height seven by **20,737 members and 303 distinct nonzero columns**. Some exterior point would be omitted by at most 289 nonempty members disjoint from the triple. The [previous rank argument](feedback/triple-rank.md) gave limits of 129,457 members, 1,882 columns and 1,799 omissions.

The [exact checks](feedback/triple_lines_checks.txt) cover 423 pairs of nested trace families, 116,220 small parameter cases and 853 rectangles of normalized parameters. The proof uses the earlier affine omission bound. The remaining cases with a triple and the case without triples are open. The draft needs independent review.

## 12 December 2026 — Sampling rows to find a frequent point

The [sampling theorem](full-conjecture/samples/) gives an equivalent form of Frankl's conjecture. From an odd-sized family of $m\ge3$ rows draw $\lceil\log_2 m\rceil$ without replacement. The largest **whole-family** degree of a point varying in the sample should average at least $m/2$.

A [split by one point](full-conjecture/samples/split.md) proves the two-row inequality for every distributive lattice represented by a union-closed family. Equality requires a Boolean cube after deleting constant and repeated columns.

The two-row inequality also passed a [six-point census](full-conjecture/samples/pairs.txt). All 876 equality cases on six labelled points with full union and at least two rows reduce to full cubes after removing constant and repeated columns. The unrestricted pair inequality remains open. The proof and computation need independent review.

## 12 December 2026 — Completing traces after projection

The [three-point completion theorem](full-conjecture/projection/ideals.md) removes the generator restriction at an exterior degree gap of six. In a projection losing at least seven rows from a smallest unrestricted counterexample, if three points are at half and none above, a fourth point must be within five degrees of half, provided an exterior point exists. The [replay](full-conjecture/projection/ideals_checks.txt) covers all 64 labelled patterns. Only two patterns up to relabelling survive the local test at gap four. The draft needs independent review.

The [pair-product refinement](full-conjecture/projection/pair-products.md) limits projections with three distinct half-frequency columns, exterior degree gap at least four and at least seven rows lost from a smallest unrestricted counterexample. If two pair traces have rows that cannot be obtained from their singleton traces, one must have exactly one such row and the other at least two. The [checks](full-conjecture/projection/products_checks.txt) include 42,796 choices of deletion prefixes and 9,480 balanced deletions.

For a family containing the empty member with at least four points, the [three-point descent](full-conjecture/projection/three.md) gives a **smaller** strict counterexample when three distinct columns are at half, all other degrees are at least four below half, and one of the three never occurs without at least one of the others. It uses no condition on the generators. [Local replay](full-conjecture/projection/three_checks.txt)

The [trace completion theorem](full-conjecture/projection/completion.md) turns a weak half-frequency bound on $k$ marked points into a strict counterexample with at most $2^k-1$ extra members, given the stated exterior degree gap and generator condition. For two marks no generator assumption is needed.

In a smallest unrestricted counterexample, a direction with exactly five complete edges now forces a complementary pair closure of rank at least **five**. For a minimum restricted to height seven there is a [separate chain condition](full-conjecture/projection/completion.md#5-if-minimality-is-restricted-to-height-seven), since completion can increase height. The [replay](full-conjecture/projection/completion_checks.txt) checked 13,268 completion steps through four points. The argument needs independent review.

## 11 December 2026 — Fewer than $2^{80}$ nonempty members at height seven

The [collision and rank argument](full-conjecture/entropy-cubes/collision.md) reduces the earlier exponent of 360 to 80. Two independent inputs need a class label only when they land in the same class. For rows at adjacent ranks, counting their common neighbors also shows that the union almost always has strictly fewer steps left above it than either input.

The [rational checks](full-conjecture/entropy-cubes/collision_checks.txt) verify the constants and test the counting rules on all 2,479 nonempty union-closed families of nonempty subsets of four labelled points. For growing height the new leading coefficient of $h2^h$ in the bound on $\log_2 m$ is $0.263/(2\ln 2)$, down from $1/2$. Height seven remains open. The draft needs independent review.

## 11 December 2026 — Exact search for projection certificates

A strict failure of the [projection rate test](full-conjecture/union-products/rate-search.md) has a rational certificate using at most $n-1$ priced projections on $n$ points. The [exact solver](full-conjecture/union-products/rate_search.py) verifies the best score and produces an upper certificate that can be checked separately.

The [finite replay](full-conjecture/union-products/search_checks.txt) found no violation among 31,015 nonuniform laws on three or four points in the stated mass ranges, or among all 2,771,103 uniform laws on five labelled points. The 674 uniform equality cases become full cubes after removing constants and repeated columns. The unrestricted search remains open and the draft needs independent review.

## 11 December 2026 — Sharp growth rates for projections and union products

A [product rate theorem](full-conjecture/union-products/product-rates.md) determines the smallest possible exponent for the number of projected unions after thinning Cartesian powers while preserving union closure and losing only a subexponential factor in probability. One construction attains all projection and product rates simultaneously. The converse allows arbitrary deletions under the stated cost bound.

The resulting [two equivalent formulations of Frankl](full-conjecture/union-products/rate-equivalence.md) apply to increasing probability weights and can give tighter constraints than the earlier log cardinalities. The [integer checks](full-conjecture/union-products/rate_checks.txt) find a strict improvement in 52,436 of 79,344 labelled four-point family and projection cases. The draft needs independent review. Proving either equivalent inequality in full is still open.

## 11 December 2026 — An obstruction to the proposed upper bound

The [permutation construction](full-conjecture/union-products/conditional-obstruction.md) disproves the general nested projection inequality. For independent uniform members $X,Y$, the ratio $H(X\cup Y\mid Y)/\ln |F|$ can exceed the largest point frequency $p$. Even its excess over half divided by $p-1/2$ is unbounded as $p$ approaches half from above.

The construction limits how many empty coordinates are allowed in each product. This keeps the family union-closed and reduces projection sizes. The [replay](full-conjecture/union-products/obstruction_checks.txt) checks the margins with rational arithmetic and verifies the product identities on a 1,249-row illustration. The examples have abundant points, so Frankl remains open. The proof draft needs independent review.

## 11 December 2026 — Nested projections with one exceptional point

The [conditional entropy inequality](full-conjecture/union-products/one-exception.md) holds in arbitrary dimension if all but one point can be added freely to every row. Equality requires a full cube after deleting constant points. Ordinary abundance already follows in this class by pairing. The argument gives an explicit correction for missing additions in any family. The [integer replay](full-conjecture/union-products/exception_checks.txt) includes all 28,223 nonempty families obtained from two upward-closed layers on four base points. The proof draft needs independent review.

## 11 December 2026 — Conditional entropy and upper interval counts

The [conditional union entropy bound](full-conjecture/union-products/conditional.md) strengthens the earlier superset count using joint frequencies. It gives necessary inequalities for individual upper and lower interval sizes, and a minimum-cut method to compute the correction for dependence.

A proposed upper bound using nested projections would imply Frankl. The [integer replay](full-conjecture/union-products/conditional_checks.txt) verifies it on all 2,771,103 nonempty union-closed families on five labelled points. All 674 equality cases reduce to Boolean cubes after removing constants and repetitions. A stronger test using all projection constraints fails from six points onward. The [subsequent construction](full-conjecture/union-products/conditional-obstruction.md) also disproves the nested bound in general.

## 11 December 2026 — How much does a repeated support cost?

For any fixed number of designated blocks with a common frequency cap, a [finite optimization](full-conjecture/union-products/local-exponents.md) gives the sharp growth exponent for the family size in terms of the multiplicity of that exact support. The [values through five blocks](full-conjecture/union-products/local-values.md) include $5/4$ for five blocks at caps in $(3/8,2/5]$. The [replay](full-conjecture/union-products/local_checks.txt) checks eleven constructions and 153,136 finite product inequalities. This draft needs independent review.

At cap $1/2$, three designated blocks force quadratic growth. From four blocks onward linear growth is possible when the other blocks are unrestricted. The constructions have abundant exterior points. To push the triple argument further we need to use additional information, such as the deficiencies of the exterior blocks.

## 11 December 2026 — Nine maximal incidence columns

The [nine-block proof](full-conjecture/union-products/nine-general.md) now covers all families with at most **nine distinct maximal incidence columns**, including rows meeting just three of those columns. Equivalently every partition into at most nine blocks has a block meeting at least half the rows. The number of subordinate columns and the family size are unrestricted.

Two estimates cover the remaining losses. The [distinct supports](full-conjecture/union-products/nine-support-score.md) have total score at least $-31$, and [repeated triples](full-conjecture/union-products/nine-triples.md) force enough larger rows even when a four-block support can only use shorter exterior traces. The proof uses the [fourteen-point theorem](../entropy/finite/fourteen/) to require at least six partial values. The [new replay](full-conjecture/union-products/nine_general_checks.txt) checks the counts and examples separately from that input. The proof draft needs independent review. Ten maximal columns and the unrestricted case remain open.

## 11 December 2026 — Nine blocks with minimum support four

The [nine-block argument](full-conjecture/union-products/nine-blocks.md) proves Frankl with nine distinct maximal incidence columns if every nonempty row meets at least four of them. A deficit at a four-block support forces enough larger rows to cover it, even after accounting for different supports using the same partial blocks. The [checks](full-conjecture/union-products/nine_checks.txt) include 16,734 downsets, 8,733 collections of four-coordinate rows and three union-closed examples with exact multiplicities. The proof is independent of the checks and needs independent review.

The case left by this initial calculation has a row meeting exactly three maximal columns. This condition concerns the maximal columns only. Such a row can contain many other points.

## 11 December 2026 — Repeated supports on triples of blocks

For any number of blocks, the [square count](full-conjecture/union-products/triple-multiplicity.md) applies to **every repeated triple support**, even when some rows avoid the triple. Include the empty member and suppose every nonempty member meets at least three blocks. If a triple of blocks is the exact support of $t$ rows and each of those blocks meets strictly fewer than half the rows, then
$$
 m\ge 4t^2+6t^{4/3}+2t+1.
$$
For $t\ge2$ the triple also forces at least $t^2$ rows meeting five or more blocks. These lower bounds on larger rows add across different triples. The [tests](full-conjecture/union-products/multiplicity_checks.txt) cover seven examples and 32,265 pointwise inequalities. This draft needs independent review and leaves open the corresponding problem for four-block supports.

## 11 December 2026 — Eight maximal incidence columns

The [eight-block proof](full-conjecture/union-products/eight-blocks.md) shows that every partition of the ground into at most eight blocks has a block meeting at least half the rows. Consequently Frankl holds when there are at most **eight distinct maximal incidence columns**, with any number of subordinate columns. This counts columns maximal under inclusion, a different parameter from the total of 15 in the fixed-ground calculation. [Earlier work on seven minimal parents](https://github.com/Asaka-Astronage/frankl-union-closed/blob/main/MINIMAL-PARENTS-7.md) uses the equivalent parent parameter.

In the normalized family, a triple of blocks meeting every nonempty support forces at least the square of its multiplicity in larger rows with exactly those three partial blocks. Counting by partial blocks separates these contributions. The [exact replay](full-conjecture/union-products/eight_checks.txt) includes all 2,129,920 graphs in the one-partial-block calculation and 34,299 compression tests. The counting proof is independent of the software. Nine blocks introduce negative contributions from four-element supports. The draft needs independent review.

## 11 December 2026 — A bound using only maximal incidence columns

If $b$ counts distinct columns maximal under inclusion of their row supports, the [rank argument](full-conjecture/union-products/support-rank.md) bounds the number of members of a counterexample by $2^{b(b+1)}$. It applies to any partition into $b$ blocks each meeting at most half the rows. The [exact replay](full-conjecture/union-products/support_checks.txt) checks 74,729 family and partition cases. This gives a finite reduction at each fixed count of maximal columns. It does not give a practical enumeration at all such counts.

A [polytope description](full-conjecture/union-products/restriction-profiles.md) characterizes the limiting normalized log sizes of all restrictions to unions of given blocks, allowing the blocks to grow. The [sharp fractional packing constant](full-conjecture/union-products/restriction-packing.md) for log restriction sizes is $\mathrm e$. A 383-member example rules out constant one. These statements concern restrictions, which differ from projections. The proofs and software need independent review.

## 11 December 2026 — Two arbitrary chains

The [grid argument](full-conjecture/union-products/two-chains.md) proves the weighted change inequality for two arbitrary chains of nested choices. This establishes the averaged inequality for arbitrary mixtures of chains and families with private points for their generators. The proof compares the minima of the rows and columns of a grid closed under coordinatewise maximum. It allows repeated levels and arbitrary intersections across the two chains.

The [integer replay](full-conjecture/union-products/two_chain_checks.txt) checks 192,303 grid families and 130,385 direct pairs of chains. The argument is a draft for independent review. It leaves open the inequality for general products of three or more interacting chains and the unrestricted conjecture.

## 11 December 2026 — One chain alongside binary generators

The [chain extension](full-conjecture/union-products/chain.md) counts changes between consecutive levels of an arbitrary chain together with all pivotal binary choices. A change between levels $s-1$ and $s$ receives weight $\ln((s+1)/s)$. The result proves the averaged inequality for mixtures of private-point families augmented by one fixed chain. The [integer replay](full-conjecture/union-products/chain_checks.txt) checks 99,953 closed grids and 46,656 direct lists. The proof needs independent review. The subsequent two-chain proof above handles pairs of chains.

## 11 December 2026 — Large-block restrictions up to 49.5 percent

The [weighted rising argument](full-conjecture/union-products/tilt.md) improves the previous 47 percent threshold. Include the empty member and restrict to a subground retaining at least half the family. Suppose the restriction consists of unions of whole blocks and contains every union of at least $k$ of the $n$ blocks. Then Frankl holds under any of the following bounds.

| $n$ at least | 1,000 | 2,000 | 5,000 | 50,000 |
| --- | ---: | ---: | ---: | ---: |
| $k/n$ at most | 49% | 49.2% | 49.4% | 49.5% |

The proof counts an interval with weights depending on the number of incomplete blocks. The [rational replay](full-conjecture/union-products/tilt_checks.txt) checks 48 endpoints. This draft needs independent review. The half threshold is still open.

## 11 December 2026 — How many generators can change the union?

For any list of sets, choose each independently with probability one half. The [pivotal-generator bound](full-conjecture/union-products/pivotal.md) gives
$$
 \mathbb E\#\{\text{choices whose reversal changes the union}\}
 \le\log_2\#\{\text{distinct unions}\}.
$$
The proof compares a uniform subset of the ground with a uniform member of a union-closed family enlarged inside its fibre. It gives an equality classification and a [bound for stable families](full-conjecture/union-products/pivotal.md#2-comparing-a-uniform-cube-with-a-uniform-family). The [exact replay](full-conjecture/union-products/pivotal_checks.txt) tests every split of every union-closed family containing the empty row through five points.

The [marker argument](full-conjecture/union-products/markers.md) proves the averaged inequality for mixtures of families with private points for all their generators, allowing arbitrary overlaps and different fixed rows. The distinction between uniform generator selections and uniform distinct unions remains a barrier to a general proof. These drafts need independent review.

## 11 December 2026 — Products with overlapping generators

The [sunflower argument](full-conjecture/union-products/sunflowers.md) extends the two-family bound to generators with a common core and **at least 16 disjoint petals**. The other family can be any nonempty union-closed family. The proof uses a quantitative consequence of near equality in the block rising bound. It allows arbitrary sizes of the core and petals.

For mixtures of different sunflowers, a [separate counting argument](full-conjecture/union-products/sunflower-pairs.md) allows both sides to charge their cores. The [integer replay](full-conjecture/union-products/sunflower_checks.txt) checks small core traces and bipartite overlap patterns, including the case of hidden petals on just one side. These drafts need independent review. The general inequality remains open.

## 11 December 2026 — A block version of the rising argument

For **$n\ge1000$ blocks and $k\le0.47n$**, the [block rising map](full-conjecture/union-products/rising.md) proves Frankl when a restriction retaining at least half the family consists of unions of these blocks and contains every union of at least $k$ blocks. The proof uses union closure to go beyond a [counterexample at $k/n=0.446$](full-conjecture/union-products/shadows.md#5-why-union-closure-matters-beyond-the-threshold) to a relaxation that requires only stability.

The same proof gives a [two-family inequality](full-conjecture/union-products/rising.md#2-a-union-product-with-one-family-generated-by-disjoint-sets) in arbitrary dimension when one family consists of all unions of disjoint blocks. The other can be any union-closed family. The [integer replay](full-conjecture/union-products/rise_checks.txt) tests the map on all ordered partitions and union-closed families through four points. This draft needs independent review.

## 11 December 2026 — Three equivalent forms of the full conjecture

The [new reduction](full-conjecture/union-products/equivalence.md) gives an equivalent inequality for two independent draws $A,B$ from the same law on nonempty union-closed families. If $p$ is the largest **mean** point frequency, then the proposed inequality is
$$
 \mathbb E\log|A\vee B|\ge2(1-p)\,\mathbb E\log|A|.
$$
The product $A\vee B$ consists of all distinct unions of a row of $A$ and a row of $B$. The proof shows how a strict violation would give an ordinary counterexample.

The [projection formulation](full-conjecture/union-products/equivalence.md#4-an-equivalent-condition-on-the-projections-of-one-family) uses a linear program on the projection sizes and point frequencies of just one family. The [local formulation](full-conjecture/union-products/equivalence.md#5-the-local-question-with-two-stable-families) uses the pairwise unions of two independent stable families. Each is equivalent to Frankl. The [small checks](full-conjecture/union-products/ensemble_checks.txt) verify examples of the construction and 4,959 projection certificates. The equivalences are drafts for independent review and the general inequalities remain unproved.

## 11 December 2026 — A linear threshold and a limit of projection arguments

The [layer comparison](full-conjecture/union-products/shadows.md) improves the previous exponential threshold to **$n\ge\lceil16k/7\rceil+6$ blocks**. Suppose restricting to a subground keeps at least half the family, including the empty member. If the restriction consists of whole blocks and contains every union of at least $k$ blocks, the entire family satisfies Frankl under this bound. For $k=3$ the direct test needs only **nine blocks**, down from 21.

The [exact checks](full-conjecture/union-products/shadow_checks.txt) include a counterexample to a relaxation of the local comparison. With only stability under adjoining the restriction, the comparison can fail even for $k/n=0.446$. The auxiliary families in the example are not union-closed. This leaves the original comparison and Frankl's conjecture unresolved. The proofs and software need independent review.

## 11 December 2026 — Restrictions containing all large unions of blocks

A [projection count](full-conjecture/union-products/dense.md) proves Frankl when a restriction retaining at least half the family consists of unions of whole blocks and contains **every union of at least three blocks** out of $n\ge21$. Members outside the restriction may split any blocks. More generally, for every $k\ge3$ the proof works with all unions of at least $k$ blocks once $n\ge2(k-1)(4^{k-2}+1)+1$.

The proof bounds how many rows of an arbitrary stable family can have a specified collection of full blocks. This settles the local comparison for an [infinite class](full-conjecture/union-products/dense.md#6-why-the-other-tests-leave-cases-here) on which both the generator packing and ordering tests are insufficient. The [numerical replay](full-conjecture/union-products/dense_checks.txt) uses only integers and fractions. The argument needs independent review.

## 11 December 2026 — Distributive restrictions

Frankl holds if all the members contained in some subground form a **distributive lattice** under inclusion and account for at least half the family, with the empty member included. The [proof](full-conjecture/union-products/ideals.md) allows the intersection of two members to be absent. It assigns weights by revealing the omission of one generator at a time.

After avoiding any point in a strict counterexample, the same six-or-more-generator component below must therefore contain a generator covered by a union of generators **none of which contains it**. For each ordering, two generator omissions must become negatively correlated under a specified conditioning. The [integer checks](full-conjecture/union-products/ideal_checks.txt) illustrate how far this test reaches beyond distributive lattices. This draft needs independent review.

## 11 December 2026 — Accounting for overlaps of forced rows

The [two-generator inequality](full-conjecture/union-products/overlap.md) raises the required component to **six generators** spanning at least seven points. For every point avoided in a strict counterexample there must be such a component among the remaining generators. At least **one quarter** of the selections of generators in that component must repeat unions. More generally this holds whenever restricting to a subground keeps at least half the members, with the empty set included.

The fraction bound is analytic and applies to arbitrarily many generators. For incomparable generators the fraction must exceed 26 percent. The [integer replay](full-conjecture/union-products/overlap_checks.txt) for the generator minimum checks all 9,321,321 five-generator patterns. A [separate count](full-conjecture/union-products/orbit_check.py) by permutation averaging gives the same number. These are draft results for independent review. The general comparison remains open.

## 11 December 2026 — Generator overlaps after restricting the family

The [component comparison](full-conjecture/union-products/transfer.md) strengthens the seven-point restriction. After avoiding **any** point of a counterexample, there must be one connected component spanning at least seven points, with **at least five generators**, in which some generator has no private point. A private point belongs to just that generator within the component. There is no bound on the size of the individual generators.

The private-point proof gives a [lower bound on repeated unions](full-conjecture/union-products/transfer.md#3-counting-repeated-unions) in terms of the degree of the avoided point. The [four-generator replay](full-conjecture/union-products/four_checks.txt) uses integer arithmetic on 875 four-generator patterns and 133,142 cases in one remaining path calculation. No optimization software is needed to replay it.

The possible generalization compares the number of members of a family with the geometric mean size of families stable under adjoining its members. The [precise implication](full-conjecture/union-products/transfer.md#1-a-local-question-sufficient-for-frankl) would suffice for the full conjecture. Its general validity is open. The deductions and finite calculations need independent review.

## 11 December 2026 — Splitting the family at a point

In any strict counterexample, for **each** point $x$ the generators avoiding $x$ must have a connected component spanning at least **seven points**, where generators are joined when they intersect. The [proof](full-conjecture/union-products/components.md) allows arbitrary structure among the sets containing $x$. It applies to any restriction to a subground that keeps at least half the members after including the empty member. The [six-point check](full-conjecture/union-products/component_checks.txt) classifies 271,993,251 local systems. The ten exceptional cases split into two disjoint triples.

A [second result](full-conjecture/union-products/) bounds the number of distinct unions formed by choosing one set from each of two union-closed families. It covers all pairs on up to five points and compatible Cartesian products in arbitrary dimension. It gives a numerical test on projection counts. The [integer replay](full-conjecture/union-products/checks.txt) passed 42,739,482,736 comparisons. The proposed rule for choosing the weights [fails on ten points](full-conjecture/union-products/#3-two-limitations-of-the-rule). That example has abundant points. Both proofs need independent review.

## 11 December 2026 — Sharper height bounds

The [new height proof](full-conjecture/entropy-cubes/adaptive.md) lowers the upper bound at height seven from $2^{3164}$ to **fewer than $2^{360}$ nonempty members**. The argument varies the frequency threshold after each step down a chain. In the last two steps, two distinct omission patterns can overlap on at most one row. The [rational checks](full-conjecture/entropy-cubes/adaptive_checks.txt) verify the numerical constants and test the entropy calculation on small families. Height seven remains open.

At growing height $h$ the bound for the number $m$ of nonempty members becomes $\log_2 m\le(1/2+o(1))h2^h$. Even the [mean number of strict steps available above a row](full-conjecture/entropy-cubes/adaptive.md#6-bounding-only-the-mean-chain-length) must be at least $\log_2\ln m-\log_2\log_2\ln m-O(1)$ in any sequence of growing counterexamples. The estimates are mathematical drafts for review.

## 11 December 2026 — Erasing many points at once

Suppose every projection onto a proper nonempty subset of points satisfies Frankl after identifying equal rows. In a counterexample with this minimality property, the [simultaneous projection bound](full-conjecture/projection/simultaneous.md) gives
$$
a^4<3564\,m^3(\log_2 m)^4\ln(4n),
$$
where $a$ is the smallest orbit of points under permutations preserving the family. When every orbit contains a positive fraction of the $n$ points, this requires $m=\Omega(n^{4/3}/(\ln n)^{5/3})$ members. The finite version also locates a small orbit among the points close to half frequency.

The argument bounds the error from adding the degree changes of single erasures. It gives [one set of weights](full-conjecture/projection/simultaneous.md#4-a-common-weight-vector) that obstructs many erasures simultaneously, even without symmetry. Concentration of these weights on just a few points is still a barrier. The [exact tests](full-conjecture/projection/simultaneous_checks.txt) cover 73,428 projections and 10,974 weighted checks. The general estimates are draft proofs for review.

## 11 December 2026 — What five directional edges would force

In a smallest normalized counterexample, deleting a point must merge at least five pairs of rows. The [new projection argument](full-conjecture/projection/five-edges.md) determines what happens at five. The five lower members have a common bottom, a second member above it, two incomparable extensions, and their union. The bottom is the largest member omitting two specific points and has at least four strict steps above it. Under the 151-member input it contains at least six points.

Thus if a normalized minimum has complementary pair ranks at most three, deleting any point merges at least **six** pairs. With ranks at most four, five pairs imply that the projection has **exactly two** points at half frequency. The latter applies to a counterexample minimized under the height-seven bound. The [checks](full-conjecture/projection/five_edge_checks.txt) include all 65,536 choices of distinct incidence patterns on five bases with a designated top. The unrestricted five-edge case remains open.

## 11 December 2026 — A finite reduction at every fixed height

The [new argument](full-conjecture/entropy-cubes/cutoff.md) gives a positive limiting frequency gap **above half** for bounded height. It even suffices to bound the average number of strict steps available above a uniformly random member. In any growing sequence of strict counterexamples this mean must be at least $(1-o(1))\log_2\ln m$.

At height seven, the first calculation gave [fewer than $2^{3164}$ nonempty members](full-conjecture/entropy-cubes/cutoff.md#a-smaller-cutoff-at-height-seven). Identifying equal columns makes the remaining problem finite. This range is too large for direct enumeration and height seven remains open. The [replay](full-conjecture/entropy-cubes/cutoff_checks.txt) checks the exponent by rational arithmetic and tests the construction on 4,642 small families. The proof needs independent review.

The proof charges each undecided absence to a strict step down a chain. It then partitions the input into classes in which every active point occurs frequently. When two independent samples fall in the same class, the sum of union-bit entropies conditioned on both input histories admits a stronger bound.

A [separate projection estimate](full-conjecture/entropy-cubes/supersets.md) forces more than $m^{3/2}$ ordered comparable pairs in a strict counterexample. If $m\le6n+1$, it gives at least $m^{8/5}/3$. The chain argument also gives $m\bar r\ge(2-o(1))n\ln m$ when the mean number $\bar r$ of strict steps is $o(\ln m)$.

**Limit of the entropy method.** The [tournament construction](full-conjecture/entropy-cubes/tournaments.md) shows that the order $\log\log m$ for necessary height is sharp when the law on members can have entropy deficit $O((\ln\ln m)^2)$. It uses cyclic orientations of triples of binary vectors. The [examples](full-conjecture/entropy-cubes/tournament_checks.txt) have strict majority points under uniform counting, while another law with full support on the very same rows puts every point below half. The question for uniform members remains open.

## 11 December 2026 — Generators, projection and height

**Generators.** The [five-generator argument](full-conjecture/five/) gives an abundant point for any number of designated triples together with five additional sets of arbitrary size. With designated triples the point can be found on their union. For at least three triples the result holds even if arbitrarily many other generators have traces generated by five fixed masks. The proof combines [local transfers](full-conjecture/five/replay.txt) with a check of [1,385,552 exterior partitions](full-conjecture/five/endgame.txt). It does not assume a numerical lower bound on counterexample size.

**Descent.** In a smallest counterexample with exactly three maximum-degree points, erasing those three leaves [at least 32 missing traces](full-conjecture/deletion-transport/replacements.md) over nonempty bases. The proof tries to replace the three marked coordinates with fewer coordinates, preserving union closure and strict deficiency. The [replay](full-conjecture/deletion-transport/replacement_checks.txt) passed 10,421 replacement certificates and leaves eleven profiles at equality. No assertion of realizability is made.

**Height seven.** The [new transfer](height/five-lines.md) covers pair closures of rank two on up to five points. The [local theorem](height/local-lines.md) requires size restrictions only in certain configurations involving the intersections of lower covers. The general case remains open.

**Asymptotic restriction.** The [Boolean cube argument](full-conjecture/entropy-cubes/) combines entropy and projections. If $h$ is nonempty height and $R=\ln m/(1+h)\to\infty$, any sequence of strict counterexamples satisfies
$$
\liminf\frac{m}{n\log_2 R}\ge 1 .
$$
Thus at fixed height a counterexample sequence cannot have bounded $m/n$. The [average version](full-conjecture/entropy-cubes/extensions.md) replaces the longest chain by the mean number of independent additions available above a row. For example if $m\le6n+1$, the number of ordered comparable pairs would have to be $\Omega(m^{1+.0195\ln 2})$. The [proof](full-conjecture/entropy-cubes/asymptotic.md) does not rely on the separate [conditional calculation](full-conjecture/entropy-cubes/transfer.md) adapting Yang and Zhang's comparisons to nonuniform laws. We have not verified those external comparisons or their full applicability to nonuniform laws. The numerical frequency improvement in that note remains conditional.

**Further work.** The equality cases in the replacement calculation need constraints on which projected bases contain one another. The entropy argument needs a way to use the forced cubes when height is comparable to $\ln m$ or larger. For six additional generators the five-mask theorem forces every additional slot to meet the combined support of any union of triple components containing at least three triples.

## 11 December 2026 — Testing a route to the full conjecture

The [three-coordinate transfer question](full-conjecture/deletion-transport/tight.md) is equivalent to Frankl. This corrects our earlier assessment. From any hypothetical counterexample we could construct arbitrarily large ones with exactly three maximum-degree points, every generator meeting at most one of them, all co-singletons present and even the smallest nonempty member growing linearly with family size.

**Minimality changes the question.** Delete those three points from each row of a smallest counterexample with exactly three maximum-degree points. Over each distinct nonempty result, count which of the eight possible ways to restore the three points are missing. The [projection argument](full-conjecture/deletion-transport/tight.md#a-gap-for-the-exact-three-case) forces at least 18 missing choices in total. The constructed families have zero. The argument also applies with a modified bound to subsets of tight points meeting each generator at most once. The [checks](full-conjecture/deletion-transport/tight_checks.txt) cover 11,290 projections. The [replacement calculation](full-conjecture/deletion-transport/replacements.md) above continues from 18 to 32.

## 11 December 2026 — Fifteen columns through 198 members

The [fifteen-column continuation](fifteen199/README.md) proposes a minimum of **199 members** on this ground. A counterexample with at most 198 members would therefore need **at least 16 distinct nonzero columns**. The [144 new integer certificates](fifteen199/replay.txt) passed, as did the [25 disjoint-support proof checks](fifteen199/avoidance.txt). The third-largest degree on fifteen columns would have to be at least 99.

Several disjoint triples can now constrain the same rank model. Each pair of different rows that differ only inside one triple can be charged to just that triple. The [diagnostic](fifteen199/audit.txt) evaluated the resulting inequalities on 65 generated families. In the most difficult 195-member cases, reserving two leaves in the column order improved the entropy score from 929 to 1180. At size 197, counting discrepancies between two leaves of different stars improved the comparable score from 941 to 1442. The triple-prefix test from the universal proof then finished the remaining one-triple cases.

**Remaining question.** To prove a universal minimum of sixteen columns we still need to exclude fifteen-column families of size 199 or larger. The current disjoint-triple reduction holds through 230. Beyond that, overlapping triples need their own treatment.

### Triple isolation at all sizes

The new [support argument](feedback/triple-support.md) removes the family-size cutoff for triple isolation under stable compression. It bounds the number of exterior projections that can occur without a disjoint member at their base. Before compression, every other triple is contained in the original triple together with the union of its disjoint members. The [proportional omission bound](feedback/triple-support.md#a-proportional-omission-bound) shows that each exterior point is absent from more than one thirteenth of the disjoint members. Combined with four-point avoidance, this forces **four nested nonempty members disjoint from a given triple** in every counterexample. At height seven, on any ground, their union must fill the entire exterior. Every pair inside the triple then has its complement in the family.

The [Lean-checked H1 result at Left to Solve](https://lefttosolve.com/p/wp-frankl-conjecture.R1.H1) gives an external formal reference for the initial singleton and two-point exclusion. Its [parent reduction](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/wp-frankl-conjecture.R1.lean) leaves H2 for families without either kind of member. Our finite exclusions concern part of H2. No formal verification of the new size or height proofs is claimed.

## 11 December 2026 — A lower bound of 161 sets

The [161-set manuscript](finite161/manuscript/frankl161.pdf) was submitted as a revision of [Hexagon v2](https://hexagonmath.org/2612.01184v2). The [universal calculation](finite161/README.md) closes all remaining branches at 159 members. Deleting a minimal member then excludes 160. Every counterexample would have at least **161 members** and at least **three distinct columns of degree 80 or more**. The [36 additional integer certificates](finite161/replay.txt) passed. The mathematical reductions still need independent review.

Three ideas made the difference. On seven points we count all the unions forced by the triples and fours. For a triple in the family we reveal its three columns together. Either their entropy rules out the candidate or their possible joint counts constrain the rank equations. A [direct convolution check](finite161/audit.txt) reproduced all six tables. In the remaining 19-column case without triples we retain the empty member's weight even after other rows can share its projected history.

### First stage at 159 sets

The [new draft](finite159/README.md) extends the [151-set argument](../entropy/finite/universal-frontier/universal151/README.md). Under the stated inputs, every union-closed family with nonempty union and at most **158 distinct members** has an element in at least half its members. Count the empty set when present. On at most 17 distinct nonzero incidence columns, the exclusion goes through 160 members.

**What changed.** If a member admits several partitions into two disjoint members, points that stay together in every partition form blocks. Taking unions of opposite sides forces the complement of each block inside the member. Counting the ordered pairs that produce these unions sharpens the entropy bound. On eight points, 25 minimal profiles suffice. [Proof of the counting rules](finite159/proof.md#3-complementary-partitions) · [Independent table check](finite159/logs/audit.txt)

**What was checked.** The [integer replay](finite159/logs/extension.txt) covers 132 exclusions at sizes 151–157, 54 further certificates at size 159 and 96 degree-cap certificates with 359 scalar cases. MOSEK proposed certificates. Verification uses Python integers and C++ enumeration and requires no optimization solver. Both [upstream replays](../entropy/finite/universal-frontier/universal151/certificates/README.md) passed. The written reductions, including the ground-size and local configuration inputs, still warrant independent review.

### Cases closed by the second stage

It suffices to eliminate 159 members. Deleting a minimal member of a 160-member counterexample would leave a counterexample of size 159. Minimize first the family size, then the number of distinct nonzero columns, and stabilize the column order. A triple here means a three-element member of this representative.

| Columns | Triple counts still possible | Additional restriction |
| ---: | --- | --- |
| 18 | 0, 1, 2, 3 | Three triples require a strict comparison between two columns. |
| 19 | 0, 1, 2 | |
| 20 | 0, 1 | |

The [first checker](finite159/verify.py) stops at exactly these cases. The [second checker](finite161/verify.py) generates all their missing obligations.

### Feedback and degree bounds

The size exclusion implies that a maximum degree of at most D permits at most twice D members for D up to 78. This forces more edges in the next coordinate projections. Feeding those edges into the entropy calculation gives [upper bounds through degree 85](finite159/README.md#consequences-for-degree-caps). The 161-set continuation improves the bound at degree 79 to 158. The maximum frequency is strictly above 49% through 169 members and strictly above 48% through 179 members. The third-largest degree among distinct columns in any counterexample is at least 80.

The [earlier feedback package](feedback/README.md) contains the directional edge proof and first cap table. Its [saturation calculations at 151](feedback/saturation151/README.md) document which weaker relaxations still allowed feasible profiles.

### Height seven

The [six-level proof](height/frankl-height-six.tex) treats families with at most six nonempty members in a longest strict chain. The [seven-level manuscript](height/frankl-height-seven.tex) proves the next case when the graph of pairs whose complements are absent has maximum degree at most three. A [second seven-level argument](height/seven-lines.md) covers every family where all pair closures have rank two and at most four points. This permits a point to belong to arbitrarily many exceptional pairs. The proof counts all replacements of a generator and uses distinct lines to control the size of the intersection of the lower covers. The [arithmetic checks](height/checks_transfer.txt) passed. The unrestricted seven-level case remains open.

The [new projection test](finite159/height.md) forces at least three strict steps above every member of size at most seven. The [witness checker](finite159/height_filter.py) works directly with the original rows after identifying equal columns. It implements the obstruction in Proposition 6 of the six-level manuscript. A witness is necessary and may also occur in families satisfying Frankl’s conjecture. The finite size proof uses neither height manuscript.

### Other directions

The [generator argument](potential-capacity/polynomial/) covers triples with at most four additional generators of arbitrary size. The [deletion and union transport note](full-conjecture/deletion-transport/README.md) identifies two open structural questions involving three tight columns and entropy-preserving couplings. The [generator refinements](../generators/two-laws/refinements/README.md) give exact calculations for further regular linear systems.

## Research by topic

[Back to the latest entries](#ongoing-research-on-frankls-conjecture) · [Main results and verification](../RESULTS.md)

### Maximal columns

The [nine-block proof](full-conjecture/union-products/nine-general.md) shows that a counterexample needs **at least ten distinct maximal incidence columns**, allowing any number of other columns. A column is maximal if the rows containing its point form no proper subset of another column. This draft uses the [fourteen-point theorem](../entropy/finite/fourteen/) and needs independent review.

### Union products and entropy

The [Gram matrix extension](frequency/resampling/mixture/gram/) gives a universal lower bound above 0.4016763556. [Base proof](frequency/resampling/mixture/proof.md) · [Certificate](frequency/resampling/mixture/gram/weights.txt) · [Verifier](frequency/resampling/mixture/check.cpp)

The [product rate theorem](full-conjecture/union-products/product-rates.md) yields [two equivalent entropy tests](full-conjecture/union-products/rate-equivalence.md). The [two-family reduction](full-conjecture/union-products/equivalence.md) gives three equivalent formulations of Frankl's conjecture, including a linear program using the projection sizes and point frequencies of one family. The [pivotal-generator bound](full-conjecture/union-products/pivotal.md) counts choices that can change the union, and the [two-chain proof](full-conjecture/union-products/two-chains.md) covers arbitrary mixtures of chains and families whose generators have private points. The unrestricted inequalities remain open.

### Generators

For each point of a counterexample, the generators avoiding that point must have [a component with at least six generators spanning at least seven points](full-conjecture/union-products/overlap.md). Generators are joined when they intersect. The [ordered entropy bound](restrictions/README.md) forces more than three eighths of the selections in a failing component to repeat unions.

The [five-generator proof](full-conjecture/five/) covers any number of triples and at most **five further sets of arbitrary size**. When there is a designated triple, an abundant point lies on the designated triples. With three or more triples, even arbitrarily many further generators are allowed if their traces on the triple support can all be generated by five masks. The six-generator extension remains open. [Earlier capacity argument](potential-capacity/polynomial/) · [Other approaches](full-conjecture/)

### Height and deletion

The [height bound](full-conjecture/entropy-cubes/collision.md) gives an explicit upper limit at **every fixed height**. At height seven a counterexample would have [fewer than $2^{32}$ nonempty members](full-conjecture/entropy-cubes/trimming.md), with [at most 11,017 members if a triple occurs](restrictions/height_triple.md). In a smallest counterexample with exactly three points of maximum degree, erasing them must leave [at least 32 missing traces](full-conjecture/deletion-transport/replacements.md) over nonempty projected sets.

### Density

The proposed first-level Fourier correction to Ellis–Leader holds for **every subset of the seven-cube**, with strict inequality below half density when the singleton correction is positive. It also holds on the eight-cube whenever that correction is positive, and for all functions of at most six independent binary linear forms in any dimension. [Seven-cube proof and higher-dimensional bounds](../density/b-correction/seven/) For an unrestricted proof, deleting the empty member would give the strictness needed for Frankl at density one third. The established general threshold is 17/48. [Exact enumeration, structural cases and the one-third reduction](../density/b-correction/) · [Rooted-shadow constraints below one third](../density/b-correction/shadow/)

At cube density **at least one third**, Frankl’s conjecture holds if any two incidence columns are comparable, or if every ground-point orbit under the automorphism group has size at least 12. A counterexample in the remaining density interval must contain every co-singleton and have more than $2^n/384$ members containing $j$ and omitting $i$ for each ordered pair $i\ne j$. For point-transitive families the threshold is at most **19/60**, using the fourteen-point theorem. [Proofs, checks and consequences for counterexample searches](../density/one-third/)

### Other structural approaches

A separate trace argument classifies the sizes of two disjoint members that force an abundant point on their union if every generator partially meeting either also meets the other. The projection and entropy arguments give restrictions for arbitrary families, with explicit examples showing where the proposed proof steps fail. [Two-member classification](full-conjecture/paired-members/) · [Projection and tight columns](full-conjecture/projection/) · [Coupled unions and entropy](full-conjecture/entropy/)

The [deletion and global union transport note](full-conjecture/deletion-transport/) develops exact dual prices for collective irreducible deletion and constrained union couplings. A rounding obstruction and an almost-closed layer example (with missing-union probability below $4\cdot10^{-17}$ at 10,000 coordinates, but extensive optimized entropy gain) show why generic rounding and typical sampled closure are insufficient. The [three-coordinate transfer question](full-conjecture/deletion-transport/tight.md) turns out to be equivalent to Frankl. The new projection test uses minimality to separate this question from the case of a smallest counterexample. The note also compares quotient, multivariate degree-cap, exact consistency, graph-switching and random-walk approaches.
