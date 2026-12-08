import json,sys
# usage: bo.py b01.json x1.json -> empty-wait runs in v8 sample time
for p,lim,off in [(sys.argv[1],(0,18.1),-0.033),(sys.argv[2],(5.7,58.4),12.67)]:
    ts=sorted({i['t'] for i in json.load(open(p))['issues'] if i['why'].startswith(sys.argv[3] if len(sys.argv)>3 else 'empty-wait') and lim[0]<=i['t']<=lim[1]})
    out=[]
    for t in ts:
        if out and t-out[-1][1]<=0.15: out[-1][1]=t
        else: out.append([t,t])
    print(p.split('/')[-1], ', '.join(f'{a+off:.2f}-{b+off:.2f}' for a,b in out))
