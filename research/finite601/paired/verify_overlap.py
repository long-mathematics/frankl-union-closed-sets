"""Check the fourth interval after verifying the earlier ceiling."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from verify import verify, json, chain
from sections import more, squares
from status import tags
from overlap import overlap

if __name__=="__main__":
    hi=733
    directions=json.loads((here/"fourth/directions.json").read_text())
    extra=chain(more(hi),squares(hi,directions),tags(hi),overlap(hi))
    verify(here/"fourth",hi,681,extra,704022)
