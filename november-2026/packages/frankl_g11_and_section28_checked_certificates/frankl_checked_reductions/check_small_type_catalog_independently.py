#!/usr/bin/env python3
import datetime,hashlib,json,subprocess,time
from pathlib import Path
H=Path(__file__).resolve().parent
data=json.loads((H/'small_type_catalog.json').read_text());rows=[str(len(data['cases']))]
for case in data['cases']:
    rows.append(' '.join(map(str,[len(case['pairs']),len(case['singletons']),*case['pairs'],*case['singletons']])))
inp=H/'small_type_catalog_replay_input.txt';inp.write_text('\n'.join(rows)+'\n')
binary=H/'verify_small_type_catalog';source=H/'verify_small_type_catalog.cpp'
cmd=['g++','-std=c++20','-O3',str(source),'-o',str(binary)]
subprocess.run(cmd,check=True);start=time.monotonic()
with inp.open() as stream:cp=subprocess.run([str(binary)],stdin=stream,capture_output=True,text=True)
(H/'small_type_catalog_replay.stderr').write_text(cp.stderr);assert cp.returncode==0,cp.stderr
r=json.loads(cp.stdout);r.update(seconds=time.monotonic()-start,compile_argv=cmd,
    source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),input_sha256=hashlib.sha256(inp.read_bytes()).hexdigest(),
    compiler_version=subprocess.check_output(['g++','--version'],text=True).splitlines()[0],utc=datetime.datetime.now(datetime.UTC).isoformat())
(H/'small_type_catalog_independent_replay.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
