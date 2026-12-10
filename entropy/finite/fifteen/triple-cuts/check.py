"""Check a local bound for every occupied fibre on a triple."""
from collections import Counter


def verify():
    slack = {False: [], True: []}
    for mask in range(128, 256):
        traces = [t for t in range(8) if mask & (1 << t)]
        if any((a | b) not in traces for a in traces for b in traces):
            continue
        pure = 0 in traces
        weight = sum(2 * t.bit_count() - 3 for t in traces)
        delta = 8 * pure + 3 * weight - len(traces)
        if delta < (0 if pure else 2):
            raise ValueError(f'Invalid local bound at mask {mask}')
        if mask == 129 and delta != 6:
            raise ValueError('Wrong empty-base contribution')
        slack[pure].append(delta)

    for pure, values in slack.items():
        expected = 0 if pure else 2
        if len(values) != 45 or min(values) != expected:
            raise ValueError('Incomplete local census')
        counts = Counter(values)
        print(f'Pure = {pure}: {len(values)} types, minimum slack {min(values)}, '
              f'{counts[expected]} attaining it.')

    for eta in (1, 2):
        cap = 8 * 32 + 2 - 9 * eta - 2 * (12 - 8)
        print(f'At d=32, e=12, r<=8 and parity loss {eta}: m<={cap}.')


if __name__ == '__main__':
    verify()
