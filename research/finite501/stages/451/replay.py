"""Check the extension to 451 sets with the triangle data from the 401 proof."""
import sys,hashlib
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
if not __debug__:raise RuntimeError('enable assertions')
import parallel,audit,triple,cycle
def inputs():
    for name,digest in [
      ('bounds.py','0962fcf5081ed4b1f5b18ebc63fce8d69f67f786aae1067f79b8419408e97c23'),
      ('rates.json','9c4a971b3a5821cee498407941b97bac637ab7c0c1a5374c884a792c0921d9f6'),
      ('lines.json','d4e154d1e5951618cff98553e16ffa1806a3a6465952535b1fe7134f901c8c6a')]:
        assert hashlib.sha256((here/name).read_bytes()).hexdigest()==digest
    print('Matched the three inputs from 0627682')
if __name__=='__main__':
    inputs()
    triple.scan()
    cycle.scan()
    assert parallel.regions==[(15,441,449)]
    parallel.run(int(sys.argv[1]) if len(sys.argv)>1 else 1)
    audit.audit()
