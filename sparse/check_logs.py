"""Check coverage and arithmetic of the archived finite search receipts.
The proof is reproduced by running finite.cpp, not by checking these logs alone.
"""
import json
from pathlib import Path
base=Path(__file__).resolve().parent/'logs'
for f,t in (('n13','13 14 27 93 5 0 1'),('n15','15 53 31 105 5 0 1'),('n16_107','16 54 107 107 5 0 1')):
    lines=(base/(f+'.log')).read_text().splitlines()
    assert lines[-1]=='PASS '+t and not any('UNRESOLVED' in l for l in lines)
folder,=base.glob('n15_m107_l5_p16_*')
manifest=json.loads((folder/'manifest.json').read_text())
assert [manifest[i] for i in ('n','m','depth','parts')]==[15,107,5,16]
assert folder.name.endswith(manifest['sha256'][:16])
assert set(manifest['results'])==set(map(str,range(16)))
counts=[0,0]
for i in range(16):
    row,receipt=(folder/f'{i:05d}.log').read_text().splitlines()
    assert receipt==f'PASS 15 15 107 107 5 {i} 16'
    parts=row.split()
    assert parts[:5]==['n=15','m=107','1/1','78/65','26346/9394']
    assert parts[6:]==['0/0']
    for j,v in enumerate(parts[5].split('/')):
        counts[j]+=int(v)
assert counts==[2789354,969415]
print('All finite run receipts accounted for. At (15,107) depth four:', *counts)
