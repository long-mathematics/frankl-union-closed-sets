"""Exact iterations of the Frankl-completeness weight map on triple paths."""
from fractions import Fraction
from functools import reduce
from math import gcd, lcm
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError('Run with assertions enabled.')


def triple_path(length):
    """Consecutive triples share one point, all remaining points are private."""
    assert length >= 2
    edges = []
    size = length - 1
    for index in range(length):
        edge = ([index-1] if index else []) + ([index] if index < length-1 else [])
        while len(edge) < 3:
            edge.append(size)
            size += 1
        edges.append(tuple(edge))
    assert all(len(set(edge)) == 3 for edge in edges)
    assert all(len(set(edge) & set(other)) <= 1
               for index, edge in enumerate(edges) for other in edges[:index])
    return edges, size


def local_map(weights, edges):
    result = [Fraction(0) for _ in weights]
    for edge in edges:
        assert len(edge) >= 2
        for vertex in edge:
            petal = sorted(weights[other] for other in edge if other != vertex)
            result[vertex] += min(sum(petal[:size]) / (2**size-1)
                                  for size in range(1, len(petal)+1))
    assert all(value > 0 for value in result)
    return result


def primitive_integer_weights(weights):
    denominator = lcm(*(value.denominator for value in weights))
    integers = [int(value*denominator) for value in weights]
    divisor = reduce(gcd, integers)
    return [value // divisor for value in integers]


def run_path(length):
    edges, size = triple_path(length)
    weights = [Fraction(1) for _ in range(size)]
    records = []
    previous_lower = Fraction(0)
    previous_upper = None
    for step in range(7):
        image = local_map(weights, edges)
        lower = min(value / weight for value, weight in zip(image, weights))
        upper = max(value / weight for value, weight in zip(image, weights))
        assert lower >= previous_lower
        assert previous_upper is None or upper <= previous_upper
        record = dict(step=step, lower=str(lower), upper=str(upper),
                      weights=primitive_integer_weights(weights))
        records.append(record)
        print(length, step, lower, upper)
        previous_lower, previous_upper = lower, upper
        weights = image
    if length == 4:
        assert records[5]['lower'] == '395/408'
        assert records[5]['upper'] == '235/237'
        assert Fraction(records[5]['upper']) < 1
        assert records[5]['weights'] == [136,158,136,69,69,99,99,69,69]
    if length == 5:
        assert records[6]['lower'] == '1'
        assert records[6]['upper'] == '538/531'
        assert records[6]['weights'] == [421,538,538,421,210,210,318,354,318,210,210]
    return dict(length=length, edges=edges, records=records)


if __name__ == '__main__':
    print('triples step lower upper')
    results = [run_path(length) for length in (4, 5)]
    target = Path(__file__).with_name('iterations.json')
    target.write_text(json.dumps(results, indent=2)+'\n')
    print('Both exact feedback certificates passed.')
