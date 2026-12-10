"""Find or verify exact certificates that prune subtrees of the 14-point avoidance proof."""
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import gcd, lcm
from pathlib import Path
import json
import zipfile

ARCHIVE = "e0a1048a579d57ab6573568cfc79a6e537c7d2b1cfb52254f51481eaa83f8440"


def decode(runs):
    return [v for v, count in runs for _ in range(count)]


class System:
    def __init__(self, data):
        self.lower, self.upper = map(decode, data["bounds"])
        self.marks = {int(k): frozenset(j) for k, j in data["marks"].items()}
        self.rows = {}
        for key, (runs, rhs, mark) in data["rows"].items():
            dense = decode(runs)
            self.rows[int(key)] = ([(i, a) for i, a in enumerate(dense) if a],
                                   rhs, self.marks[mark] if mark is not None else None)
        # An active mark means at least one of its nonnegative integer counts is positive.
        for mark, indices in self.marks.items():
            self.rows[-1-mark] = ([(i, -1) for i in sorted(indices)], -1, indices)

        # At ground size 14 every exterior base is a subset of 11 points.
        # The compact affine encoding records one distinguished exterior point.
        # The general encoding uses a membership mask for k such points.
        columns = data["columns"]
        affine = len(columns[0]) == 2
        masks = [int(c[0] != 0) if affine else c[2] for c in columns]
        k = max(masks).bit_length()
        traces = [c[-1] for c in columns]
        sizes = [h.bit_count() for h in traces]
        extra = []
        for mask in range(1 << k):
            extra.append(([int(m == mask) for m in masks], 1 << (11-k)))
        # Each trace in an occupied base is one member of the family. Strict
        # failure means twice the occurrences of any point are at most m-1.
        for j in range(k):
            extra.append(([(2*((m >> j) & 1)-1)*n for m, n in zip(masks, sizes)], -1))
        for j in range(3):
            extra.append(([2*sum((t >> j) & 1 for t in range(8) if h >> t & 1)-n
                           for h, n in zip(traces, sizes)], -1))
        top = [int(c[0] == (3 if affine else 'top')) for c in columns]
        extra.extend([(top, 1), ([-a for a in top], -1)])
        if affine:
            # The ten other exterior points have distinct maximal avoiding
            # bases. All ten are in affine block 2 in this realization.
            later = [int(c[0] == 2) for c in columns]
            extra.extend([(later, 10), ([-a for a in later], -10)])
        for index, (dense, rhs) in enumerate(extra):
            self.rows[-10000-index] = ([(i, a) for i, a in enumerate(dense) if a], rhs, None)

    def available(self, lower, upper, active):
        positive = {i for i, v in enumerate(lower) if v > 0}
        # At least one surviving column of each active mark is positive.
        # An empty surviving mark already contradicts its positivity row.
        live_marks = [frozenset(i for i in m if upper[i] != 0) for m in active]
        return {k for k, (_, _, need) in self.rows.items()
                if need is None or positive & need or any(m <= need for m in live_marks)}

    def proves(self, weights, allowed, lower, upper):
        if not weights:
            return False
        coeff = [0] * len(lower)
        rhs = 0
        for row, weight in weights:
            if type(row) is not int or row not in allowed or type(weight) is not int or weight <= 0:
                return False
            terms, bound, _ = self.rows[row]
            rhs += weight * bound
            for i, a in terms:
                coeff[i] += a * weight
        minimum = 0
        for a, lo, hi in zip(coeff, lower, upper, strict=True):
            if a < 0 and hi is None:
                return False
            minimum += a * (lo if a >= 0 else hi)
        return minimum > rhs


class Discovery:
    def __init__(self, system, gp, env):
        self.model = gp.Model(env=env)
        self.model.Params.InfUnbdInfo = 1
        self.model.Params.Method = 1
        self.model.Params.Presolve = 0
        self.model.Params.Threads = 1
        self.gp = gp
        self.variables = list(self.model.addVars(len(system.lower)).values())
        self.constraints = {}
        for k, (terms, rhs, _) in system.rows.items():
            expr = gp.LinExpr([a for i, a in terms], [self.variables[i] for i, a in terms])
            self.constraints[k] = self.model.addConstr(expr <= rhs)
        self.model.update()

    def find(self, system, allowed, lower, upper):
        m = self.model
        inf = self.gp.GRB.INFINITY
        m.setAttr("LB", self.variables, lower)
        m.setAttr("UB", self.variables, [inf if x is None else x for x in upper])
        keys = list(self.constraints)
        rows = list(self.constraints.values())
        m.setAttr("RHS", rows, [system.rows[k][1] if k in allowed else inf for k in keys])
        m.optimize()
        self.point = m.getAttr("X", self.variables) if m.Status == self.gp.GRB.OPTIMAL else None
        if m.Status != self.gp.GRB.INFEASIBLE:
            return None
        ray = [(k, y) for k, y in zip(keys, m.getAttr("FarkasDual", rows))
               if k in allowed and y > 1e-10]
        if not ray:
            return None
        scale = max(y for k, y in ray)
        for denom in (1000, 100000, 10000000):
            fractions = [(k, Fraction(y / scale).limit_denominator(denom)) for k, y in ray]
            common = lcm(*(q.denominator for _, q in fractions))
            weights = [(k, int(q*common)) for k, q in fractions if q]
            divisor = gcd(*(v for _, v in weights))
            weights = [(k, v//divisor) for k, v in weights]
            if system.proves(weights, allowed, lower, upper):
                return weights
        return None

    def replacement(self, system, node, allowed, lower, upper, active):
        weights = self.find(system, allowed, lower, upper)
        if weights:
            return ["L", weights]
        # Try a different presence split if both children can close at once.
        # Rank inactive implications by their violation at the feasible LP point.
        if self.point is None or all(child[0] == "L" for child in node[-2:]):
            return None
        point = self.point
        scores = {}
        for key, (terms, rhs, mark) in system.rows.items():
            if key in allowed or not mark:
                continue
            if not any(point[i] > 1e-7 for i in mark):
                continue
            violation = sum(a * point[i] for i, a in terms) - rhs
            if violation > 1e-7:
                scores[mark] = max(scores.get(mark, 0), violation)
        for key, mark in sorted(system.marks.items(), key=lambda item: -scores.get(item[1], 0))[:4]:
            if mark not in scores or (node[0] == "R" and node[1] == key):
                continue
            hi = upper.copy()
            for i in mark:
                hi[i] = 0
            left = self.find(system, system.available(lower, hi, active), lower, hi)
            if left is None:
                continue
            right = self.find(system, system.available(lower, upper, active+[mark]), lower, upper)
            if right is not None:
                return ["R", key, ["L", left], ["L", right]]
        return None


def require(test, message):
    if not test:
        raise ValueError(message)


def walk(system, root, replacements, solver=None, leaf_check=None):
    seen = set()
    count = Counter()

    def visit(node, path, lower, upper, active, original=True):
        op = node[0]
        if op == "B":
            require(any(u is not None and l > u for l, u in zip(lower, upper)), path)
            count["box"] += 1
            return
        require(all(u is None or l <= u for l, u in zip(lower, upper)), path)
        if original and solver is not None and op != "L":
            proof = solver.replacement(system, node, system.available(lower, upper, active),
                                       lower, upper, active)
            if proof is not None:
                replacements[path] = proof
        if original and path in replacements:
            seen.add(path)
            visit(replacements[path], path, lower, upper, active, False)
            return
        if op == "L":
            allowed = system.available(lower, upper, active)
            require(system.proves(node[1], allowed, lower, upper), "invalid leaf " + path)
            if leaf_check is not None:
                leaf_check(system, allowed, lower, upper)
            count["linear"] += 1
            return
        if op == "R":
            _, mark, left, right = node
            require(type(mark) is int and mark in system.marks, "invalid mark at " + path)
            indices = system.marks[mark]
            hi = upper.copy()
            for i in indices:
                hi[i] = 0
            visit(left, path+'0', lower, hi, active, original)
            visit(right, path+'1', lower, upper, active + [indices], original)
        elif op == "I":
            _, i, t, left, right = node
            require(type(i) is int and 0 <= i < len(lower) and type(t) is int,
                    "invalid integer split at " + path)
            require(lower[i] <= t and (upper[i] is None or t < upper[i]), path)
            lo, hi = lower.copy(), upper.copy()
            hi[i], lo[i] = t, t+1
            visit(left, path+'0', lower, hi, active, original)
            visit(right, path+'1', lo, upper, active, original)
        else:
            raise ValueError(op)
    visit(root, "", system.lower, system.upper, [])
    require(seen == set(replacements), "unreachable replacement")
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("certificates", type=Path)
    parser.add_argument("--discover", action="store_true")
    args = parser.parse_args()
    require(sha256(args.archive.read_bytes()).hexdigest() == ARCHIVE, "wrong avoidance archive")
    env = None
    if args.discover:
        import gurobipy as gp
        env = gp.Env(empty=True)
        env.setParam("OutputFlag", 0)
        env.start()
        cert = {}
    else:
        cert = json.loads(args.certificates.read_text())
    totals = Counter()
    with zipfile.ZipFile(args.archive) as archive:
        files = sorted(n for n in archive.namelist() if n.startswith("linear/") and n.endswith(".json"))
        require(len(files) == 38, "missing systems")
        for name in files:
            data = json.loads(archive.read(name))
            system = System(data)
            solver = Discovery(system, gp, env) if args.discover else None
            counts = walk(system, data['tree'], cert.setdefault(name, {}) if args.discover else cert[name], solver)
            if solver:
                solver.model.dispose()
            print(name, dict(counts), flush=True)
            totals.update(counts)
        require(set(cert) == set(files), "incorrect system inventory")
    if env is not None:
        env.dispose()
        args.certificates.write_text(json.dumps(cert, separators=(',', ':'))+'\n')
    print(f"Verified {totals['linear']} linear leaves and {totals['box']} bound conflicts across 38 systems.")


if __name__ == "__main__":
    main()
