"""Audit the archived exclusions. Use --replay to repeat all 19 C++ runs."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
# Each row is n_min, n_max, m_min (odd), m_max (odd), number of shards.
PLAN = {
    109: [(15, 15, 31, 107, 1), (16, 55, 31, 107, 1),
          (15, 15, 109, 109, 5), (16, 18, 109, 109, 1), (19, 55, 109, 109, 1)],
    111: [(13, 14, 27, 93, 1), (13, 15, 95, 95, 1),
          (15, 15, 111, 111, 6), (16, 18, 111, 111, 1), (19, 55, 111, 111, 1)],
}
# Completed and accepted fourth profiles in Appendix C.
TABLE = {(13, 95): (4224110, 1018095), (14, 95): (9568, 1163),
         (15, 109): (7110545, 2472346), (15, 111): (67633044, 17580295),
         (16, 111): (681710, 138218)}


def require(test, message):
    if not test:
        raise ValueError(message)


def parse(lines):
    runs = {}
    rows = {}
    for line in lines:
        fields = line.split()
        if line.startswith('PASS '):
            key = tuple(map(int, fields[1:]))
            require(len(key) == 7 and key not in runs, line)
            runs[key], rows = rows, {}
        else:
            require(len(fields) == 7 and line.startswith('n=') and fields[1].startswith('m='), line)
            pair = int(fields[0][2:]), int(fields[1][2:])
            require(pair not in rows, line)
            counts = [tuple(map(int, col.split('/'))) for col in fields[2:]]
            for tried, passed in counts:
                require(0 <= passed <= tried, line)
            require(counts[4] == (0, 0), 'A fifth split completed: ' + line)
            rows[pair] = counts
    require(not rows, 'Missing PASS record')
    return runs


def parameters(version):
    return [(lo, hi, start, end, 5, shard, parts)
            for lo, hi, start, end, parts in PLAN[version] for shard in range(parts)]


def audit(logs):
    covered = set()
    totals = {}
    for version, blocks in PLAN.items():
        runs = parse(logs[version].splitlines())
        require(set(runs) == set(parameters(version)), f'Unexpected or missing runs at {version}')
        for lo, hi, start, end, parts in blocks:
            domain = {(n, m) for n in range(lo, hi+1) for m in range(start, end+1, 2)}
            covered.update(domain)
            shards = [runs[lo, hi, start, end, 5, i, parts] for i in range(parts)]
            for rows in shards:
                require(rows.keys() == shards[0].keys() and rows.keys() <= domain,
                        'Inconsistent shard domains')
            for pair in shards[0]:
                prefix = shards[0][pair][:3]
                require(all(rows[pair][:3] == prefix for rows in shards), f'Prefix mismatch {pair}')
                counts = tuple(sum(rows[pair][3][i] for rows in shards) for i in (0, 1))
                require(totals.setdefault(pair, counts) == counts, f'Inconsistent overlap {pair}')
    for minimum, limit in ((13, 95), (15, 111)):
        cases = {(n, m) for m in range(2*minimum+1, limit+1, 2)
                 for n in range(minimum, m//2+1)}
        require(cases <= covered, f'Missing cases {sorted(cases-covered)}')
        print(f'n >= {minimum}, odd m <= {limit}: covered {len(cases)} cases')
    for key, entry in TABLE.items():
        require(totals.get(key) == entry, f'Incorrect depth-four total at {key}')
    print('All 19 PASS records and five Appendix C totals verified.')


def replay(jobs):
    with tempfile.TemporaryDirectory() as directory:
        logs = {}
        for version in PLAN:
            exe = Path(directory) / f'finite{version}'
            subprocess.run([os.environ.get('CXX', 'g++'), '-O3', '-std=c++17',
                            str(HERE / (exe.name + '.cpp')), '-o', str(exe)], check=True)

            def run(args):
                # Every shard in a group must use the very same binary.
                result = subprocess.run([str(exe), *map(str, args)], text=True,
                                        stdout=subprocess.PIPE, check=True)
                print(result.stdout.splitlines()[-1], flush=True)
                return result.stdout

            with ThreadPoolExecutor(max_workers=jobs) as pool:
                logs[version] = ''.join(pool.map(run, parameters(version)))
        audit(logs)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--replay', action='store_true', help='Compile and repeat the full search')
    parser.add_argument('-j', '--jobs', type=int, default=1, help='Parallel processes for --replay')
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error('Choose a positive number of jobs.')
    audit({v: (HERE / f'{v}.log').read_text() for v in PLAN})
    if args.replay:
        replay(args.jobs)
