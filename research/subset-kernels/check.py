"""Replay the tilt trees and compare moment bounds on the successful meshes."""
import sys
import os
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import triangles
import triangle
import bounds
from bounds import S, step, up, mul, roof, bonuses, prove, thresholds


def costs(high, entries, project):
    result = []
    for entry in entries:
        C, R, G, Q = triangles.prices(high,*entry)
        if not project:
            R = up(Q,3*S)
        result.append((C,R,G))
    assert all(c <= d and g <= h for (c,_,g),(d,_,h) in zip(result,result[1:]))
    return result


TABLES = triangles.tables()
for low,high,entries in TABLES:
    assert type(low) is type(high) is int and 375 <= low < high <= 415
    assert entries
    costs(high,entries,True)


def cells(data, B, w, y):
    """Pool both W endpoints in each p,D rectangle."""
    rows = []
    for i in sorted(data):
        P = i*step
        row = []
        for d,g in bonuses(P):
            row.append([(d,g,data[i][W],P-W) for W in (w*step,y*step)])
        rows.append(row)
    for left,right in zip(rows,rows[1:]):
        for j in range(len(left)-1):
            vs = left[j]+left[j+1]+right[j]+right[j+1]
            direct = [(z-roof(B,mul(d,mu)),g) for d,g,z,mu in vs]
            if all(b+g>0 for b,g in direct):
                continue
            yield vs,direct


def covers(todo, B, table):
    """A single moment bound and convex combination must pass all eight corners."""
    for vs,direct in todo:
        if max(d for d,*_ in vs) > 350*step:
            return False
        G = 0
        for C,R,H in table:
            if vs[0][0] < C:
                break
            assert 0 <= G <= H
            tmp = [(z-roof(B,mul(C,mu)+max(mul(d,d-C)//2,R)),g)
                   for d,g,z,mu in vs]
            if not prove(tmp,G) and not prove(direct,G):
                return False
            G = H
        if not prove(direct,G):
            return False
    return True


accepted = Counter()


def comparison(data, B, q, w, y):
    todo = list(cells(data,B,w,y))
    if covers(todo,B,[(C,0,G) for C,G in thresholds(q)]):
        accepted['old'] += 1
        return None
    for flag in (False,True):
        for low,high,entries in TABLES:
            if low <= min(data) and q <= high and covers(todo,B,costs(high,entries,flag)):
                accepted['projection' if flag else 'new triangles'] += 1
                return None
    return ('uncovered',min(data),q,w,y,B)


def replay():
    # At scale 1/200, discard the empty atom. See the proof of (3).
    assert 350*229*625 <= 200*1000*375
    triangle.check_all()
    original = bounds.triangles
    caps = bounds.caps
    grid = None

    def track_grid(arr, n):
        nonlocal grid
        grid = n
        return caps(arr,n)

    def compare_on_finest(*args):
        if grid != 10000:
            return ('reserve comparisons for finest mesh',)
        return comparison(*args)

    bounds.caps = track_grid
    bounds.triangles = compare_on_finest
    cwd = Path.cwd()
    os.chdir(HERE)
    try:
        for path, sizes in [(triangles.TILT/'lower.json',range(33,101,2)),
                            (triangles.TILT/'upper.json',range(101,202,2)),
                            (HERE/'planes.json',range(203,230,2))]:
            accepted.clear()
            bounds.check(os.path.relpath(path,HERE),sizes)
            print('Triangle comparisons in order, original / new unprojected / projected',
                  *(accepted[k] for k in ('old','new triangles','projection')))
    finally:
        os.chdir(cwd)
        bounds.caps = caps
        bounds.triangles = original
    print('Tilt comparisons passed through 229. Replay triangles.py for the new gain floors.')


if __name__=='__main__':
    replay()
