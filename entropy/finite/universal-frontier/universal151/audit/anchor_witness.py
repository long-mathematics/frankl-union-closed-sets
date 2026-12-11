"""Evaluate the 18/19-point anchor inequalities on directly materialized families.

Run python3 -B anchor_witness.py. This checks the inner exporter's anchor-specific
linear constraints on small examples for each placement. The test families are
not 149-member counterexamples; their total degree need not obey the caps of
that branch. The fixed degree-budget inequalities and the older rank and entropy
model are outside this check. The script does not require an optimization solver.
"""
from collections import Counter
from pathlib import Path
from unittest.mock import patch
import gzip
import json
import random
import sys

INNER = Path(__file__).resolve().parent.parent / "inner"
sys.path.insert(0, str(INNER))
import model


def marked_source(*sources):
    """Extract the actual inequalities from the generator passed to the exporter."""
    for source in sources:
        if getattr(getattr(source, "gi_code", None), "co_name", None) == "marked_rows":
            return source
    return ()


def compare(n, fixed, original_marks, inequalities, trial):
    top = (1 << n) - 1
    four = [s for s in fixed if s.bit_count() == 4]
    blocks = [top]
    for anchor in four:
        blocks = [b for v in blocks for b in (v & anchor, v & ~anchor) if b]

    rng = random.Random(714 + n + 100*trial + sum(fixed))
    seeds = list(four)
    for _ in range(3):
        seeds.append(sum(1 << i for i in rng.sample(range(n), rng.choice((5, 6, 7)))))
    family = {0}
    for seed in seeds:
        family |= {a | seed for a in family}
    family.update(original_marks)
    residual = family - {0, *original_marks}
    if any((a | b) not in family for a in family for b in family):
        raise ValueError("Test family is not closed")

    counts = Counter()
    for a in residual:
        counts[("pair-quad", *((a & v).bit_count() for v in blocks))] += 1
        for b in residual:
            if a.bit_count() <= b.bit_count():
                counts[model.g.rank.k(a.bit_count(), b.bit_count(), (a | b).bit_count())] += 1
        for b in original_marks + fixed:
            counts[model.g.rank.W(a.bit_count(), b.bit_count(), (a | b).bit_count())] += 1

    checked = 0
    for terms, bound in inequalities:
        # The two global degree budgets per block are the only multi-shape
        # rows with nonzero constant. Single-shape individual capacities stay in.
        if len(terms) > 1 and bound and all(k[0] == "pair-quad" for k, _ in terms):
            continue
        lhs = sum(counts[k] * weight for k, weight in terms)
        if lhs > bound:
            raise ValueError(f"Invalid cut at n={n}, anchors={four}, trial={trial}: {lhs} > {bound}")
        checked += 1
    return checked


def verify():
    counts = Counter()

    def inspect(path, n, m, rows, **kwargs):
        marks = kwargs["mark_masks"]
        original = marks[:n+1]
        fixed = marks[n+1:]
        if len(set(original)) != n+1 or not fixed:
            raise ValueError("Missing antichain marks or prescribed four-sets")
        inequalities = list(rows)
        for trial in range(3):
            counts["inequalities"] += compare(n, fixed, original, inequalities, trial)
            counts["families"] += 1
        counts["leaves"] += 1

    with gzip.open(INNER / "runs.json.gz", "rt") as f:
        records = json.load(f)
    # Connect to the same export routine that generated the model, while
    # substituting direct row evaluation for the unrelated full SDP export.
    with (patch.object(model, "chain", marked_source),
          patch.object(model.g, "group_rows", return_value=({}, None)),
          patch.object(model.g, "write_conic_model", inspect)):
        for row in records:
            if row["overlap"] >= 0:
                model.export(None, row["n"], row["overlap"], 4 if row["fourth"] else 3, 147-row["n"],
                             row["third"] or None, row["fourth"] or None, edges=bool(row["fourth"]))
    if (counts["leaves"], counts["families"], counts["inequalities"]) != (87, 261, 3763002):
        raise ValueError(f"Unexpected inventory: {counts}")
    return counts


if __name__ == "__main__":
    print(dict(verify()))
