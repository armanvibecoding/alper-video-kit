"""v8: OCR gate at 2 fps on the whole delivered video (+ break test), 2 fps contact pages and per-block sheets.
usage: ocr_v8.py OUT.mp4  (needs hizlandir.json of the same run for the F -> output time map)"""
import subprocess, re, sys, shutil
from pathlib import Path
from PIL import Image, ImageDraw
E5 = Path(__file__).resolve().parents[3]
FF = __import__("os").environ.get("FF", "ffmpeg")
OUT = Path(sys.argv[1])
import json
_G = json.loads((E5 / "arastirma/hf/v6/hizlandir.json").read_text())["gaps_out1x"]
def f2o(F):
    x = F + 7.5; o = x
    for a, b, _k in _G:
        if x > a: o -= (min(x, b) - a) * (1 - 1 / 1.1)
    return o
REVEAL = f2o(604.44)
S = (Path(__import__("os").environ.get("TMPDIR", "/tmp")) / "v8ocr"); shutil.rmtree(S, ignore_errors=True); S.mkdir()
subprocess.run([FF, "-nostdin", "-v", "error", "-i", str(OUT), "-vf", "fps=2", "-q:v", "3", str(S / "f_%05d.jpg")], check=True)
files = sorted(S.glob("f_*.jpg"))
BREAK = __import__("os").environ.get("OCR_BREAK", "")  # kırma testi karesi: metin içeren herhangi bir jpg
pat = re.compile(r"pel[üu][sş]|stres|bulldozer", re.I)
hits = []; lines = 0
for i in range(0, len(files), 150):
    o = subprocess.run([str(E5 / "ocrbin"), *map(str, files[i:i + 150])], capture_output=True, text=True).stdout
    for ln in o.splitlines():
        lines += 1
        if pat.search(ln):
            m = re.search(r"f_(\d+)", ln); t = (int(m.group(1)) - 1) / 2 if m else -1
            hits.append((t, ln[:160]))
bo = subprocess.run([str(E5 / "ocrbin"), BREAK], capture_output=True, text=True).stdout
# v6: the winner may be named in the orb2 reveal (F604.66+ = output 612.2+); never in the teaser/hook (a1 = output 0-13.7 s)
tz = [h for h in hits if 0 <= h[0] < 13.7]; early = [h for h in hits if 13.7 <= h[0] < REVEAL - 0.3]
print("reveal output s", round(REVEAL, 2))
print("ocr frames", len(files), "lines", lines, "hits_all", len(hits), "teaser_hits", len(tz), "hits_before_reveal", len(early), "break_test_hits", len(pat.findall(bo)))
for h in (tz + early)[:12]: print("  HIT", h)
# 2 fps contact pages of the whole video (600 thumbs = 5 min per page)
C = S / "c2"; C.mkdir()
subprocess.run([FF, "-nostdin", "-v", "error", "-i", str(OUT), "-vf", "fps=2,scale=192:108", str(C / "c_%05d.png")], check=True)
th = sorted(C.glob("c_*.png")); cols, per = 20, 600
for pg in range(0, len(th), per):
    part = th[pg:pg + per]; rows = (len(part) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 192, rows * 122), (20, 20, 20)); d = ImageDraw.Draw(sheet)
    for i, p in enumerate(part):
        x, y = (i % cols) * 192, (i // cols) * 122; t = (pg + i) / 2
        sheet.paste(Image.open(p), (x, y + 14)); d.text((x + 3, y + 1), f"{int(t // 60)}:{t % 60:04.1f}", fill=(230, 230, 230))
    sheet.save(E5 / f"arastirma/hf/v8-kontak-2fps-{pg // per + 1}.jpg", quality=80)
print("kontak sayfa", (len(th) + per - 1) // per)
# per-block start sheets: 8 frames from start-0.5s through +2.8s, output time = F + 7.5
blocks = [l.split() for l in (E5 / "arastirma/hf/v6/bloklar.tsv").read_text().split("\n") if l.strip()]
LAST = (len(th) - 1) / 2 - 0.2
outdir = E5 / "arastirma/hf/v8-blok-kontak"; outdir.mkdir(exist_ok=True)
for n, fs, fe in blocks:
    t0 = f2o(int(fs) / 30)
    if True:
        dur = (int(fe) - int(fs)) / 30
        ts = [min(t0 - 0.4 + k * (dur + 0.8) / 7, LAST) for k in range(8)]  # v8b: never past the last frame
    ims = []
    for t in ts:
        r = subprocess.run([FF, "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(OUT), "-frames:v", "1", "-vf", "scale=480:270", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        p = S / f"{n}_{t:.2f}.png"; p.write_bytes(r); ims.append((t, Image.open(p)))
    sh = Image.new("RGB", (4 * 480, 2 * 290), (20, 20, 20)); d = ImageDraw.Draw(sh)
    for i, (t, im) in enumerate(ims):
        x, y = (i % 4) * 480, (i // 4) * 290
        sh.paste(im, (x, y + 20)); d.text((x + 4, y + 3), f"{n} çıkış {t:.2f}s", fill=(230, 230, 230))
    sh.save(outdir / f"{n}.jpg", quality=85)
print("blok kontak", outdir)
