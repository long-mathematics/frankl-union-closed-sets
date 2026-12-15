"""Extra exact checks on Shao--Zhou v1. Supply the pinned certificate.zip."""
from fractions import Fraction as Q
import hashlib
from pathlib import Path
import sys
import tempfile
import zipfile

SHA = "d63b7a6ecab39c20d0a2e7b691bac3b1b0ffc04c6edf47bb51590fe44dc2116c"
rates = [206639698, 284208736, 1560983479, 1483135049, 840615685,
         812912827, 420594182, 1465280351]


def audit(tmp):
    sys.path.insert(0, str(tmp / "certificate"))
    import core
    import verify
    import verify_duo as duo

    gaps = []

    def observe(fn, pos):
        def run(*args):
            gap, count = fn(*args)
            upper = args[pos][1]
            assert isinstance(gap, Q) and isinstance(upper, Q) and upper > 0
            gaps.append(gap / upper**2)
            return gap, count
        return run

    duo.block = observe(duo.block, 6)
    duo.duoblock = observe(duo.duoblock, 7)
    verify.tail()
    assert len(gaps) == 637 and min(gaps) > Q(".000332")
    print("Minimum gap / upper endpoint squared, floored in 10^-9:",
          min(gaps) * 10**9 // 1, flush=True)
    s, N = Q(".5958"), Q("1.515")
    z0 = Q(".0000018")
    import json
    rows = json.loads((core.DATA / "duogain124.json").read_text(),
                      parse_float=Q, parse_int=Q)["groups"]
    assert all(band[0][0] == z0 for band in rows)
    z = Q("1.415")*z0
    C = 2*N*s - core.B - 1 + Q(".124")*Q(".1316") - Q(".000024")
    C -= 2*Q(".124")*(Q(".315")+100*z/Q(".723"))/(2*Q(".69314"))
    assert core.LN2[0] >= Q(".69314")
    duo.small(s, N, Q(".1"), C, z)
    assert C > 24*N*z and C*Q(".000001") > N*z*z
    print("Small end passed at reserve 0.000024", flush=True)

    original = core.section
    seen = []

    def section(*args):
        paths, rate, count = original(*args)
        idx = args[1]
        assert isinstance(rate, Q) and rate * 10**13 // 1 == rates[idx]
        seen.append(idx)
        print("Rate in 10^-13, floored:", rates[idx], flush=True)
        return paths, rate, count

    core.section = section
    paths = core.core(tmp, verify.RHO)
    assert seen == list(range(8))
    groups = verify.collect(paths, tmp)
    assert len(groups) == 46
    print("Extra checks passed. Replay the ten-atom tests separately.")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Use python3 -IBS margins.py /path/to/certificate.zip")
    archive = Path(sys.argv[1])
    if hashlib.sha256(archive.read_bytes()).hexdigest() != SHA:
        raise SystemExit("Unexpected upstream archive")
    with tempfile.TemporaryDirectory() as d, zipfile.ZipFile(archive) as source:
        source.extractall(d)
        audit(Path(d).resolve())
