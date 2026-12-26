"""Check the third interval after verifying the earlier ceiling."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from verify import verify, json, chain
from sections import more, squares
from status import tags

if __name__=="__main__":
    hi=783
    directions=json.loads((here/"third/directions.json").read_text())
    extra=chain(more(hi),squares(hi,directions),tags(hi))
    verify(here/"third",hi,729,extra,699588)
