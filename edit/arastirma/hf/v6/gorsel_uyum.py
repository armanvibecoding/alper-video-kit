"""Görsel uyum kapısı (team-lead 2026-12-08, V9-YON §6): her sahnede görsel kaynağı ile o anki konuşma yan yana.
Kurallar
  R1  reel / ürün karesi (assets/v7/*.mp4, assets/v8/st*.jpg) yalnız konuşma video ya da ürün anlatırken
      -> sahne penceresindeki sözde VIDEO_KW kelimelerinden biri yoksa BULGU
  R2  bebek/çocuk karesi üstüne vurgu (halka, lit, tik, kalp, nişangâh, rozet) ya da çember çerçeve -> BULGU
  R3  bebek/çocuk karesi, konuşma o ürünü (BABY_KW) anlatmıyorsa ve sahnede soyut etiket var -> BULGU
  R4  nişangâh (iç içe halka + artı) reel/fotoğraf karesinin üstünde -> BULGU (01:23 köpek yüzüne nişangâh)
  R5  kaynak telefon yansıması (program kamerası telefonu gösteriyor) bebek/çocuk akışı sırasında -> BULGU (envanter CHILD_SRC, 1 fps gözle)
  R6  söz "Türkiye/Türk" + ABD bayraklı reel (US_FLAG) -> BULGU (03:19)
  R7  söz karamsar (karanlık, üzgün, işsiz…) + sevimli hayvan/ürün reeli -> BULGU (06:27 ton çelişkisi)
  R8  ABD bayraklı reel/kare (US_FLAG) her yerde -> BULGU (v9c: 05:11, 06:33 ABD bayraklı yavru)
  R9  köpek reeli/karesi (DOG) ya da kaynak telefonda köpek akışı (DOG_SRC) -> BULGU (v9c: köpek baskın + 10:30 "bu ürünü" üstünde köpek)
  R0  blok mp4'ü html/js'den eski (vgen blokları: önce vgen.py NAME ile html üret) -> BULGU (video eski içeriği gösterir; 03:23 ağlayan bebek böyle kaçtı)
Girdi: bloklar.tsv'deki blok html+js (sahne = data-f taşıyan üst düzey div), kelimeler.json (whisper kelime zamanları).
Çıktı: arastirma/hf/GORSEL-UYUM.md (tablo) + konsola bulgu sayısı; bulgu varsa çıkış 1.
usage: gorsel_uyum.py [blok ...]   (boş = bloklar.tsv'deki tümü; aynı aralığı örten sonraki blok öncekini ezer)"""
import json, re, sys
from pathlib import Path
H0 = Path(__file__).resolve().parent
H = Path(__import__("os").environ.get("GU_SRC", H0))  # GU_SRC = frozen copy of block sources (break test)
PARCA = H0.parents[2] / "v6-parca"
BABY = {"f1", "f3", "f4", "t1", "t2", "t3", "t4", "t6", "t7", "t8",  # v7 reels are feed recordings: baby/child appears later in f1 t1 t3 t4 t6 t7 (4 fps scan 2026-12-08); clean loops = assets/v9/c_*.mp4
        "st2", "st3", "st11", "st13", "st14", "st15", "st20", "st21", "st22"}  # envanter 2026-12-08 (gözle)
VIDEO_KW = re.compile(r"video|reel|ürün|içerik|keşfet|akış|kalıp|marka|influencer|ugc|test|reklam|sat|mağaza|çek|izlen|viral|beğen|algoritma|eğit|tarz|kayd|paylaş|yorum|takip|hesap|bul", re.I)
CHILD_SRC = [(59, 78), (109, 111), (114, 130), (250, 269), (419, 441), (519, 550), (573.9, 577)]  # source phone shows baby/child (F s, 1 fps contact 2026-12-08)
US_FLAG = {"f2", "t5", "t6", "c_f2", "c_t5", "c_t6", "st2", "st8", "st9", "st10", "st22"}  # US flag in frame (v9c gözle: reels 4 fps + st kontak)
DOG = {"t3", "t4", "c_t3", "c_t4", "f2", "t5", "t6", "c_f2", "c_t5", "c_t6", "st4", "st5", "st6", "st7", "st8", "st9", "st10", "st18", "st19", "st23"}
DOG_SRC = [(77, 105.5), (137, 139.5), (151, 157.5), (232, 235.5), (451, 461)]  # source phone shows dogs (F s, 0.5 fps telefon kontak 2026-12-08 v9c)
TR_KW = re.compile(r"türkiye|\btürk", re.I)
DARK_KW = re.compile(r"karanlık|üzgün|işsiz|kaybed|korku|felaket", re.I)
CROSS = re.compile(r"<svg(?:(?!</svg>).)*?<circle(?:(?!</svg>).)*?<circle(?:(?!</svg>).)*?(?:<line|<path d=\"M\d+ \d+ ?[VH])", re.S)
BABY_KW = re.compile(r"bebek|çocuk|anne|banyo|bath|baby|kid", re.I)
OVL_JS = re.compile(r"lit\(|boxShadow|f4845d|strokeDash|scale: 1\.6|check|heart|nisan|crosshair", re.I)
OVL_HTML = re.compile(r'data-ik="(check|heart|crosshair|target)"|class="(ycok|ybadge|vfoc|xbub)|border-radius: 50%[^"]*url\(assets/v8|url\(assets/v8/[^)]*\)[^"]*border-radius: 50%', re.I)
W = [tuple(x) for x in json.loads((H0 / "kelimeler.json").read_text())]  # (start, end, word)
G = json.loads((H0 / "hizlandir.json").read_text())["gaps_out1x"]


def deliv(F):
    x = F + 7.5; r = x
    for a, b, k in G:
        if k == "tts" and x > a: r -= (min(x, b) - a) * (1 - 1 / 1.1)
    return r


def mmss(s): return f"{int(s // 60)}:{s % 60:05.2f}"


EXCL = set(sys.argv[sys.argv.index("--exclude") + 1].split(",")) if "--exclude" in sys.argv else set()


def blocks():
    out = []
    for l in Path(__import__("os").environ.get("GU_TSV", H / "bloklar.tsv")).read_text().split("\n"):
        p = l.split()
        if len(p) == 3 and p[0] not in EXCL: out.append((p[0], int(p[1]) / 30, int(p[2]) / 30))
    return out


def scenes(name):
    html = (H / f"{name}.html").read_text() if (H / f"{name}.html").exists() else ""
    js = (H / f"{name}.js").read_text() if (H / f"{name}.js").exists() else ""
    if name == "a1":  # a1.html is a whole page: script inside
        js = html
    lines = html.split("\n")
    starts = [i for i, l in enumerate(lines) if re.match(r'\s{0,8}<div id="[^"]+"[^>]*data-f="[\d.]+,[\d.]+"', l) and "camL" not in l]
    res = []
    for k, i in enumerate(starts):
        j = starts[k + 1] if k + 1 < len(starts) else len(lines)
        sl = "\n".join(lines[i:j])
        m = re.search(r'id="([^"]+)"[^>]*data-f="([\d.]+),([\d.]+)"', lines[i])
        sid, t0, t1 = m.group(1), float(m.group(2)), float(m.group(3)) - 0.1
        assets = sorted(set(a or b for a, b in re.findall(r"assets/v[78]/(st_n\d+|[a-z]+\d+)\.(?:mp4|jpg)|assets/v9/(c_[a-z]+\d+)\.mp4", sl)))
        ids = set(re.findall(r'id="([^"]+)"', sl))
        js_ovl = [l for l in js.split("\n") if OVL_JS.search(l) and any(f'#{x}"' in l or f"#{x} " in l or f"#{x}," in l or f"'#{x}'" in l for x in ids)]
        ovl = bool(OVL_HTML.search(sl)) or bool(js_ovl)
        labels = [re.sub(r"<[^>]+>", "", t).strip() for t in re.findall(r'<b[^>]*>(.*?)</b>|class="vtag[^"]*"[^>]*>(.*?)</div>', sl) for t in (t if isinstance(t, tuple) else (t,)) if t]
        cross = bool(CROSS.search(sl))
        res.append((name, sid, t0, t1, assets, ovl, [x for x in labels if x], cross))
    return res


def phone_cams():
    """(t0, t1) spans where a program camera shows the source phone (x 90-420 of the plate)."""
    out = []
    for js in H.glob("*.js"):
        for m in re.finditer(r"camShow\(([\d.]+), ([\d.]+), \[(\d+), \d+, (\d+), \d+\], \[(\d+), \d+, ([\d.]+)\], \[(\d+), \d+, ([\d.]+)\]\)", js.read_text()):
            t0, t1, _, w, cxa, za, cxb, zb = map(float, m.groups())
            if any(cx - w / 2 / z < 420 and cx + w / 2 / z > 90 for cx, z in ((cxa, za), (cxb, zb))): out.append((js.stem, t0, t1, 0.0))
    sys.path.insert(0, str(H)); import vgen
    for sc in vgen.S:
        if sc["k"] == "P" and any(c[0] - 960 / c[2] < 420 for c in (sc["a"], sc["b"])):
            a, b = sc["t"]; ps = getattr(vgen, "PLATE_SRC", {})
            nm = next((n for n, (fa, fb) in vgen.PBLK.items() if abs(fa / 30 - a) < 0.05), None)
            off = ps[nm] - vgen.PBLK[nm][0] / 30 if nm in ps else 0.0  # v9c: b-roll plate from another source time
            out.append(("vgen", a, b, off))
    return out


def speech(t0, t1):
    return " ".join(w for s, e, w in W if e >= t0 - 0.3 and s <= t1 + 0.3)


def main(sel):
    bl = blocks()
    if sel: bl = [b for b in bl if b[0] in sel]
    rows = []
    stale = []
    if True:  # R0: rendered block older than its source -> the video shows old content
        for name, F0, F1 in bl:
            mp4 = PARCA / f"{name}.mp4"
            src = [H / f"{name}.html", H / f"{name}.js"]
            if not mp4.exists() or any(f.exists() and f.stat().st_mtime > mp4.stat().st_mtime for f in src): stale.append(name)
    for name, F0, F1 in bl:
        for sc in scenes(name):
            rows.append(sc + (F0, F1))
    # later blocks in bloklar.tsv override earlier ones over their range (same as birlestir_video)
    # stacking order = birlestir_video.py: blocks sorted by start frame (stable on tsv order); later = on top
    order = {b[0]: i for i, b in enumerate(sorted(blocks(), key=lambda b: b[1]))}
    live = []
    for r in rows:
        name, sid, t0, t1 = r[:4]
        cov = [o for o in blocks() if order[o[0]] > order[name] and o[1] <= t0 + 0.05 and o[2] >= t1 - 0.05 and o[0] != name]
        if not cov: live.append(r)
    out, bad = [], 0
    PC = phone_cams()
    for name, sid, t0, t1, assets, ovl, labels, cross, F0, F1 in sorted(live, key=lambda r: r[2]):
        pcam = [(a + o, b + o) for n, a, b, o in PC if (n == name or (n == "vgen" and name.startswith(("y90", "p")))) and a < t1 - 0.05 and b > t0 + 0.05]
        kid = [(a, b) for a, b in pcam for c0, c1 in CHILD_SRC if max(a, c0) < min(b, c1)]
        dogp = [(a, b) for a, b in pcam for c0, c1 in DOG_SRC if max(a, c0) < min(b, c1)]
        if not assets and not kid and not dogp: continue
        sp = speech(t0, t1)
        why = []
        if assets and not VIDEO_KW.search(sp): why.append("R1 reel/ürün karesi ama söz video/ürün anlatmıyor")
        baby = [a for a in assets if a in BABY]
        if baby and ovl: why.append(f"R2 bebek/çocuk karesi ({','.join(baby)}) + vurgu/çember")
        if baby and not BABY_KW.search(sp) and labels: why.append(f"R3 bebek karesi + soyut etiket ({'/'.join(labels[:3])})")
        if cross and assets: why.append("R4 nişangâh reel/fotoğraf üstünde")
        if kid: why.append(f"R5 kaynak telefonda bebek/çocuk akışı ({kid[0][0]:.1f}-{kid[0][1]:.1f})")
        if TR_KW.search(sp) and set(assets) & US_FLAG: why.append("R6 Türkiye sözü + ABD bayraklı reel")
        if DARK_KW.search(sp) and assets: why.append("R7 karamsar söz + reel/ürün karesi")
        if set(assets) & US_FLAG: why.append(f"R8 ABD bayraklı kare ({','.join(sorted(set(assets) & US_FLAG))})")
        if set(assets) & DOG: why.append(f"R9 köpek karesi ({','.join(sorted(set(assets) & DOG))})")
        if dogp: why.append(f"R9 kaynak telefonda köpek akışı ({dogp[0][0]:.1f}-{dogp[0][1]:.1f})")
        if dogp and not assets and not kid: assets = ["telefon-yansıması"]
        if kid and not assets: assets = ["telefon-yansıması"]
        bad += bool(why)
        out.append(f"| {mmss(deliv(t0))} | {name}/{sid} | {', '.join(assets)} | {sp[:90]} | {'BULGU: ' + '; '.join(why) if why else 'uyumlu'} |")
    for n in stale:
        bad += 1; out.append(f"| - | {n} | render | - | BULGU: R0 render kaynaktan eski (v9: y3 04:11 render, html 16:46 -> 03:23 ağlayan bebek) |")
    return out, bad


if __name__ == "__main__":
    sel = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("-") and sys.argv[i - 1] != "--exclude"]
    out, bad = main(sel)
    md = H0.parent / "GORSEL-UYUM.md"
    if "--no-write" not in sys.argv:
        md.write_text("# Görsel uyum kapısı — sahne görseli ↔ konuşma\n\nÜreten: `arastirma/hf/v6/gorsel_uyum.py` " + (" ".join(sel) or "(tüm bloklar)") +
                      f"\n\nBulgu: **{bad}** / {len(out)} görselli sahne. Kurallar: R1 reel/ürün karesi yalnız söz video/ürün anlatırken · R2 bebek/çocuk karesine vurgu/çember yok · R3 bebek karesi + soyut etiket yok.\n\n"
                      "| teslim | blok/sahne | görsel kaynağı | o anki söz | sonuç |\n|---|---|---|---|---|\n" + "\n".join(out) + "\n")
    print(f"görselli sahne {len(out)}  bulgu {bad}")
    for l in out:
        if "BULGU" in l: print(" ", l[:230])
    sys.exit(1 if bad else 0)
