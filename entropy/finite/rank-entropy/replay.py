"""Recompute the complete proof. Requires Python >= 3.10 and g++."""
from pathlib import Path
from subprocess import run
import sys
if not __debug__:
    raise RuntimeError("Please run without -O")
root = Path(__file__).resolve().parent
for src,output in [('verify.py','fixed.txt'),('interval.py','intervals.txt')]:
    cmd = [sys.executable,'-B',str(root/src)] if src=='verify.py' else [
        sys.executable,'-B','-c','import interval; interval.check_intervals()']
    print(f"Replaying {src}",flush=True)
    r=run(cmd,cwd=root,text=True,stdout=-1,check=True)
    assert r.stdout.splitlines()==(root/output).read_text().splitlines(),src
    print(r.stdout,end='',flush=True)
run([sys.executable,'-B',str(root/'large/audit135.py'),'--replay'],check=True)
print('All checks passed.')
