# Full-kernel Bellman inequality draft

Contents:

- `main.tex` -- LaTeX manuscript
- `main.pdf` -- compiled manuscript
- `references.bib` -- bibliography
- `AUDIT.md` -- adversarial audit report
- `verify_full_kernel.py` -- standard-library interval verifier
- `verifier_output.txt` -- successful verifier output
- `verifier_sha256.txt` -- verifier checksum

Reproduce with:

```bash
python3 verify_full_kernel.py
pdflatex main.tex
biber main
pdflatex main.tex
pdflatex main.tex
```
