"""Run all comparison checks and both size intervals."""
from pathlib import Path
import sys,subprocess
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import tangent,weighted,parallel
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 1
    tangent.replay(n)
    weighted.replay(n)
    parallel.run(n)
    for path in ('audit.py','weighted_audit.py','extra.py','sizeaudit.py','cross.py','audit_edge.py'):
        subprocess.run([sys.executable,'-IB',str(here/path)],check=True)
