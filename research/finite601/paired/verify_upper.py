"""Check the interval above 929 after verifying the 1415 ceiling."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from verify import verify, json, chain
from sections import more, squares
from status import tags
from overlap import overlap
from joint import shared

if __name__=="__main__":
    hi=1415
    directions=json.loads((here/"fifth/directions.json").read_text())
    extra=chain(more(hi),squares(hi,directions),tags(hi),overlap(hi),shared(hi))
    verify(here/"upper",hi,929,extra,717291,lower_limit=931)
