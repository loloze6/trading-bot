"""Runs a command; writes its wall time and highest memory (the largest process) to a file. meter.py OUT.json CMD..."""
import json,resource,subprocess,sys,time,datetime
t=time.time(); s=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"); r=subprocess.run(sys.argv[2:])
json.dump({"cmd":sys.argv[2:],"started":s,"seconds":round(time.time()-t,1),"exit":r.returncode,"peak_gb":round(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/2**20,3)},open(sys.argv[1],"w"),indent=1)
