import sys
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from triangle import check_all
from bounds import check
check_all()
check('lower.json',range(33,101,2))
check('upper.json',range(101,202,2))
print('PASS: every odd size 33 to 201, at least 16 distinct nonzero columns, empty member present')
