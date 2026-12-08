"""second, independent check of the whisper word starts: acoustic onsets (10 ms RMS rise after a dip) on the same final audio."""
import json, sys, wave
import numpy as np
S = sys.argv[1]
out = []
for name, off in [("w_x1", 52.0), ("w_b01", 5.0)]:
    w = wave.open(f"{S}/{name}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    hop = 160; r = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same")[::hop]) + 1e-6
    db = 20 * np.log10(r)
    # onset = frame where level rises >= 9 dB above the minimum of the previous 80 ms
    on = [i for i in range(8, len(db)) if db[i] - db[i - 8:i].min() >= 9 and db[i - 1] - db[i - 9:i - 1].min() < 9]
    on = np.array(on) * 0.01 + off
    for a, b, c in json.load(open(f"{S}/{name}.json")):
        d = on - b; near = d[np.abs(d) <= 0.25]
        out.append((name, a, b, round(float(near[np.argmin(np.abs(near))]), 3) if len(near) else None))
v = np.array([o[3] for o in out if o[3] is not None])
print("words", len(out), "with onset ±0.25", len(v), "median |whisper-onset|", round(float(np.median(np.abs(v))), 3), "p90", round(float(np.percentile(np.abs(v), 90)), 3), "share ≤0.1", round(float((np.abs(v) <= 0.1).mean()), 3))
json.dump(out, open(f"{S}/onset_kontrol.json", "w"), ensure_ascii=False)
