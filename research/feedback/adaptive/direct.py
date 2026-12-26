"""Direct exhaustive sign check on six points, independent of the allocation rule."""
import json
from pathlib import Path


def mask(s):
    return sum(1 << (int(c)-1) for c in s)


def main():
    data = json.loads(Path(__file__).with_name('six.json').read_text())
    edges = [mask(t) for t in data['edges']]
    top = 63
    if set().union(*(set(t) for t in data['edges'])) != set('123456'):
        raise ValueError("Unexpected support")
    wt = data['weights']
    scores = [sum(w*(2*(x >> i & 1)-1) for i, w in enumerate(wt))
              for x in range(top+1)]
    adj = [{x | e for e in edges} for x in range(top+1)]

    def search(present, free, total):
        # Allow every remaining negative term and discard all positive terms.
        if total + sum(min(scores[i], 0) for i in free) >= 0:
            return 1
        if not free:
            raise ValueError("Negative stable test", sorted(present))
        i = min(free, key=lambda x: (scores[x], x))
        count = search(present, free-{i}, total)
        pending, new = {i}, set()
        while pending:
            x = pending.pop()
            if x not in free:
                return count  # This inclusion would force an excluded row.
            new.add(x)
            pending |= (adj[x] | {y | x for y in present | new}) - (present | new)
        return count + search(present | new, free-new, total+sum(scores[j] for j in new))

    # Every nonempty stable test contains the union of all prescribed edges.
    print('direct sign check, nonnegative terminal bounds',
          search({top}, set(range(top)), scores[top]))
    print('PASS')


if __name__ == '__main__':
    main()
