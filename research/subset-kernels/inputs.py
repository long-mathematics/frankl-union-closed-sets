"""Inventory the earlier fifteen-column logs. This does not replay the duals."""
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
LOGS = Path(__file__).resolve().parents[1] / 'finite179' / 'logs'


def margins(stem, prefix):
    rows = {}
    for line in (LOGS / (stem + '.log')).read_text().splitlines():
        if line.startswith('PASS '+prefix):
            _, name, margin = line.split()
            assert name not in rows and int(margin)>0
            rows[name] = int(margin)
    assert rows
    return rows


def check():
    print('Log records only. Counts include redundant smaller-star cases.')
    print('m   large star   two leaves   remaining records')
    total = {}
    for m,expected in zip(range(203,230,2), [6]*8+[7,8,9,11,12,19]):
        tag = f'15-{m}-'
        large = margins('marked','9@'+tag)
        two = margins('marked','8@'+tag)
        rest = {n:v for n,v in margins('171' if m<229 else '173',tag).items()
                if '-big-' not in n}
        assert len(large)==1 and len(rest)==expected
        assert sorted(n.split('-all-')[0] for n in two)==(
            ['8@'+tag+'-1'] if m<223 else ['8@'+tag+str(j) for j in range(6)])
        assert {int(n.split('-')[2]) for n in rest}==set(range(6))
        print(m,len(large),len(two),len(rest))
        total.update(large)
        total.update(two)
        total.update(rest)
    print('Positive records',len(total))
    print('Minimum numerator',min(total.values()),'at',min(total,key=total.get))


if __name__=='__main__':
    check()
