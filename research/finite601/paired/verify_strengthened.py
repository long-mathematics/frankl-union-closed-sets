"""Check the strengthened certificate, from 601 through 633."""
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
from thresholds import tails_by_size
from representations import split
from extensions import extensions
from transitions import coupled
from stars import star_rows


if __name__ == "__main__":
    lo, hi = 601, 633
    folder = HERE / "strengthened"
    directions = json.loads((HERE / "sixth" / "directions.json").read_text())
    assert sum(map(len, directions)) == 690
    extra = chain(
        more(hi), squares(hi, directions), tags(hi), overlap(hi), shared(hi),
        products(hi, lo), gains(hi, lo), tails_by_size(hi), split(hi),
        extensions(hi), coupled(hi, lo), star_rows(),
    )
    verify(folder, hi, 599, extra, 744067, lower_limit=lo)
