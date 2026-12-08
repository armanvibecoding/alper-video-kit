"""Speech (teaser + final, sample-exact, untouched) + SFX -> v6-parca/ses-v6.wav (float32 48k stereo)."""
import subprocess, wave
from pathlib import Path
import numpy as np
E5 = Path(__file__).resolve().parents[3]
FF = __import__("os").environ.get("FF", "ffmpeg")
SR = 48000
DIRS = [E5 / "hf/assets/sfx"]
def dec(path, ss=None, t=None):
    a = [FF, "-v", "error"] + (["-ss", str(ss)] if ss is not None else []) + (["-t", str(t)] if t is not None else []) + ["-i", str(path), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
TEASER_PAD = 960 + 144000  # v6: +3.0 s sales-proof insert after the teaser (SFX only)  # 1A is 321 frames = 10.7 s: teaser 4.48 s + 20 ms, then final audio from F0
teaser = dec(E5 / "hf/assets/ses.wav")[:215040]
final = dec(E5 / "AlperBoraCom3-final-sansurlu.mp4")
speech = np.concatenate([teaser, np.zeros((TEASER_PAD, 2), np.float32), final])
OFF = (215040 + TEASER_PAD) / SR  # local = F + OFF
# cues: (local_s, name, gain_db)
cues = [(0.12, "whoosh-short", -25), (0.38, "click-soft", -29), (1.30, "whoosh", -26), (1.48, "whoosh-short", -25), (2.70, "whoosh-short", -27),
        (2.88, "riser@1.46:1.7", -33), (4.374, "impact-bass-1@1.85:0.27", -24),
        (9.23, "sparkle", -27), (9.62, "whoosh-short", -26), (12.00, "whoosh-short", -26), (12.33, "ping", -31), (13.40, "whoosh-short", -29),
        # sales proof 4.48-7.48 (no speech)
        (4.44, "whoosh", -25), (4.66, "impact-bass-1@1.85:0.27", -27), (5.03, "kaching", -22), (5.43, "kaching", -24), (5.83, "kaching", -24),
        (6.10, "impact-bass-1@1.85:0.27", -26), (6.20, "sparkle", -30), (7.22, "whoosh-short", -26)]
# v8: x1 is drawn over e1 between F53.7 and F113.7 -> inside that range only x1's cues play (no double SFX)
X1 = (1611 / 30, 3411 / 30)
for f in sorted((E5 / "arastirma/hf/v6").glob("*.sfx.tsv")):
    if f.name not in {l.split()[0] + ".sfx.tsv" for l in (E5 / "arastirma/hf/v6/bloklar.tsv").read_text().split("\n") if l.strip()}: continue
    for line in f.read_text().split("\n"):
        if line.strip():
            t, n, g = line.split("\t")
            if f.name == "e1.sfx.tsv" and X1[0] <= float(t) < X1[1]: continue
            cues.append((float(t) + OFF, n, float(g)))
mix = speech.copy(); sfx_only = np.zeros_like(speech); cache = {}
for t, n, g in cues:
    name, ss, du = n, None, None
    if "@" in n:
        name, rng = n.split("@"); ss, du = [float(x) for x in rng.split(":")]
    key = (name, ss, du)
    if key not in cache:
        p = next(d / f"{name}{e}" for e in (".mp3", ".wav") for d in DIRS if (d / f"{name}{e}").exists())
        x = dec(p, ss, du)
        if ss is not None:
            nf = min(len(x), int(0.1 * SR)); x[-nf:] *= np.linspace(1, 0, nf)[:, None]
            if name == "riser":
                ni = min(len(x), int(0.8 * SR)); x[:ni] *= np.linspace(0, 1, ni)[:, None]
        cache[key] = x
    x = cache[key] * (10 ** (g / 20)); i = int(round(t * SR)); j = min(len(mix), i + len(x))
    sfx_only[i:j] += x[: j - i]
mix = speech + sfx_only
print("cues", len(cues), "len_s", len(mix) / SR, "peak speech", float(np.abs(speech).max()), "peak mix", float(np.abs(mix).max()), "peak sfx", float(np.abs(sfx_only).max()))
np.save(E5 / "v6-parca/speech.npy", speech)
out = np.clip(mix, -1, 1)
with wave.open(str(E5 / "v6-parca/ses-v6.wav"), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype("<i2").tobytes())
