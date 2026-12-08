import json,re,sys
sys.argv=[sys.argv[0]]
exec(open("visual.py").read().split("# ------------------------------------------------ kartlar")[0])  # M, CUT
D=json.load(open("../dokum.json"))
FIX=[
("Hiçbir geçmiş olmayan 0 bir Instagram","Hiçbir geçmişi olmayan sıfır bir Instagram"),
("masa da","masada"),("radar sisteme,","radar sistemi,"),("gerektiğinin nedenleriyle","gerektiğini nedenleriyle"),
("videoları neden attı?","videoları neden attığı."),("öğrencileri merişiyor","öğrencilerim erişiyor"),
("kendi algoritmasına edecek 0 bir instagram","kendi algoritmasını eğitecek sıfır bir Instagram"),
("algoritmalar çok geliştir","algoritmalar çok gelişti"),("kendi faydamızı olan","kendi faydamıza olan"),
("Burn hesap","Burner hesap"),("bir nişe öğretmiyorum","bir niş öğretmiyorum"),("video dinini","video dilini"),
("tekürün","tek ürün"),("şopifay","Shopify"),("içeri küreten","içerik üreten"),("Kaydı etme","Kaydetme"),
("herhangi bir yok","herhangi biri yok"),("YGC'ye","UGC'ye"),("daha talep olduğunu bilmediğim","talep olduğunu bildiğimiz"),
("eğittiniz videolar","eğittiğimiz videolar"),("dikkat çekecimi","dikkat çekici mi"),("Farktaya","Farklı"),
("Belftığı, germa","Bel fıtığı germe"),("en güzel yanında şu","en güzel yanı şu"),("En kötü ürünleri","En iyi ürünleri"),
("pazarlamaçlarıyla","pazarlama açılarıyla"),("hangi yürü neden","hangi ürünü neden"),("günler haftalara yırmaya","günler haftalar harcamaya"),
("İngilizce'ye","İngilizceye"),("Almanca'ye","Almancaya"),("Türkçe'ye","Türkçeye"),
("Martina aynı şekilde Bördün Kopyası","GittiGidiyor aynı şekilde eBay'in kopyası"),("Gitti gidiyor ebay.","GittiGidiyor, eBay."),
("Organikişleri kürmetmiş","Organik içerikleri kürate etmiş"),("GT6","GTA 6"),("yol arıtası","yol haritası"),
("takdir ederseniz","tahmin ederseniz"),("işin o kesim","işi o kesim"),("EI","AI"),("dikkatle atıcı","dikkat dağıtıcı"),
("onsur","unsur"),("açıklama ve sabit diyorum","açıklama ve sabit yorum"),("hangarı işler","angarya işler"),
("kafa yorma.","kafa yormaya."),("alamet farikası tek kişilik e-ticaret markalarını","alamet-i farikası tek kişilik e-ticaret markalarının"),
("ölçeye de","ölçeğe de"),("reklam mitni","reklam metni"),("Anglia","angarya"),("kütüphanisinden","kütüphanesinden"),
("işin temel üzünde","işin temel özünde"),("sahaba açtık","hesabı açtık"),("Ardığından da tüm sürece otomasyona bıraktı","Ardından da tüm süreci otomasyona bıraktık"),
("içeri küretmeye","içerik üretmeye"),("zekatını vermeyi itiyor","zekâtını vermeye itiyor"),("yeni bir ürüm","yeni bir ürün"),
("çağırıp,","çağrı,"),("tesletme","test etme"),("real ","reel "),("Peliş","Pelüş"),("oynamadı","oyun matı"),("yatağa geliyor","yatağı geliyor"),
("snark baby","Snugg Babby"),("37'sine eledi","37'sini eledi"),("bir kriteğin içinde olduğunda belirtti","bir kriterin içinde olduğunu da belirtti"),
("yapay zekaylı","yapay zekâlı"),("Hocam ürün yok. Ne satalım","Hocam ürün yok. Ne satalım"),
]
def fix(t):
    for a,b in FIX: t=t.replace(a,b)
    return re.sub(r"\s+"," ",t).strip()
SKIP=[(36.0,51.0),(678.0,742.7)]  # AI ses sahneleri (ekranda kendi metni var)
def kept(w):
    m=(w["s"]+w["e"])/2
    for a,b in CUT:
        if a<=m<b: return False
    return True
def inskip(t):
    return any(a<=t<=b for a,b in SKIP)
def wrap(text,maxc=46):
    ws=text.split();lines=[];cur=""
    for w in ws:
        if len(cur)+len(w)+1<=maxc or not cur: cur=(cur+" "+w).strip()
        else: lines.append(cur);cur=w
    lines.append(cur)
    return lines
cues=[]
for s in D:
    if inskip(s["start"]): continue
    ws=[w for w in s["words"] if kept(w)]
    if not ws: continue
    full=len(ws)==len(s["words"])
    txt=fix(s["text"]) if full else fix("".join(w["w"] for w in ws))
    # cok uzunsa ikiye bol
    if len(txt)>92:
        words=txt.split();h=len(words)//2
        parts=[(" ".join(words[:h]),ws[0]["s"],ws[len(ws)*h//len(words)]["s"] if False else None),(" ".join(words[h:]),None,ws[-1]["e"])]
        mid=ws[min(len(ws)-1,len(ws)*h//len(words))]["s"]
        cues.append((ws[0]["s"],mid,words[:h] and " ".join(words[:h])))
        cues.append((mid,ws[-1]["e"]," ".join(words[h:])))
    else:
        cues.append((ws[0]["s"],ws[-1]["e"],txt))
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
ev=[]
prev_end=-1
for a,b,txt in cues:
    oa,ob=M(a),M(b)
    ob=max(ob,oa+1.0)
    ob=ob+0.12 # kisa tut
    if oa<prev_end: oa=prev_end
    if ob-oa<0.4: continue
    prev_end=ob
    lines=wrap(txt)
    if len(lines)>2: lines=[" ".join(lines[:len(lines)//2+len(lines)%2])," ".join(lines[len(lines)//2+len(lines)%2:])]
    if oa<0.5: continue
    ev.append(f"Dialogue: 0,{ts(oa)},{ts(ob)},Alt,,0,0,0,,{(chr(92)+'N').join(lines)}")
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Alt,Inter,44,&H00FFFFFF,&H00FFFFFF,&H8C000000,&H00000000,-1,0,0,0,100,100,0,0,3,12,0,2,160,160,44,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open("altyazi.ass","w").write(hdr+"\n".join(ev)+"\n")
print(len(ev),"altyazi")
