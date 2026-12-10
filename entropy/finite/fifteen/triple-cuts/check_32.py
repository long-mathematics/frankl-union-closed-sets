"""Replay the certified small-support exclusions with 32 nonempty disjoint members."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import importlib.util
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location('avoidance', HERE.parent / 'avoidance' / 'check.py')
avoidance = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(avoidance)


def cases():
    for k in (6, 7, 8):
        for maximum in (17, 18):
            if k == 8 and maximum == 17:
                continue
            for b in range((34 - maximum) // 2, maximum - k + 2):
                for j in range(k - 1, maximum - b + 1):
                    yield k, maximum, b, j


def verify(directory, jobs):
    directory.mkdir(parents=True, exist_ok=True)
    expected = {}
    for line in (HERE / 'cnf-32.sha256').read_text().splitlines():
        digest, name = line.split()
        expected[name] = digest
    pending = []
    names = set()
    with ThreadPoolExecutor(max_workers=jobs) as workers:
        checks = []
        for k, maximum, b, j in cases():
            stem = f'h32-{k}-{maximum}-{b}-{j}'
            name = f'{stem}.cnf'
            names.add(name)
            if name in expected:
                checks.append(workers.submit(avoidance.verify_case, (k, b, j), directory,
                                             expected, size=33, maximum=maximum, stem=stem))
            else:
                pending.append((k, maximum, b, j))
        if len(names) != 71 or expected.keys() - names:
            raise ValueError('Incorrect case inventory')
        for completed in as_completed(checks):
            print(f'{completed.result()} verified', flush=True)
    print(f'{len(checks)} certified exclusions; {len(pending)} cases outside the manifest.')
    for case in pending:
        print(*case)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jobs', type=int, default=1)
    parser.add_argument('--directory', type=Path)
    args = parser.parse_args()
    if args.directory is None:
        with TemporaryDirectory() as scratch:
            verify(Path(scratch), args.jobs)
    else:
        verify(args.directory, args.jobs)
