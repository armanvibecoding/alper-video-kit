import json, math, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
cuts=json.load(open("cuts_snapped.json"))
CUT=sorted([(c[0],c[1]) for c in cuts])
def M(t):
    """kaynak sn -> cikis sn"""
    o=t
    for a,b in CUT:
        if t>=b: o-=(b-a)
        elif t>a: o-=(t-a)
    return o
SRC_DUR=822.6
OUT_DUR=M(SRC_DUR)
F_B="fonts/Inter-Bold.ttf";F_M="fonts/Inter-Medium.ttf"
ACC=(255,138,76)
# ------------------------------------------------ kartlar
def pill(text,path,size=40,accent=None):
    f=ImageFont.truetype(F_B,size)
    d=ImageDraw.Draw(Image.new("RGBA",(10,10)))
    w=d.textlength(text,font=f)
    padx,pady=34,20
    W=int(w+2*padx+14);H=int(size*1.25+2*pady)
    S=2
    im=Image.new("RGBA",(W*S,H*S),(0,0,0,0));dr=ImageDraw.Draw(im)
    dr.rounded_rectangle((0,0,W*S-1,H*S-1),radius=H*S//2,fill=(12,10,14,215),outline=(255,255,255,50),width=2*S)
    dr.ellipse((padx*S-6*S, H*S//2-7*S, padx*S+8*S, H*S//2+7*S),fill=ACC+(255,))
    ff=ImageFont.truetype(F_B,size*S)
    dr.text(((padx+14)*S,pady*S-2*S),text,font=ff,fill=(255,255,255,255))
    im=im.resize((W,H),Image.LANCZOS);im.save(path);return W,H
def title(lines,path,size=88):
    ff=ImageFont.truetype(F_B,size)
    d=ImageDraw.Draw(Image.new("RGBA",(10,10)))
    ws=[sum(d.textlength(t,font=ff) for t,_ in ln) for ln in lines]
    W=int(max(ws)+120);H=int(len(lines)*size*1.2+70)
    S=2
    im=Image.new("RGBA",(W*S,H*S),(0,0,0,0));dr=ImageDraw.Draw(im)
    dr.rounded_rectangle((0,0,W*S-1,H*S-1),radius=34*S,fill=(10,8,12,200),outline=(255,255,255,45),width=2*S)
    fS=ImageFont.truetype(F_B,size*S)
    y=int(35*S)
    for ln in lines:
        x=60*S
        for txt,acc in ln:
            dr.text((x,y),txt,font=fS,fill=(ACC if acc else (255,255,255))+(255,))
            x+=dr.textlength(txt,font=fS)
        y+=int(size*1.2*S)
    im=im.resize((W,H),Image.LANCZOS);im.save(path);return W,H
KEY=[ # (kaynak sn, metin, sure)
 (349.5,"Peki bu kadar insan neden yapamıyor?",2.9),
 (353.2,"Netflix · GTA 6 · sınırsız içerik",2.8),
 (359.0,"Oturup çalışan kazanıyor",3.0),
 (378.3,"Seçim size ait",2.6),
 (382.5,"Eğitim ve danışmanlık: açıklamada",3.0),
 (407.7,"Tek kişilik e-ticaret markaları",2.8),
 (413.2,"Öğrencilerin %90-95'i tek başına başlıyor",3.2),
 (437.0,"Herkes e-ticarete yönelecek",3.0),
 (449.9,"Bugünden başlayan öne geçer",3.0),
 (455.5,"Dünyaya adapte olmak şart",3.0),
 (484.8,"Algoritma: alışveriş bağımlısı",2.8),
 (505.8,"Adım atmak şart",2.6),
 (514.0,"Aksiyon yoksa hiçbir şeyin anlamı yok",3.2),
 (753.5,"Ürünü nasıl anlatacağımızı da verdi",3.0),
 (759.4,"Videosu yapay zekayla üretilebilir",3.0),
 (764.2,"Ürünler ayağıma geliyor",2.8),
 (768.9,"Birebir danışmanlık öğrencileri kullanıyor",3.2),
 (777.8,"Birebir danışmanlık: açıklama ve sabit yorum",3.6),
 (785.2,"Aksiyona hazır, sermayesi olanlar",3.4),
 (791.3,"Açıklamadaki detayları kontrol edin",3.0),
 (801.4,"500 beğeni gelirse ürünü satmayı deneyeceğiz",3.8),
 (812.3,"Sürpriz: açıklamalarda",2.8),
]
ov=[]  # (png, x, y, out_start, dur)
W_,H_=title([[("Ürün bulma derdini",False)],[("sonsuza kadar ",False),("çözdüm",True)]],"cards/hook.png")
ov.append(("cards/hook.png",int(1010-W_/2),600,M(0.3),3.4,"hook"))
for i,(t,txt,d) in enumerate(KEY):
    p=f"cards/k{i:02d}.png"
    w,h=pill(txt,p)
    ov.append((p,int(960-w/2),800,M(t),d,"kart"))
# ------------------------------------------------ sayi yamalari
def patch_bg(bgpath,box):
    im=Image.open(bgpath).convert("RGB");x0,y0,x1,y1=box
    reg=np.array(im.crop((1310,y0,1400,y1))).astype(np.float32)
    row=np.median(reg,axis=1)  # satir basina medyan
    out=np.repeat(row[:,None,:],x1-x0,axis=1).astype(np.uint8)
    return Image.fromarray(out)
def make_patch(bgpath,box,lines,color,path,y0line=0,size=26,x_text=638,ycs=(593,627)):
    x0,y0,x1,y1=box
    base=patch_bg(bgpath,box).convert("RGBA")
    d=ImageDraw.Draw(base);f=ImageFont.truetype(F_M,size)
    for ln,yc in zip(lines,ycs):
        d.text((x_text-x0,yc-y0),ln,font=f,fill=color+(255,),anchor="lm")
    # kenarlari yumusat
    mask=Image.new("L",base.size,255)
    m=ImageDraw.Draw(mask);m.rectangle((0,0,base.width-1,base.height-1),outline=0,width=1)
    mask=mask.filter(ImageFilter.GaussianBlur(3))
    base.putalpha(mask);base.save(path);return base.size
B1=(622,570,1300,652)
make_patch("bg683.png",B1,["Seksen beş reel inceledik, otuz dokuz aday","yakaladı sistem."],(255,255,255),"cards/p1.png")
ov.append(("cards/p1.png",B1[0],B1[1],M(680.0),M(686.8)-M(680.0),"yama"))
B2=(622,570,1300,652)
make_patch("bg714.png",B2,["Kalan dört adayın en güçlüsü bu."],(128,128,134),"cards/p2a.png",ycs=(593,))
make_patch("bg714.png",B2,["Kalan dört adayın en güçlüsü bu."],(255,255,255),"cards/p2b.png",ycs=(593,))
ov.append(("cards/p2a.png",B2[0],B2[1],M(708.0),M(717.13)-M(708.0),"yama"))
ov.append(("cards/p2b.png",B2[0],B2[1],M(717.13),M(719.6)-M(717.13),"yama"))
# ------------------------------------------------ zoom pencereleri (kaynak sn)
Z=[]  # (a,b,z0,z1,ax,ay)
Z+=[(0.0,3.6,1.00,1.10,.92,.35),(3.6,4.2,1.10,1.00,.92,.35),
    (4.9,5.4,1.00,1.15,.92,.40),(5.4,8.3,1.15,1.17,.92,.40),(8.3,8.9,1.17,1.00,.92,.40),
    (13.6,14.1,1.00,1.15,.92,.38),(14.1,18.3,1.15,1.17,.92,.38),(18.3,18.9,1.17,1.00,.92,.38)]
def slow(a,b,step=8.0):
    t=a;k=0
    anchors=[(.90,.55),(.95,.40),(.88,.65),(.96,.50)]
    while t<b-1:
        e=min(t+step,b)
        ax,ay=anchors[k%4]
        Z.append((t,e,1.0,1.08,ax,ay) if k%2==0 else (t,e,1.08,1.0,ax,ay))
        t=e;k+=1
slow(342.0,482.0);slow(744.0,822.0)
# cikis zamanina cevir, ust uste binenleri ele
Zo=[(M(a),M(b),z0,z1,ax,ay) for a,b,z0,z1,ax,ay in Z if M(b)-M(a)>0.05]
def ease(a,b):
    p=f"clip((t-{a:.3f})/{b-a:.3f},0,1)"
    return f"({p}*{p}*(3-2*{p}))"
zt=[];axt=[];ayt=[]
for a,b,z0,z1,ax,ay in Zo:
    e=ease(a,b)
    zt.append(f"between(t,{a:.3f},{b:.3f})*({z0-1}+({z1-z0})*{e})")
    axt.append(f"between(t,{a:.3f},{b:.3f})*{ax}")
    ayt.append(f"between(t,{a:.3f},{b:.3f})*{ay}")
ZE="(1+"+"+".join(zt)+")"
AX="("+"+".join(axt)+")";AY="("+"+".join(ayt)+")"
json.dump({"OUT_DUR":OUT_DUR},open("meta.json","w"))
# ------------------------------------------------ filtre grafi
def write_graph(path="graph.txt"):
    ch=[]
    zf=f"scale=w='2*trunc(1920*{ZE}/2)':h='2*trunc(1080*{ZE}/2)':eval=frame:flags=bicubic,crop=1920:1080:x='(iw-1920)*{AX}':y='(ih-1080)*{AY}'"
    ch.append(f"[0:v]{zf},format=yuv420p[z]")
    last="z"
    for k,(png,x,y,st,dur,kind) in enumerate(ov):
        fin=0.22 if kind!="yama" else 0.0
        fo=0.25 if kind!="yama" else 0.0
        f=f"[{k+1}:v]format=rgba"
        if fin: f+=f",fade=t=in:st=0:d={fin}:alpha=1"
        if fo: f+=f",fade=t=out:st={dur-fo:.3f}:d={fo}:alpha=1"
        f+=f",setpts=PTS+{st:.3f}/TB[c{k}]"
        ch.append(f)
        ch.append(f"[{last}][c{k}]overlay=x={x}:y={y}:eof_action=pass:repeatlast=0[o{k}]")
        last=f"o{k}"
    ch.append(f"[{last}]subtitles=altyazi.ass:fontsdir=fonts[v]")
    open(path,"w").write(";\n".join(ch))
write_graph()
json.dump([(p,x,y,st,dur) for p,x,y,st,dur,k in ov],open("overlays.json","w"))
print("cikis suresi",OUT_DUR,"overlay",len(ov))
