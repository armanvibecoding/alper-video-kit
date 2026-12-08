"""v9 defect hunt on a delivered video (team-lead 2026-12-08, V9-YON §4). Streams every frame at 240x135 gray.
Detectors (frame-level, no DOM):
  flicker  : a 1-3 frame excursion - frame i differs strongly from i-1, but i+k (k<=3) is back near i-1
  empty    : transition frame whose stage area (y 250-930) is almost blank while both neighbours (+-3 f) carry content
  dip      : stage luminance dips >35 % for <=3 frames and returns (flash to black between scenes)
Output: TSV-ish lines "kind t_start t_end value" + thumbnails into OUTDIR (one per finding, merged within 0.3 s).
usage: bozukluk.py VIDEO.mp4 OUTDIR [--from S --to S]"""
import subprocess, sys
from pathlib import Path
import numpy as np
FF = __import__("os").environ.get("FF", "ffmpeg")
p = sys.argv[1]; OUT = Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
a = dict(zip(sys.argv[3::2], sys.argv[4::2])); T0 = float(a.get("--from", 0)); T1 = float(a.get("--to", 1e9))
W, H = 240, 135
cmd = [FF, "-v", "error", "-ss", str(T0), "-i", p] + (["-t", str(T1 - T0)] if T1 < 1e8 else []) + ["-vf", f"scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"]
pr = subprocess.Popen(cmd, stdout=subprocess.PIPE)
ys, ye = int(250 / 8), int(930 / 8)  # stage band in 240x135
buf, idx, finds = [], 0, []
def stage(f): return f[ys:ye].astype(np.float32)
def edges(f):
    g = stage(f); return float((np.abs(np.diff(g, axis=1)) > 18).mean() * 100)
while True:
    raw = pr.stdout.read(W * H)
    if len(raw) < W * H: break
    f = np.frombuffer(raw, np.uint8).reshape(H, W)
    buf.append(f); idx += 1
    if len(buf) < 9: continue
    if len(buf) > 9: buf.pop(0)
    i = 4; t = T0 + (idx - 9 + i) / 30
    A = stage(buf[i - 1]); B = stage(buf[i])
    dAB = float(np.abs(A - B).mean())
    if dAB > 6:
        back = min(float(np.abs(A - stage(buf[i + k])).mean()) for k in (1, 2, 3))
        if back < 0.3 * dAB and back < 3: finds.append(("flicker", t, dAB))
    m = [float(stage(buf[j]).mean()) for j in range(9)]
    if m[i] < 0.65 * min(m[i - 3], m[i + 3]) and min(m[i - 3], m[i + 3]) > 12 and m[i] <= min(m[i - 1], m[i + 1]) + 0.5:
        finds.append(("dip", t, m[i] / min(m[i - 3], m[i + 3])))
    e = [edges(buf[j]) for j in (i - 3, i, i + 3)]
    if e[1] < 0.25 and e[0] > 1.0 and e[2] > 1.0: finds.append(("empty", t, e[1]))
pr.wait()
# merge within 0.3 s per kind
merged = []
for k, t, v in sorted(finds, key=lambda x: (x[0], x[1])):
    if merged and merged[-1][0] == k and t - merged[-1][2] <= 0.3: merged[-1][2] = t; merged[-1][3] = max(merged[-1][3], v)
    else: merged.append([k, t, t, v])
merged.sort(key=lambda x: x[1])
for n, (k, s, e, v) in enumerate(merged):
    th = OUT / f"{n:03d}_{k}_{s:.2f}.jpg"
    subprocess.run([FF, "-v", "error", "-y", "-ss", f"{s:.3f}", "-i", p, "-frames:v", "1", "-vf", "scale=320:-1", str(th)])
    print(f"{k}\t{s:.2f}\t{e:.2f}\t{v:.2f}\t{th.name}")
print("frames", idx, "findings", len(merged))
