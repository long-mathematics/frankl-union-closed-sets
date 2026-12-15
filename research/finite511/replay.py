"""Verify the interval 501 through 509 using the comparison tables of 9e1a276."""
import json,hashlib,sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
if not __debug__:raise RuntimeError("Use Python with assertions")
inputs={'rates.json': '9c4a971b3a5821cee498407941b97bac637ab7c0c1a5374c884a792c0921d9f6', 'lines.json': '99d9310a29081b5d54d0c730f8dea5635a306b19fca4d3bd6742ad8a04a7ed0d', 'gram.json': 'c0ace3eb576fd797f87575a7c1a9bba5a780c6ab337848f204b9226132df1e1f'}
def replay(n):
    for name,digest in inputs.items():
        assert hashlib.sha256((here/name).read_bytes()).hexdigest()==digest
    assert len(json.loads((here/'gram.json').read_text()))==60
    print('Matched three comparison tables at 9e1a276')
    import scalar,parallel,prefix,audit,check
    from bounds import S,L,K
    assert (L,K)==(178*S//100,327*S//100)
    assert parallel.regions==[(15,501,509)] and check.upper_n==15
    scalar.scalar()
    prefix.test()
    tree=json.loads((here/'sizes.json').read_text())
    leaves=[j for j in parallel.walk([0,500,70,1000,0,500],tree) if j]
    ext=[node[0]-2 for b,node,s in leaves if node[0]>=166]
    print('Extended comparisons used',sorted(set(ext)),'on',len(ext),'boxes')
    parallel.run(n)
    audit.audit()
if __name__=='__main__':replay(int(sys.argv[1]) if len(sys.argv)>1 else 1)
