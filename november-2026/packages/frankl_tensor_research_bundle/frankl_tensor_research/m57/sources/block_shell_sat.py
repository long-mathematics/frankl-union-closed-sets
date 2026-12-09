#!/usr/bin/env python3
"""Generalized exact complement blocks for the first two candidate shells.

M57 uses L13,R15,S15,T14. The CLI retains legacy defaults; use build()
with explicit neither_side for the second shell. No M55 frequency band
is transferred. All output rows and intersections remain explicit.

The real instance has 11 ordinary coordinates plus a critical pair x,y.
Complement blocks (absence bits x,y) have sizes 13,14,14,14.  The 00 block
is empty, the 11 principal downsets of a naturally labelled poset, and Q.
Every pairwise intersection is required to match an actual output row.

The builder is parameterized for a known Boolean-family sanity instance.
No generator-count restriction, symmetry group, or conjectural equality
classification is imposed. A timeout is UNKNOWN, not UNSAT.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import multiprocessing as mp
from pathlib import Path
import time

from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Cadical195


BLOCK_BITS = {"L": 0, "R": 2, "S": 1, "T": 3}
BITS_BLOCK = {v: k for k, v in BLOCK_BITS.items()}


def neg(lit):
    return not lit if isinstance(lit, bool) else -lit


def build(w=11, side=14, cap=27, min_size=3, extra_critical=1,
          frequency_band=False, fixed_blocks=None, neither_side=None):
    n = w + 2
    neither_side = side if neither_side is None else neither_side
    m = w + 2 + 2 * side + neither_side
    assert w >= 2 and side >= 1 and neither_side >= 1 and 0 <= cap <= m
    assert 1 <= min_size <= n and 0 <= extra_critical <= w
    pool, cnf = IDPool(), CNF()
    counters = {}

    def add(*literals):
        clause = []
        seen = set()
        for lit in literals:
            if isinstance(lit, bool):
                if lit:
                    return
                continue
            if -lit in seen:
                return
            if lit not in seen:
                clause.append(lit)
                seen.add(lit)
        cnf.append(clause)

    def card(literals, bound, kind="atmost", gate=None):
        if gate is False:
            return
        lits = []
        for lit in literals:
            if isinstance(lit, bool):
                if lit:
                    bound -= 1
            else:
                lits.append(lit)
        if kind == "atleast":
            if bound <= 0:
                return
            if bound > len(lits):
                add(*([] if gate is None else [neg(gate)]))
                return
            enc = CardEnc.atleast(lits=lits, bound=bound, vpool=pool,
                                  encoding=EncType.seqcounter)
        elif kind == "atmost":
            if bound >= len(lits):
                return
            if bound < 0:
                add(*([] if gate is None else [neg(gate)]))
                return
            enc = CardEnc.atmost(lits=lits, bound=bound, vpool=pool,
                                 encoding=EncType.seqcounter)
        else:
            card(lits, bound, "atleast", gate)
            card(lits, bound, "atmost", gate)
            return
        for clause in enc.clauses:
            add(*(([] if gate is None else [neg(gate)]) + clause))

    def strict_less(left, right, tag):
        # The selected bit is the most significant differing bit. Higher
        # bits agree, and that bit changes from 0 to 1. Existential selectors
        # therefore express unsigned integer left < right exactly.
        choices = []
        for bit in range(w):
            sel = pool.id(("less", tag, bit))
            choices.append(sel)
            add(-sel, neg(left[bit]))
            add(-sel, right[bit])
            for higher in range(bit + 1, w):
                add(-sel, neg(left[higher]), right[higher])
                add(-sel, left[higher], neg(right[higher]))
        add(*choices)

    def different(left, right, tag):
        choices = []
        for bit in range(w):
            sel = pool.id(("different", tag, bit))
            choices.append(sel)
            add(-sel, left[bit], right[bit])
            add(-sel, neg(left[bit]), neg(right[bit]))
        add(*choices)

    start = len(cnf.clauses)
    order = {(i, j): pool.id(("order", i, j))
             for i in range(w) for j in range(i + 1, w)}
    for i in range(w):
        for j in range(i + 1, w):
            for k in range(j + 1, w):
                add(-order[i, j], -order[j, k], order[i, k])
    counters["poset_transitivity"] = len(cnf.clauses) - start

    zero = [False] * w
    top = [True] * w
    principal = []
    for j in range(w):
        principal.append([order[i, j] if i < j else (i == j)
                          for i in range(w)])
    qrow = [pool.id(("row", "L", w + 1, i)) for i in range(w)]
    rows = {"L": [zero] + principal + [qrow]}
    for block in ("R", "S", "T"):
        rows[block] = []
        size = neither_side if block == "T" else side
        for index in range(size):
            if block == "T" and index == neither_side - 1:
                rows[block].append(top)
            else:
                rows[block].append([pool.id(("row", block, index, bit))
                                    for bit in range(w)])

    start = len(cnf.clauses)
    add(*qrow)  # Q is not empty.
    for index, downset in enumerate(principal):
        different(qrow, downset, ("Q", index))
    for block in ("R", "S", "T"):
        for index in range(len(rows[block]) - 1):
            strict_less(rows[block][index], rows[block][index + 1],
                        (block, index))
    # Principal downsets are automatically distinct: D(j) contains j,
    # while every earlier D(i) omits j under a natural labelling.
    counters["row_distinctness_and_sorting"] = len(cnf.clauses) - start

    flat = [(block, index, row) for block in ("L", "R", "S", "T")
            for index, row in enumerate(rows[block])]
    start = len(cnf.clauses)
    for block, index, row in flat:
        for (i, j), relation in order.items():
            add(-relation, neg(row[j]), row[i])
    counters["all_rows_are_downsets"] = len(cnf.clauses) - start

    start = len(cnf.clauses)
    for block, index, row in flat:
        if block == "T" and index == neither_side - 1:
            continue  # This is the original empty set.
        present_pair_bits = 2 - BLOCK_BITS[block].bit_count()
        # Original size = w - trace_size + number of present pair points.
        card(row, w + present_pair_bits - min_size, "atmost")
    counters["minimum_nonempty_size"] = len(cnf.clauses) - start

    start = len(cnf.clauses)
    complement_columns = [[row[bit] for _, _, row in flat]
                          for bit in range(w)]
    lower = m - cap
    for column in complement_columns:
        card(column, lower, "atleast")
    pair_degree = len(rows["L"]) + side
    if pair_degree > cap:
        add()  # Fixed x,y frequencies already violate this instance's cap.
    critical = []
    for bit, column in enumerate(complement_columns):
        witness = pool.id(("critical_W", bit))
        critical.append(witness)
        card(column, lower, "atmost", witness)
    if extra_critical:
        card(critical, extra_critical, "atleast")
    counters["frequency_and_extra_critical"] = len(cnf.clauses) - start

    start = len(cnf.clauses)
    if frequency_band:
        assert (w, side, neither_side, cap, min_size) == (11, 14, 14, 27, 3)
        exceptions = []
        for bit, column in enumerate(complement_columns):
            high = pool.id(("complement_atleast31", bit))
            exceptional = pool.id(("complement_29_or30", bit))
            exceptions.append(exceptional)
            add(critical[bit], high, exceptional)
            card(column, 31, "atleast", high)
            card(column, 29, "atleast", exceptional)
            card(column, 30, "atmost", exceptional)
        card(exceptions, 1, "atmost")
    counters["optional_frequency_band"] = len(cnf.clauses) - start

    start = len(cnf.clauses)
    selector_count = 0
    pair_count = 0
    for a, (block_a, index_a, left) in enumerate(flat):
        for b in range(a + 1, len(flat)):
            block_b, index_b, right = flat[b]
            # Intersection with the global bottom or top is already a row.
            if (block_a == "L" and index_a == 0) or (
                    block_b == "T" and index_b == neither_side - 1):
                continue
            output_block = BITS_BLOCK[BLOCK_BITS[block_a] & BLOCK_BITS[block_b]]
            choices = []
            for output_index, output_row in enumerate(rows[output_block]):
                sel = pool.id(("intersection", a, b, output_index))
                selector_count += 1
                choices.append(sel)
                for bit in range(w):
                    # sel -> output_bit == (left_bit AND right_bit).
                    add(-sel, neg(output_row[bit]), left[bit])
                    add(-sel, neg(output_row[bit]), right[bit])
                    add(-sel, neg(left[bit]), neg(right[bit]), output_row[bit])
            add(*choices)
            pair_count += 1
    counters["exact_intersection_closure"] = len(cnf.clauses) - start

    start = len(cnf.clauses)
    if fixed_blocks:
        for block, masks in fixed_blocks.items():
            assert len(masks) == len(rows[block])
            for row, mask in zip(rows[block], masks):
                assert 0 <= mask < (1 << w)
                for bit, lit in enumerate(row):
                    add(lit if mask & (1 << bit) else neg(lit))
    counters["sanity_pins"] = len(cnf.clauses) - start

    parameters = {
        "ordinary_coordinates": w, "n": n, "m": m,
        "block_sizes": {block: len(block_rows) for block, block_rows in rows.items()},
        "block_absence_bits": BLOCK_BITS,
        "side_size": side, "neither_side_size": neither_side, "frequency_cap": cap,
        "minimum_nonempty_size": min_size,
        "additional_critical_W_coordinates": extra_critical,
        "optional_first_shell_frequency_band": frequency_band,
        "fixed_blocks": fixed_blocks,
        "poset_labeling": "natural: i<j whenever i is strictly below j",
        "generator_count_restriction": None,
        "variables": pool.top, "clauses": len(cnf.clauses),
        "intersection_selectors": selector_count,
        "nontrivial_intersection_pairs": pair_count,
        "clause_groups": counters,
        "solver": "CaDiCaL 1.9.5 via python-sat",
    }
    names = {"rows": rows, "order": order}
    return cnf, parameters, names


def decode(model, parameters, names):
    positive = set(v for v in model if v > 0)

    def value(lit):
        if isinstance(lit, bool):
            return lit
        return lit in positive if lit > 0 else -lit not in positive

    blocks = {block: [sum((1 << bit) for bit, lit in enumerate(row) if value(lit))
                      for row in block_rows]
              for block, block_rows in names["rows"].items()}
    relations = [[i, j] for (i, j), var in names["order"].items() if value(var)]
    return {"parameters": parameters, "blocks": blocks,
            "strict_poset_relations": relations}


def worker(cnf, parameters, names, output, proof_path):
    from verify_blocks import verify
    started = time.monotonic()
    with Cadical195(bootstrap_with=cnf.clauses, with_proof=bool(proof_path)) as solver:
        bootstrap = time.monotonic() - started
        answer = solver.solve()
        result = {"parameters": parameters,
                  "status": "sat" if answer else "unsat",
                  "bootstrap_seconds": bootstrap,
                  "solve_seconds": time.monotonic() - started - bootstrap,
                  "statistics": solver.accum_stats()}
        if answer:
            result.update(decode(solver.get_model(), parameters, names))
            result["independent_replay"] = verify(result)
        elif proof_path:
            proof = solver.get_proof()
            Path(proof_path).write_text("\n".join(proof) + "\n")
            result["proof_file"] = str(proof_path)
            result["proof_independently_checked"] = False
    Path(output).write_text(json.dumps(result, indent=2) + "\n")


def run(args):
    started = time.monotonic()
    cnf, parameters, names = build(
        args.w, args.side, args.cap, args.min_size, args.extra_critical,
        args.frequency_band)
    parameters["build_seconds"] = time.monotonic() - started
    parameters["worker_timeout_seconds"] = args.timeout
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    if args.cnf:
        cnf.to_file(args.cnf)
        parameters["cnf_file"] = str(args.cnf)
        parameters["cnf_sha256"] = hashlib.sha256(Path(args.cnf).read_bytes()).hexdigest()
    Path(str(output) + ".parameters.json").write_text(json.dumps(parameters, indent=2) + "\n")
    mapping = {"rows": names["rows"],
               "order": {f"{i},{j}": var for (i, j), var in names["order"].items()}}
    Path(str(output) + ".mapping.json").write_text(json.dumps(mapping, indent=2) + "\n")
    print(json.dumps({"encoding_built": parameters}), flush=True)
    task = mp.Process(target=worker,
                      args=(cnf, parameters, names, str(output), args.proof))
    solve_started = time.monotonic()
    task.start()
    task.join(args.timeout)
    if task.is_alive():
        task.terminate()
        task.join()
        result = {"parameters": parameters, "status": "unknown",
                  "reason_unknown": "worker_wall_time_limit",
                  "worker_wall_seconds": time.monotonic() - solve_started}
        output.write_text(json.dumps(result, indent=2) + "\n")
    elif task.exitcode != 0:
        result = {"parameters": parameters, "status": "error",
                  "worker_exit_code": task.exitcode}
        output.write_text(json.dumps(result, indent=2) + "\n")
    else:
        result = json.loads(output.read_text())
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--w", type=int, default=11)
    parser.add_argument("--side", type=int, default=14)
    parser.add_argument("--cap", type=int, default=27)
    parser.add_argument("--min-size", type=int, default=3)
    parser.add_argument("--extra-critical", type=int, default=1)
    parser.add_argument("--frequency-band", action="store_true")
    parser.add_argument("--timeout", type=float, default=90)
    parser.add_argument("--output", required=True)
    parser.add_argument("--cnf")
    parser.add_argument("--proof")
    run(parser.parse_args())
