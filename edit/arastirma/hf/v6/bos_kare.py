"""v8 S5 gate: near-empty frames in a rendered sample. Edge content = share of pixels with Sobel magnitude > 60
(960x540 gray, balloon box and caption band masked). A frame is near-empty when edge share < THR (1.0 %); a run of near-empty frames longer than 0.15 s fails.
usage: python3 bos_kare.py video.mp4 [fps] [thr%]  -> prints runs of near-empty frames (sample seconds)"""
import subprocess, sys
import numpy as np
FF = __import__("os").environ.get("FF", "ffmpeg")
p = sys.argv[1]; fps = float(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2][0] != "-" else 30; THR = float(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3][0] != "-" else 1.0
MAXRUN = 0.15  # a transition may dip for at most 0.15 s
W, H = 960, 540
raw = subprocess.run([FF, "-nostdin", "-v", "error", "-i", p, "-vf", f"fps={fps},scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
mask = np.ones((H, W), bool); mask[465:, :] = False; mask[:145, 575:725] = False
vals = []
for f in fr:
    gx = np.abs(f[1:-1, 2:] - f[1:-1, :-2]); gy = np.abs(f[2:, 1:-1] - f[:-2, 1:-1])
    e = (gx + gy) > 60
    vals.append(100 * e[mask[1:-1, 1:-1]].mean())
vals = np.array(vals)
bad = vals < THR
runs, i = [], 0
while i < len(bad):
    if bad[i]:
        j = i
        while j + 1 < len(bad) and bad[j + 1]: j += 1
        # the very first frame of a sample must be built
        if (j - i + 1) / fps > MAXRUN or i == 0: runs.append((i / fps, j / fps, float(vals[i:j + 1].min())))
        i = j + 1
    else: i += 1
print(f"frames {len(vals)} median_edge% {np.median(vals):.2f} near_empty_runs {len(runs)}")
for a, b, m in runs: print(f"  {a:6.2f}-{b:6.2f}  min {m:.3f}%")
if "--dump" in sys.argv: np.savetxt(p + ".edge.tsv", np.c_[np.arange(len(vals)) / fps, vals], fmt="%.3f", delimiter="\t")
