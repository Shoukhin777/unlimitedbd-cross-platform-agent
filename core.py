# Created and owned by Shoukhin.
import json,re
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit:raise ValueError("invalid text")
    return x
import os,platform,shutil,time,ctypes
from pathlib import Path
def parse_mem(s):
    d={}
    for line in s.splitlines():
        k,sep,v=line.partition(":")
        if k not in ("MemTotal","MemAvailable"):continue
        f=v.split()
        if not sep or k in d or len(f)!=2 or f[1]!="kB" or not f[0].isascii() or not f[0].isdecimal() or len(f[0])>16:raise ValueError("invalid memory")
        d[k]=int(f[0])*1024
    total=d.get("MemTotal");avail=d.get("MemAvailable")
    if not total or avail is None or avail>total:raise ValueError("invalid memory")
    return {"total_bytes":total,"available_bytes":avail}
def memory():
    try:
        if platform.system()=="Linux":
            with Path("/proc/meminfo").open("rb") as f:b=f.read(131073)
            if len(b)>131072:raise ValueError("memory limit")
            return parse_mem(b.decode("ascii"))
        if platform.system()=="Windows":
            class Status(ctypes.Structure):
                _fields_=[("length",ctypes.c_ulong),("load",ctypes.c_ulong)]+[(k,ctypes.c_ulonglong) for k in ("total","available","page","page_available","virtual","virtual_available","extended")]
            s=Status();s.length=ctypes.sizeof(s)
            if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(s)) or not s.total or s.available>s.total:return None
            return {"total_bytes":int(s.total),"available_bytes":int(s.available)}
    except (OSError,ValueError,AttributeError,UnicodeError):pass
    return None
def snapshot(agent,volume):
    d=shutil.disk_usage(volume)
    return {"agent":ident(agent),"at_ns":time.time_ns(),"os_family":platform.system(),"logical_cpus":os.cpu_count(),"memory":memory(),"volume":{"total_bytes":d.total,"free_bytes":d.free}}
def run(d,volume=".",output=None):
    i=ident(d["agent"]);count=num(d["samples"],1,60);interval=num(d["interval_seconds"],0,60)
    if count>1 and interval<1:raise ValueError("sampling interval required")
    if (count-1)*interval>300:raise ValueError("sampling window limit")
    path=Path(volume).resolve(strict=True)
    if not path.is_dir():raise ValueError("volume must be a directory")
    out=[]
    for n in range(count):
        r=snapshot(i,path);out.append(r)
        if output is not None:
            with Path(output).open("a",encoding="utf-8") as f:f.write(json.dumps(r,separators=(",",":"))+"\n")
        if n+1<count:time.sleep(interval)
    return {"samples":out}
