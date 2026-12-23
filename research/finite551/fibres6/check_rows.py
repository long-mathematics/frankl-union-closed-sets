"""Reconstruct the orbit coefficients by listing individual traces."""
from collections import Counter
from pathlib import Path
import json
import sys
folder = Path(__file__).resolve().parent
sys.path.insert(0, str(folder))
from twotri import section_rows

def direct(rays):
    for ray in rays:
        for exterior in (9, 6):
            for u in range(1 if exterior == 9 else 4):
                for j in range(exterior + 1):
                    coeff = Counter()
                    for mask in range(1, 64):
                        a, b = sorted(((mask & 7).bit_count(), (mask >> 3).bit_count()))
                        idx = [(0,1),(1,1),(0,2),(1,2),(2,2),(0,3),(1,3),(2,3),(3,3)].index((a,b))
                        if exterior == 9:
                            key = (380, 2, a, b, j)
                        else:
                            key = (380, 3, *sorted([a, b, u]), j)
                        coeff[key] += ray[idx]
                    yield {k:v for k,v in coeff.items() if v}

if __name__ == '__main__':
    rays = json.loads((folder/'valid6.json').read_text())
    if list(direct(rays)) != list(section_rows(rays)):
        raise ValueError('inconsistent orbit coefficients')
    print('Matched all', len(rays)*38, 'orbit rows')
