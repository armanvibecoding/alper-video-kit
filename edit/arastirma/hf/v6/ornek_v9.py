"""v9 sample (team-lead 2026-12-08, V9-YON): x1 tail F112.05-113.70 + y90 F113.70-204.10 (delivered ~1:58-3:30 of v8c), sentence bounds -> edit/ornek-hf-v9-sesli.mp4"""
import subprocess, wave
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; E5 = H.parents[2]
FF = __import__("os").environ.get("FF", "ffmpeg")
SR = 48000
DIRS = [E5 / "hf/assets/sfx", Path.home() / ".claude/plugins/cache/viral-urun-market/viral-urun-ekibi/0.4.0/skills/media-use/audio/assets/sfx"]
def dec(path, ss=None, t=None):
    a = [FF, "-v", "error"] + (["-ss", str(ss)] if ss is not None else []) + (["-t", str(t)] if t is not None else []) + ["-i", str(path), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
SEG = [("x1", 53.7, 112.05, 113.70), ("y90", 113.70, 113.70, 204.10)]  # sentence "Bu sistemdeki asıl amacım" 112.12 (prev "eğitiyor." ends ~112.0) ... "duyurursun" ends before "Bunları" 204.18; x1 = approved v8 render
GAP = 0.0  # black + "…" separator between parts
cache = {}
def sfx_clip(n):
    name, ss, du = n, None, None
    if "@" in n: name, rng = n.split("@"); ss, du = [float(x) for x in rng.split(":")]
    if n not in cache:
        p = next(d / f"{name}{e}" for e in (".mp3", ".wav") for d in DIRS if (d / f"{name}{e}").exists())
        x = dec(p, ss, du)
        if ss is not None: nf = min(len(x), int(0.1 * SR)); x[-nf:] *= np.linspace(1, 0, nf)[:, None]
        cache[n] = x
    return cache[n]
auds, vids = [], []
for part, (blk, F0, a, b) in enumerate(SEG):
    sp = dec(E5 / "AlperBoraCom3-final-sansurlu.mp4", a, b - a)
    fx = np.zeros_like(sp)
    for line in (H / f"{blk}.sfx.tsv").read_text().split("\n"):
        if not line.strip(): continue
        t, n, g = line.split("\t"); t = float(t)
        if not a <= t < b: continue
        x = sfx_clip(n) * (10 ** (float(g) / 20)); i = int(round((t - a) * SR)); j = min(len(fx), i + len(x)); fx[i:j] += x[: j - i]
    auds.append(sp + fx)
    v = E5 / f"v6-parca/{blk}.mp4"; out = H / f"_ornek9_{blk}.mp4"
    subprocess.run([FF, "-v", "error", "-y", "-ss", f"{a - F0:.3f}", "-i", str(v), "-t", f"{b - a:.3f}", "-an", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30", str(out)], check=True)
    vids.append(out)
mix = np.clip(np.concatenate(auds), -1, 1)
wv = H / "_ornek9.wav"
with wave.open(str(wv), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())
lst = H / "_ornek9.txt"; lst.write_text("".join(f"file '{v}'\n" for v in vids))
OUT = E5 / "ornek-hf-v9-sesli.mp4"
# frame-exact join (stream copy through the concat demuxer dropped 3 frames): concat filter + re-encode
ins = sum((["-i", str(v)] for v in vids), [])
fc = "".join(f"[{i}:v]" for i in range(len(vids))) + f"concat=n={len(vids)}:v=1:a=0[v]"
subprocess.run([FF, "-v", "error", "-y", *ins, "-i", str(wv), "-filter_complex", fc, "-map", "[v]", "-map", f"{len(vids)}:a", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", str(OUT)], check=True)
print(OUT, len(mix) / SR)
