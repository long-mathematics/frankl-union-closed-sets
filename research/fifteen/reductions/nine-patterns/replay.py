"""Replay all five groups of proofs in independent Python processes."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess,sys

root=Path(__file__).resolve().parent
commands=['check.py','upper/check.py','upper/fours.py','lift/verify.py D2 2','lift/verify.py P2 2']

def run(command):
    return subprocess.check_output([sys.executable,'-IB',*command.split()],cwd=root)

if __name__=='__main__':
    jobs=int(sys.argv[1]) if len(sys.argv)>1 else 1
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        for result in pool.map(run,commands):
            sys.stdout.buffer.write(result)
            sys.stdout.buffer.flush()
