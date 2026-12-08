"""v9c: kesik_kenar bulgusu olan kamera görünümleri için en yakın temiz kamerayı arar (yazı satırı kesmeyen).
Kısıtlar: vgen chk_cam kuralları (plaka içinde, y>=140, y<=930, sayaç satırı) + vurgu kutusu (hl) görünümde kalır;
camShow için eski görünüm merkezi içeride kalır. Çıktı: camfix.json {sid|t: [cx, cy, z]} (vgen/js uygulaması elle)."""
import json, math, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import kesik_kenar as K, vgen  # noqa: E402

HL = {}
for si, sc in enumerate(vgen.S):
    if sc["k"] == "P": HL[si] = sc["hl"]


def ok_box(view, cam, hl, ph, kind, w=1920, h=680):
    x0, y0, x1, y1 = view
    if x0 < -1 or x1 > 1921: return False
    if kind == "P":
        if y0 < 140 or y1 > 930: return False
        if ph and 160 < y0 < 225: return False
        if ph and 95 < x0 < 425: return False
        if hl:
            if hl[0] == "r": hx0, hy0, hx1, hy1 = hl[1], hl[2], hl[1] + hl[3], hl[2] + hl[4]
            elif hl[0] == "c": hx0, hy0, hx1, hy1 = hl[1] - hl[3], hl[2] - hl[3], hl[1] + hl[3], hl[2] + hl[3]
            else: hx0, hy0, hx1, hy1 = hl[1], hl[2] - 10, hl[1] + hl[3], hl[2] + 10
            if hx0 < x0 - 2 or hx1 > x1 + 2 or hy0 < y0 - 2 or hy1 > y1 + 2: return False
    else:
        if y0 < 64 or y1 > 928: return False
        if not (x0 <= cam[0] <= x1 and y0 <= cam[1] <= y1): return False
    return True


def search(kind, cam, half, rows, hl, ph):
    cx, cy, z = cam
    best = None
    for zf in (1.0, 0.95, 1.05, 0.9, 1.1, 0.85, 0.8, 1.15, 0.75):
        zz = round(z * zf, 3)
        hw, hh = half[0] / zz, half[1] / zz
        for dx in range(-420, 421, 20):
            for dy in range(-220, 221, 10):
                nx, ny = cx + dx, cy + dy
                v = (nx - hw, ny - hh, nx + hw, ny + hh)
                if not ok_box(v, cam, hl, ph, kind): continue
                cost = abs(dx) / 400 + abs(dy) / 200 + abs(math.log(zf)) * 3
                if best and cost >= best[0]: continue
                if K.cuts(v, rows): continue
                best = (cost, [nx, ny, zz])
    return best


def main():
    out = {}
    for b, sid, t, view in sorted(K.views(), key=lambda r: r[2]):
        rows = K.ocr(K.src_t(b, t))
        if not K.cuts(view, rows): continue
        x0, y0, x1, y1 = view
        if "camShow" in sid:
            kind, half = "C", None
            js = (H / f"{b}.js").read_text()
            import re
            t0 = sid.split("camShow")[1]
            m = re.search(r"camShow\(" + re.escape(t0) + r", [\d.]+, \[\d+, \d+, (\d+), (\d+)\]", js)
            half = (int(m.group(1)) / 2, int(m.group(2)) / 2)
        else:
            kind, half = "P", (960, 340)
        z = half[0] * 2 / (x1 - x0)
        cam = ((x0 + x1) / 2, (y0 + y1) / 2, round(z, 3))
        si = int(sid.split("s")[-1]) if kind == "P" else None
        sc = vgen.S[si] if kind == "P" else {}
        end = "a" if kind == "P" and abs(t - (sc["t"][0] + 0.25)) < 0.01 else "b"
        r = search(kind, cam, half, rows, HL.get(si) if kind == "P" else None, sc.get("ph", True) if kind == "P" else True)
        key = f"{sid}:{end}" if kind == "P" else f"{sid}:{'a' if t - float(sid.split('camShow')[1]) < 0.3 else 'b'}"
        out[key] = r[1] if r else None
        print(key, [round(c) if i < 2 else c for i, c in enumerate(cam)], "->", r and r[1], f"cost {r[0]:.2f}" if r else "ÇÖZÜM YOK")
    (H / "camfix.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__" and "--joint" not in sys.argv:
    main()


def joint():
    """v9c: scenes whose pan crosses a text line mid-way -> one clean camera for the whole scene (a) + 6 % push-in (b)."""
    import re, collections
    by = collections.defaultdict(list)
    for b, sid, t, view in K.views(): by[(b, sid)].append((t, view))
    out = {}
    for (b, sid), vs in sorted(by.items(), key=lambda kv: kv[1][0][0]):
        rows_t = [K.ocr(K.src_t(b, t)) for t, _ in vs]
        if not any(K.cuts(v, r) for (t, v), r in zip(vs, rows_t)): continue
        x0, y0, x1, y1 = vs[0][1]
        if "camShow" in sid:
            kind = "C"; t0 = sid.split("camShow")[1]
            m = re.search(r"camShow\(" + re.escape(t0) + r", [\d.]+, \[\d+, \d+, (\d+), (\d+)\]", (H / f"{b}.js").read_text())
            half = (int(m.group(1)) / 2, int(m.group(2)) / 2); hl = None; ph = True
        else:
            kind = "P"; half = (960, 340); si = int(sid.rsplit("s", 1)[1]); hl = vgen.S[si]["hl"]; ph = vgen.S[si].get("ph", True)
            if vgen.S[si].get("wide"): continue
        z = half[0] * 2 / (x1 - x0); cam = ((x0 + x1) / 2, (y0 + y1) / 2, z)
        best = None
        for zf in (1.0, 0.95, 1.05, 0.9, 1.1, 0.85, 0.8, 1.15, 0.75, 0.7):
            za = z * zf; zb = za * 1.06
            for dx in range(-500, 501, 20):
                for dy in range(-240, 241, 10):
                    nx, ny = cam[0] + dx, cam[1] + dy
                    cost = abs(dx) / 400 + abs(dy) / 200 + abs(math.log(zf)) * 3
                    if best and cost >= best[0]: continue
                    va = (nx - half[0] / za, ny - half[1] / za, nx + half[0] / za, ny + half[1] / za)
                    vb = (nx - half[0] / zb, ny - half[1] / zb, nx + half[0] / zb, ny + half[1] / zb)
                    if not (ok_box(va, cam, hl, ph, kind) and ok_box(vb, cam, hl, ph, kind)): continue
                    zm = (za + zb) / 2; vm = (nx - half[0] / zm, ny - half[1] / zm, nx + half[0] / zm, ny + half[1] / zm)
                    if any(K.cuts(v, r) for v in (va, vm, vb) for r in rows_t): continue
                    best = (cost, [nx, ny, round(za, 3)], [nx, ny, round(zb, 3)])
        out[sid] = best and [best[1], best[2]]
        print(sid, [round(c, 2) for c in cam], "->", best and best[1:], f"cost {best[0]:.2f}" if best else "ÇÖZÜM YOK")
    (H / "camfix_joint.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__" and "--joint" in sys.argv:
    joint()
