"""Check all two-triple inequalities against the enumerated profiles."""
import hashlib
import json
from pathlib import Path

def check_profiles(path):
    data = Path(path).read_bytes()
    assert hashlib.sha256(data).hexdigest() == "3c24e8236d72cea1724f49f3618a2441ddfa75cf75cb4dd0fa732f83097e1c23"
    profiles = data.splitlines()
    assert len(profiles) == 88699
    rays = json.loads(Path(__file__).with_name("valid6.json").read_text())
    assert len(rays) == 42
    for ray in rays:
        assert len(ray) == 9 and all(type(v) is int for v in ray)
    limits = (6, 9, 6, 18, 9, 2, 6, 6, 1)
    for line in profiles:
        p = tuple(map(int, line.split()))
        assert len(p) == 9 and p[-1] == 1
        assert all(0 <= v <= cap for v, cap in zip(p, limits))
        for ray in rays:
            assert sum(a*b for a, b in zip(ray, p)) <= 0, (ray, p)
    print("Checked", len(rays), "inequalities on", len(profiles), "profiles")
    return rays
