"""Grouped and fixed star-order models for 20 points, 145 members and no triples."""
from collections import Counter
from itertools import chain
from pathlib import Path
import sys

FRONT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(FRONT / "sixteen149"), str(FRONT / "sixteen151/structure"), str(FRONT / "marked")]
from local import extension, group_rows, local_rows, rank, write_conic_model
from leaf_cubes import rows as leaf_rows
from packing import screen
from star_orders import center_mask, marked_masks, partitions, profiles
from export import conditional
from conic_orbits import orbit_rows
sys.path.insert(0, str(FRONT / "sixteen149/one-triple"))
from output_profiles import hull_rows

N, M = 20, 145
L = M-N-2
ORDERS = list(partitions(N, N-3))


def count_rows():
    for sign, bound in ((1, L), (-1, 0)):
        yield [(rank.F(4), sign)], sign*bound
        for a in range(3, N-1):
            pairs = [(rank.k(a,4,u), sign) for u in extension.union_sizes(N,a,4)]
            yield pairs + [(rank.F(a), -sign*bound)], 0


def local():
    return chain(local_rows(), hull_rows(rank), leaf_rows(rank, extension.caps(N,0), N, M, range(4,8)), count_rows())


def grouped(path, indices):
    base, _ = group_rows(N, M, 0, indices, True)
    marks = [(conditional(i,0), marked_masks(ORDERS[o])) for i,o in enumerate(indices)]
    return write_conic_model(path, N, M, chain(base.values(), local()), mark_mixture=marks, scalar_psd=True)


def fixed(path, order):
    parts = ORDERS[order]
    marks, centers = marked_masks(parts), center_mask(parts)
    pops = list(profiles(parts))
    src = extension.model(N, M, 0, ())
    counts = Counter(mask.bit_count() for mask in marks)
    for a in range(3, N+1):
        src.eq([(rank.S(a),1)], 'mark-count', a, bb=counts[a])
    banned = [([(('orbit',s),1)],0) for s,_ in pops
              if 4 <= s.bit_count() <= N-2 and s not in marks and (s & centers).bit_count() < 3]
    orbit = (row for _,row in orbit_rows(parts, rank, extension.union_sizes, 4, members=M, populations=pops))
    return write_conic_model(path, N, M, chain(src.values(), banned, orbit, local()), mark_masks=marks, scalar_psd=True)
