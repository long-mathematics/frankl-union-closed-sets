# Sharp leading constants for Frankl-complete uniform families

Christopher D. Long, 20 December 2026. [Paper](fc-leading.pdf) · [pdfLaTeX source](main.tex) · [Audit](audit.md)

For fixed $k\ge4$ the manuscript proves the computer-assisted estimate
$$
\mathrm{FC}(k,n)=\tfrac12\binom{n}{k-2}+O_k(n^{k-2-\delta_k}),
\qquad \delta_k=\left(\prod_{j=1}^{k-4}m_j\right)^{-1},\quad m_1=20,\quad m_{j+1}=3m_j^2+1.
$$
This gives $1/[2(k-2)!]$ for the limit asked about in [Liu, Section 7](https://hexagonmath.org/2612.04284v2). In particular the five-set threshold is $n^3/12+O(n^{59/20})$. The next coefficient is open. The result concerns forcing an abundant element in a specified support.

The [revision submitted on 24 December 2026](revision/) improves the error to $O_k(n^{k-3})$ by counting common extensions. It is under review at Hexagon. The files in this directory and the estimates above describe version 1.

## Hexagon

Submitted 20 December 2026 at 16:04 UTC and published as [2612.04927v1](https://hexagonmath.org/2612.04927v1). [Deposited source ZIP](fc-leading-hexagon.zip) · [Submission record](../hexagon-submissions.json). The ZIP contains main.tex and the verification materials in anc/. Run `python3 anc/verify.py` and `python3 anc/audit_checks.py` from the expanded archive root.

## Reproduce

From this directory with Python 3.10 or later, assertions enabled, run

    python3 verify.py
    python3 audit_checks.py
    pdflatex -halt-on-error main.tex
    pdflatex -halt-on-error main.tex

Compare [replay.txt](replay.txt) and [audit-log.txt](audit-log.txt). The standalone archive includes the same data next to the checker. In a repository checkout they are in [the four-set directory](../four-sets/certificates.json). An independent implementation of the original finite replay can be run with `python3 ../four-sets/verify.py` from this directory in the repository. The additional rows 17–21 of the original file are unused here.

The article links to the pinned [checker revision](https://github.com/long-mathematics/frankl-union-closed-sets/tree/232167876069eda4acdf6b30efffe4952cdd2911/research/fc-leading). No optimization solver is required. The written argument has been audited internally and awaits external review.
