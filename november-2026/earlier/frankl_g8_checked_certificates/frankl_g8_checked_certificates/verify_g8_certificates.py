#!/usr/bin/env python3
"""Replay the independently checked historical eight-generator certificates."""
from pathlib import Path
import gzip
import hashlib
import json
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent

def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()

def main():
    checker = ROOT / 'checker/drat-trim'
    if not checker.is_file():
        raise SystemExit('Build checker/drat-trim as described in README.txt first.')
    records = json.loads((ROOT / 'independent_proof_checks.json').read_text())
    for record in records:
        compressed = ROOT / record['compressed_drat_file']
        stem = compressed.name.removesuffix('.drat.gz')
        cnf = ROOT / (stem + '.cnf')
        if digest(cnf) != record['cnf_sha256']:
            raise SystemExit('CNF hash mismatch: ' + cnf.name)
        if digest(compressed) != record['compressed_drat_sha256']:
            raise SystemExit('Compressed proof hash mismatch: ' + compressed.name)
        with tempfile.TemporaryDirectory(prefix='frankl_g8_') as temp:
            proof = Path(temp) / (stem + '.drat')
            with gzip.open(compressed, 'rb') as src, proof.open('wb') as dst:
                shutil.copyfileobj(src, dst)
            if digest(proof) != record['drat_sha256']:
                raise SystemExit('Uncompressed proof hash mismatch: ' + proof.name)
            print('Checking ' + stem, flush=True)
            result = subprocess.run([str(checker), str(cnf), str(proof)],
                                    stdout=subprocess.PIPE,
                                    stderr=subprocess.STDOUT, text=True)
            log = ROOT / (stem + '_local_replay.log')
            log.write_text(result.stdout)
            if result.returncode != 0 or 's VERIFIED' not in result.stdout:
                raise SystemExit('Proof check failed; inspect ' + str(log))
            print('VERIFIED ' + stem, flush=True)
    print('Both historical certificates verified.')

if __name__ == '__main__':
    main()
