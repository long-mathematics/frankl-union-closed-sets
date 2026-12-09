#!/usr/bin/env python3
"""Sample research processes and global resource availability until explicitly stopped."""
import datetime,json,time
from pathlib import Path
H=Path(__file__).resolve().parent
ROOT=str(H.parents[1])
with (H/'memory_samples.jsonl').open('a',buffering=1) as stream:
 while not (H/'STOP_MONITOR').exists():
  records=[]
  for p in Path('/proc').iterdir():
   if not p.name.isdigit():continue
   try:
    cmd=(p/'cmdline').read_bytes().replace(b'\0',b' ').decode(errors='replace')
    cwd=str((p/'cwd').resolve())
    if not (ROOT in cmd or cwd.startswith(ROOT)) or 'monitor.py' in cmd:continue
    s=dict(line.split(':',1) for line in (p/'status').read_text().splitlines() if ':' in line)
    if s['Name'].strip() in ['bash','time']:continue
    records.append({'pid':int(p.name),'name':s['Name'].strip(),'rss_kib':int(s.get('VmRSS','0 kB').split()[0]),'peak_rss_kib':int(s.get('VmHWM','0 kB').split()[0])})
   except (OSError,ValueError):pass
  mem=dict(line.split(':',1) for line in Path('/proc/meminfo').read_text().splitlines())
  stream.write(json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'available_kib':int(mem['MemAvailable'].split()[0]),'swap_free_kib':int(mem['SwapFree'].split()[0]),'loadavg':Path('/proc/loadavg').read_text().strip(),'processes':records})+'\n')
  time.sleep(5)
