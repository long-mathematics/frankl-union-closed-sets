"""Generate and independently proof-check the 25 exclusions in README.md."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool


HERE = Path(__file__).resolve().parent


def cases():
    for k in (6, 7):
        for b in range(8, 18):
            for j in range(k - 1, 18 - b):
                yield k, b, j


def encode(k, b, j, *, size=32, maximum=17):
    top = (1 << k) - 1
    p = 1 << (k - 2)
    t = 1 << (k - 1)
    masks = range(top + 1)
    formula = CNF()
    pool = IDPool(start_from=top + 2)
    # Variable mask+1 selects that row. Higher numbers are auxiliary variables.
    def constrain(encoder, literals, bound):
        formula.extend(encoder(list(literals), bound, vpool=pool, encoding=EncType.seqcounter))

    formula.append([1])
    formula.append([top + 1])
    for first, second in combinations(masks, 2):
        union = first | second
        if union not in (first, second, top):
            formula.append([-first - 1, -second - 1, union + 1])

    for mark, count in ((0, size - maximum - b), (p, b), (t, maximum - j), (t | p, j)):
        constrain(CardEnc.equals, (a + 1 for a in range(mark, mark + p)), count)

    for i in range(k - 2):
        contains_i = [a for a in masks if a & (1 << i)]
        constrain(CardEnc.atmost, (a + 1 for a in contains_i), maximum)
        constrain(CardEnc.atmost, (a + 1 for a in contains_i if not a & t), b)
        # The largest row omitting i includes both marks and the higher ordinary points.
        formula.append([a + 1 for a in masks if a & t and a & p and not a & (1 << i)
                        and a >> (i + 1) == top >> (i + 1)])

    formula.append([a + 1 for a in masks if a & t and not a & p])
    formula.append([a + 1 for a in masks if a & p and not a & t])
    for i, h in combinations(range(k), 2):
        formula.append([a + 1 for a in masks if ((a >> i) ^ (a >> h)) & 1])

    # The original column classes use at most twelve points in total.
    at_least_two = [pool.id() for _ in range(k)]
    at_least_three = [pool.id() for _ in range(k)]
    for i in range(k):
        formula.append([-at_least_three[i], at_least_two[i]])
        formula.append([-(1 << i) - 1, at_least_three[i]])
    for i, h in combinations(range(k), 2):
        formula.append([-((1 << i) | (1 << h)) - 1, at_least_two[i], at_least_two[h]])
    constrain(CardEnc.atmost, at_least_two + at_least_three, 12 - k)
    return formula


def verify_case(case, directory, expected, *, size=32, maximum=17, stem=None):
    k, b, j = case
    if stem is None:
        stem = f'q{k}-b{b}-j{j}'
    cnf = directory / f'{stem}.cnf'
    proof = directory / f'{stem}.drat'
    encode(k, b, j, size=size, maximum=maximum).to_file(str(cnf))
    if sha256(cnf.read_bytes()).hexdigest() != expected[cnf.name]:
        raise RuntimeError(f'CNF digest mismatch for {stem}')
    with (directory / f'{stem}.solve.log').open('w') as log:
        status = subprocess.run(['kissat', str(cnf), str(proof)], stdout=log,
                                stderr=subprocess.STDOUT).returncode
    if status != 20:
        raise RuntimeError(f'{stem}: Kissat exited with {status}, expected UNSAT (20)')
    result = subprocess.run(['drat-trim', str(cnf), str(proof)], capture_output=True, text=True)
    (directory / f'{stem}.check.log').write_text(result.stdout + result.stderr)
    if result.returncode or 's VERIFIED' not in result.stdout.splitlines():
        raise RuntimeError(f'DRAT proof failed for {stem}')
    return stem


def verify(directory, jobs):
    directory.mkdir(parents=True, exist_ok=True)
    expected = {}
    for line in (HERE / 'cnf.sha256').read_text().splitlines():
        digest, name = line.split()
        expected[name] = digest
    inputs = list(cases())
    names = {f'q{k}-b{b}-j{j}.cnf' for k, b, j in inputs}
    if len(names) != 25 or names != set(expected):
        raise RuntimeError('Mismatch between the case ranges and the certificate manifest')
    with ThreadPoolExecutor(max_workers=jobs) as workers:
        results = [workers.submit(verify_case, case, directory, expected) for case in inputs]
        for future in results:
            print(f'{future.result()} verified', flush=True)
    print('All 25 DRAT proofs verified.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jobs', type=int, default=4)
    parser.add_argument('--directory', type=Path, help='retain CNFs, DRAT proofs and run logs here')
    args = parser.parse_args()
    if args.directory is None:
        with TemporaryDirectory() as directory:
            verify(Path(directory), args.jobs)
    else:
        verify(args.directory, args.jobs)
