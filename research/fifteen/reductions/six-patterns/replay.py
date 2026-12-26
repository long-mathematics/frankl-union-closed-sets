"""Replay certificates and diagnostics in independent Python processes."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess,sys

root=Path(__file__).resolve().parent
commands=['verify.py D2 1 4','verify.py P2 1 4','upper/verifyaxis.py','upper/auditaxis.py','upper/verifyhigh.py','upper/verifyband.py','upper/verifyjoint.py','upper/auditfaces.py','upper/iverify.py','verifylone.py D2','verifylone.py P2','verifymini.py D2','verifymini.py P2','upper/xverify.py']

def run(command):
    return subprocess.check_output([sys.executable,'-IB',*command.split()],cwd=root)

if __name__=='__main__':
    jobs=int(sys.argv[1]) if len(sys.argv)>1 else 1
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        for result in pool.map(run,commands):
            sys.stdout.buffer.write(result)
            sys.stdout.buffer.flush()
