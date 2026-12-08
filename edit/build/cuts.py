import numpy as np, wave, json, sys
sys.path.insert(0,'.')
import importlib, cfg
importlib.reload(cfg)
def load(p):
    w=wave.open(p);n=w.getnframes();sr=w.getframerate();ch=w.getnchannels();sw=w.getsampwidth()
    raw=w.readframes(n)
    return raw,sr,ch,sw
w=wave.open("../ses16.wav");a16=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
def snap(t,win=0.12):
    # minimum energy (10ms hop) near t, 16k
    s=int((t-win)*16000);e=int((t+win)*16000)
    best=None
    for j in range(s,e-160,80):
        r=np.sqrt(np.mean(a16[j:j+160]**2))
        if best is None or r<best[0]: best=(r,j+80)
    return best[1]/16000
extra=[]
try:
    extra=json.load(open("extra_cuts.json"))
except Exception: pass
cuts=[(a,b,l,r) for a,b,l,r in cfg.CUTS]+[tuple(x) for x in extra]
cuts.sort()
out=[]
for a,b,l,r in cuts:
    sa,sb=snap(a),snap(b)
    if l=='editor notu': sb=b
    # kare izgarasi 30 fps
    sa=round(sa*30)/30; sb=round(sb*30)/30
    out.append((sa,sb,l,r,a,b))
json.dump(out,open("cuts_snapped.json","w"),ensure_ascii=False,indent=1)
tot=sum(b-a for a,b,*_ in out)
print(len(out),"kesim",round(tot,1),"sn")
for x in out: print(round(x[0],2),round(x[1],2),x[2],"(istenen",x[4],x[5],")")
