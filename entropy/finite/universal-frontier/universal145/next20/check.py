"""Verify the order inventory, solver statuses and, optionally, the CBF digests."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path
import tempfile

from model import L, M, N, ORDERS, fixed, grouped, screen

HERE = Path(__file__).resolve().parent


def strict(s):
    return ((s['solver'],s['status']) == ('copt','infeasible') or
            (s['solver'],s['status'],s.get('problem_status')) == ('mosek','solsta.prim_infeas_cer','prosta.prim_infeas'))


def verify(rebuild):
    with gzip.open(HERE/'runs.json.gz', 'rt') as stream:
        records = json.load(stream)
    eligible, packed = map(set, screen(N,M,0))
    if len(ORDERS) != 623 or eligible != {i for i,p in enumerate(ORDERS) if max(p) <= 12}:
        raise ValueError('Wrong candidate orders')
    if len(eligible) != 582 or len(packed) != 321 or not packed <= eligible:
        raise ValueError('Unexpected packing result')
    seen, methods = set(), Counter()
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory)/'model.cbf'
        for r in records:
            ids, method = r['indices'], r['model']
            if not ids or ids != sorted(set(ids)) or seen.intersection(ids):
                raise ValueError('Invalid or overlapping order list')
            seen.update(ids)
            methods[method] += 1
            if method not in ('grouped','fixed') or (method == 'fixed' and len(ids) != 1):
                raise ValueError('Unexpected model')
            solves = r['solves']
            if not any(strict(s) for s in solves) or any(s['threads'] != 1 or s['status'] in ('optimal','solsta.optimal') for s in solves):
                raise ValueError('Missing or conflicting infeasibility verdict')
            digests = {s['sha256'] for s in solves}
            if len(digests) != 1 or len(bytes.fromhex(next(iter(digests)))) != 32:
                raise ValueError('Invalid input digest')
            if rebuild:
                built = fixed(path,ids[0]) if method == 'fixed' else grouped(path,ids)
                if built != r['build'] or sha256(path.read_bytes()).hexdigest() not in digests:
                    raise ValueError(f'Input mismatch for {ids}')
    if seen != eligible-packed or methods != {'grouped':20,'fixed':2}:
        raise ValueError('Incomplete order coverage')
    print(f'All 623 orders and all four-set counts 0..{L} covered across 41 omission, 321 packing and 261 numerical exclusions.')
    if rebuild:
        print('Rebuilt all 22 numerical solver inputs with matching SHA-256.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rebuild', action='store_true')
    verify(parser.parse_args().rebuild)
