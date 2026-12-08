"""Kesik kenar kapısı (v9c, V9B-DENETIM #20/#25/Y2/Y3): program kamerasının kırptığı pencere kaynak ekrandaki bir yazı
satırını ortasından kesiyor mu? Ölçüm: her kamera görünümü (vgen P sahneleri + *.js camShow) için kaynak kareyi
(sahnenin başı ve sonu) Vision OCR ile okur; satır kutusu görünümün kenarına yarım giriyorsa BULGU.
  yatay kesik: satırın %8-92'si görünümde ve dikeyde >= %50'si içeride
  dikey kesik (üstten/alttan kesik başlık): satırın %15-85'i dikeyde içeride ve yatayda >= %50'si içeride
Maskeli bölgeler (eski saat, kaynak kamera dairesi, üst bant, yanık alt yazı) sayılmaz.
usage: kesik_kenar.py [--src DIR] [--tsv FILE]   çıkış kodu 1 = bulgu var"""
import json, os, re, subprocess, sys
from pathlib import Path
H0 = Path(__file__).resolve().parent
H = Path(sys.argv[sys.argv.index("--src") + 1]) if "--src" in sys.argv else H0
TSV = Path(sys.argv[sys.argv.index("--tsv") + 1]) if "--tsv" in sys.argv else H / "bloklar.tsv"
E = H0.parents[2]
FF = __import__("os").environ.get("FF", "ffmpeg")
SRC = E / "AlperBoraCom3-final-sansurlu.mp4"
CACHE = Path(os.environ.get("KK_CACHE", str(Path(os.environ.get("TMPDIR", "/tmp")) / "kk_cache")))
CACHE.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(H0)); from gorsel_uyum import deliv, mmss  # noqa: E402
sys.path.insert(0, str(H)); import vgen  # noqa: E402
MASK = [(1630, 50, 1920, 190), (1152, 0, 1452, 297), (0, 0, 1920, 64), (0, 928, 1920, 1080)]
BLK = {l.split()[0]: (int(l.split()[1]) / 30, int(l.split()[2]) / 30) for l in TSV.read_text().split("\n") if l.strip()}
FREEZE = getattr(vgen, "FREEZE", {"p15": 531.30, "y10": 531.30, "p05": 214.95, "p29": 552.95})
PSRC = getattr(vgen, "PLATE_SRC", {})  # block -> source start F (b-roll plate from another time)


def src_t(block, t):
    if block in PSRC: t = PSRC[block] + (t - BLK[block][0])
    if block in FREEZE: t = min(t, FREEZE[block] - 0.05)
    return round(t * 10) / 10


def ocr(t):
    j = CACHE / f"{t:.1f}.json"
    if j.exists(): return json.loads(j.read_text())
    png = CACHE / f"{t:.1f}.png"
    subprocess.run([FF, "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(SRC), "-frames:v", "1", str(png)], check=True)
    out = subprocess.run([str(E / "ocrbox"), str(png)], capture_output=True, text=True).stdout
    rows = []
    for l in out.splitlines():
        p = l.split("\t")
        if len(p) >= 7: rows.append([float(p[1]), float(p[2]), float(p[3]), float(p[4]), float(p[5]), p[6]])
    j.write_text(json.dumps(rows, ensure_ascii=False)); png.unlink()
    return rows


def masked(x0, y0, x1, y1):
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return any(a <= cx <= c and b <= cy <= d for a, b, c, d in MASK)


def cuts(view, rows):
    vx0, vy0, vx1, vy1 = view
    wide = vx1 - vx0 > 1925  # vgen wide plan (z<1): extra mask over the bottom program line (vgen.WIDE_MASK)
    wm = getattr(vgen, "WIDE_MASK", None)
    out = []
    for x0, y0, x1, y1, conf, txt in rows:
        if len(txt.strip()) < 4 or masked(x0, y0, x1, y1): continue
        if wide and wm and x0 >= wm[0] - 5 and y1 >= wm[1] and y0 <= wm[1] + wm[3]: continue
        fx = max(0, min(x1, vx1) - max(x0, vx0)) / max(1, x1 - x0)
        fy = max(0, min(y1, vy1) - max(y0, vy0)) / max(1, y1 - y0)
        if 0.08 < fx < 0.92 and fy >= 0.5: out.append(("yatay", txt, fx))
        elif 0.15 < fy < 0.85 and fx >= 0.5: out.append(("dikey", txt, fy))
    return out


def owner(t0, t1):
    c = [n for n, (a, b) in BLK.items() if a <= t0 + 0.05 and b >= t1 - 0.05]
    return c


def views():
    v = []
    for si, sc in enumerate(vgen.S):
        if sc["k"] != "P": continue
        t0, t1 = sc["t"]
        own = [n for n in owner(t0, t1) if n.startswith("p") or n == "y90"]
        if not own: continue
        b = own[0]
        mid = tuple((p + q) / 2 for p, q in zip(sc["a"], sc["b"]))  # v9c: the pan passes through the middle too (snapshot 59.5 s)
        for (cx, cy, z), t in ((sc["a"], t0 + 0.25), (mid, (t0 + t1) / 2), (sc["b"], t1 - 0.25)):
            v.append((b, f"{b}s{si}", t, (cx - 960 / z, cy - 340 / z, cx + 960 / z, cy + 340 / z)))
    for name in BLK:
        js = H / f"{name}.js"
        if not js.exists() or name.startswith("p") or name == "y90": continue
        for m in re.finditer(r"^\s*camShow\(([\d.]+), ([\d.]+), \[(\d+), (\d+), (\d+), (\d+)\], \[(\d+), (\d+), ([\d.]+)\], \[(\d+), (\d+), ([\d.]+)\]\)", js.read_text(), re.M):
            t0, t1, l, tp, w, h, ax, ay, az, bx, by, bz = map(float, m.groups())
            for (cx, cy, z), t in (((ax, ay, az), t0 + 0.25), (((ax + bx) / 2, (ay + by) / 2, (az + bz) / 2), (t0 + t1) / 2), ((bx, by, bz), t1 - 0.25)):
                v.append((name, f"{name}@camShow{t0:.2f}", t, (cx - w / 2 / z, cy - h / 2 / z, cx + w / 2 / z, cy + h / 2 / z)))
    return v


def main():
    bad = 0
    for b, sid, t, view in sorted(views(), key=lambda r: r[2]):
        c = cuts(view, ocr(src_t(b, t)))
        if c:
            bad += 1
            print(f"| {mmss(deliv(t))} | F{t:.2f} | {sid} | " + " · ".join(f"{k} {fr:.0%} «{x[:40]}»" for k, x, fr in c[:4]) + " |")
    print(f"kesik_kenar: {bad} görünümde kesik yazı satırı")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
