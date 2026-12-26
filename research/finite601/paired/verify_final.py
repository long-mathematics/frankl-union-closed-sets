"""Check the whole remaining odd interval, from 601 through 633."""
from itertools import chain
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify import verify
from sections import more, squares
from status import tags
from overlap import overlap
from joint import shared
from products import products
from gains import gains


if __name__ == "__main__":
    hi = 633
    folder = HERE / "sixth"
    directions = json.loads((folder / "directions.json").read_text())
    assert sum(map(len, directions)) == 690
    extra = chain(
        more(hi), squares(hi, directions), tags(hi), overlap(hi), shared(hi),
        products(hi), gains(hi),
    )
    verify(folder, hi, 599, extra, 718897)
