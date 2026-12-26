"""Check the second interval after verifying the earlier ceiling."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from verify import verify, json, chain
from sections import more, squares

if __name__=="__main__":
    hi=839
    directions=json.loads((here/"directions.json").read_text())
    extra=chain(more(hi),squares(hi,directions))
    verify(here/"second",hi,781,extra,684996)
