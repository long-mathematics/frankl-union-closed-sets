"""Check the extension to 501 sets including new weighted triangles."""
import sys,hashlib,json
from decimal import localcontext
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
if not __debug__:raise RuntimeError('enable assertions')
import weighted,weighted_audit,parallel,audit,triple,cycle
def inputs():
    for name,digest in [
      ('bounds.py','0962fcf5081ed4b1f5b18ebc63fce8d69f67f786aae1067f79b8419408e97c23'),
      ('rates.json','9c4a971b3a5821cee498407941b97bac637ab7c0c1a5374c884a792c0921d9f6'),
      ('oldlines.json','d4e154d1e5951618cff98553e16ffa1806a3a6465952535b1fe7134f901c8c6a')]:
        assert hashlib.sha256((here/name).read_bytes()).hexdigest()==digest
    print('Matched the three inputs from 0627682')
if __name__=='__main__':
    inputs()
    import prefix,scalar,gramcheck
    scalar.scalar()
    prefix.test()
    old=json.loads((here/'oldlines.json').read_text())
    allrows=json.loads((here/'lines.json').read_text())
    assert allrows[:len(old)]==old
    workers=int(sys.argv[1]) if len(sys.argv)>1 else 1
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for row in pool.map(weighted.verify,allrows[len(old):]):
            print('Weighted comparison',*row,flush=True)
    gram=json.loads((here/'gram.json').read_text())
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for row in pool.map(gramcheck.verify,gram):
            print('Gram comparison',*row,flush=True)
    with localcontext() as ctx:
        ctx.prec=50
        weighted_audit.audit()
    triple.scan()
    cycle.scan()
    assert parallel.regions==[(15,471,499)]
    parallel.run(int(sys.argv[1]) if len(sys.argv)>1 else 1)
    audit.audit()
