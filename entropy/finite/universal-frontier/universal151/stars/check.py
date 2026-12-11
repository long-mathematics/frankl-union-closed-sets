"""Check the independent uniform-input elimination of 18-point non-antichains."""
import argparse
import gzip
import json
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from prefixes import N, K, L, comparable_cases, double_scores, fork_scores, g
from stars import eligible, export

HERE = Path(__file__).resolve().parent


def verify(rebuild=False):
    if not __debug__:
        raise ValueError("Run without -O.")
    ids = eligible()
    orders = list(g.partitions(N,N-3))
    single = [i for i in ids if orders[i] == (2,)+(1,)*(N-2)]
    assert len(ids)==172 and len(single)==1
    baseline, cases = comparable_cases()
    assert baseline==585
    assert {(c,l) for _,c,l in cases} == {(K,K-4),(K,K-5),(K-1,K-5)}
    forks, doubles = list(fork_scores()), list(double_scores())
    assert (len(forks),min(forks)) == (13,878)
    assert (len(doubles),min(doubles)) == (26,700)
    records = json.loads(gzip.decompress((HERE/'runs.json.gz').read_bytes()))
    assert len(records)==2
    with TemporaryDirectory() as directory:
        path = Path(directory)/'star.cbf'
        for row, group, high in zip(records,(ids,single),(True,False)):
            assert row['n']==N and row['indices']==group and row['high']==high and row['interval']==[0,L]
            solver, = row['solvers']
            digest = solver['sha256']
            assert len(digest)==64 and int(digest,16)>0
            assert (solver['solver'],solver['status'],solver['problem_status'])==(
                'mosek','solsta.prim_infeas_cer','prosta.prim_infeas')
            assert solver['threads']==1 and 0<solver['seconds_limit']<=300
            if rebuild:
                assert export(path,group,high)==row['build']
                assert sha256(path.read_bytes()).hexdigest()==digest
    print("18/149: 172 non-antichains; 13 fork and 26 two-chain tables; two MOSEK decisions."
          + (" Both CBF hashes rebuilt." if rebuild else ""))


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--rebuild',action='store_true')
    verify(ap.parse_args().rebuild)
