import numpy as np, wave, json
sr=48000
A=np.fromfile("src48.f32",dtype="<f4").reshape(-1,2)
total=len(A)/sr
cuts=json.load(open("cuts_snapped.json"))
cuts=sorted([(c[0],c[1]) for c in cuts])
segs=[];p=0.0
for a,b in cuts:
    segs.append((p,a)); p=b
segs.append((p,total))
json.dump(segs,open("segs.json","w"))
X=int(0.07*sr)  # ~2 kare capraz solma
half=X//2
parts=[]
cur=None
out=[]
for i,(s,e) in enumerate(segs):
    s_i=int(round(s*sr));e_i=int(round(e*sr))
    seg=A[s_i:e_i].copy()
    if i>0:
        # onceki parcanin kuyrugu: kesimden sonraki 'half' ornek (silinen kisim) -> fade out; bu parcanin basi 'half' oncesi fade in
        prev_e=int(round(segs[i-1][1]*sr))
        tail=A[prev_e-half:prev_e+half]  # prev bitisi etrafinda
        head=A[s_i-half:s_i+half]
        fo=np.cos(np.linspace(0,np.pi/2,2*half))[:,None];fi=np.sin(np.linspace(0,np.pi/2,2*half))[:,None]
        xf=tail*fo+head*fi
        # yerlestir: onceki ciktinin son half ornegini sil, xf'i ekle (2*half), bu parcanin ilk half ornegini at
        out[-1]=out[-1][:-half]
        out.append(xf)
        seg=seg[half:]
    out.append(seg)
Y=np.concatenate(out)
print("sure",len(Y)/sr,"kaynak",total)
pcm=Y.astype("<f4")
# wave modulu f32 yazamaz -> ffmpeg ile ham veriden
open("speech.f32","wb").write(pcm.tobytes())
