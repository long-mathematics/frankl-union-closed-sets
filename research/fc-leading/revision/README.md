# Sharp leading constants for Frankl-complete uniform families

Christopher D. Long. [Revised manuscript](main.pdf) · [LaTeX](main.tex) · [Original version](https://hexagonmath.org/2612.04927v1) · [Research log](../../ongoing.md)

Hexagon received the [revised source ZIP](revision-source.zip) on 24 December 2026 at 03:02 UTC. It compiled successfully and is under moderator review. Version 1 and its verification materials are preserved [one directory up](../). For each fixed $k\ge4$ the revised estimate is

$$
\mathrm{FC}(k,n)=\tfrac12\binom n{k-2}+O_k(n^{k-3}).
$$

The new Lemma 5 counts failed destinations, with one-point extensions sufficing for the entire argument. The [research note](../../fc-tail/) gives the more general two-point calculation. The proof keeps the original pattern weights. At each destination the collected missing marks need only unite correctly with the pattern and the slice. Closure among the marks themselves is unnecessary. Peeling the remaining tails shows that a nonempty remainder would force the empty set to pass a test it necessarily fails.

This resolves the quadratic-error question for $k=5$ in the last paragraph of v1. The leading constant was already in v1. The coefficient of the linear term for four-sets is still open. The question concerns a specified support in union-closed extensions.

Run from this directory with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB anc/verify.py | diff -u anc/replay.log -
python3 -IB anc/audit_checks.py | diff -u anc/audit.log -
python3 -IB anc/extensions.py | diff -u anc/extensions.log -
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The verifier, consistency checks, integer certificates and their two logs are unchanged from the v1 archive. The additional transfer tests include small exhaustive and seeded cases. They check counting steps and do not substitute for the proof. No optimizer is needed.
