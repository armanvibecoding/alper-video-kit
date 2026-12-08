"""Assemble one v5 block composition into hf/index.html.
usage: python3 build.py bNN
Block sources: bNN.html (scene markup) + bNN.js (timeline). Scene wrappers carry
data-f="fin,fout" in FINAL seconds; data-start/data-duration are derived here.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HF = HERE.parents[2] / "hf"
FPS = 30


def blocks():
    out = {}
    for line in (HERE / "bloklar.tsv").read_text().split("\n"):
        if line.strip():
            n, fs, fe = line.split()
            out[n] = (int(fs), int(fe))
    return out


def build(name):
    fs, fe = blocks()[name]
    F0 = fs / FPS
    DUR = (fe - fs) / FPS
    markup = (HERE / f"{name}.html").read_text()
    js = (HERE / f"{name}.js").read_text()
    takeover = "<!--takeover" in markup

    def fix(m):
        fin, fout = [float(x) for x in m.group(1).split(",")]
        st = max(0.0, fin - F0 - 0.08)
        du = min(DUR - st, (fout - F0) - st + 0.75)
        return f'data-start="{st:.3f}" data-duration="{du:.3f}"'

    markup = re.sub(r'data-f="([^"]+)"', fix, markup)
    css = (HERE / "common.css").read_text()
    extra_css = ""
    if (HERE / f"{name}.css").exists():
        extra_css = (HERE / f"{name}.css").read_text()
    common_js = (HERE / "common.js").read_text()
    if (HERE / "ikon.js").exists():
        common_js += "\n" + (HERE / "ikon.js").read_text()
    if (HERE / "v7.js").exists() and (name.startswith(("x", "y")) or name == "b01"):
        common_js += "\n" + (HERE / "v7.js").read_text()
        extra_css += "\n" + (HERE / "v7.css").read_text() if (HERE / "v7.css").exists() else ""
    if name.startswith("e"):
        extra_css += "\n" + (HERE / "eslik.css").read_text()
        common_js += "\n" + (HERE / "eslik.js").read_text()
    dim = (
        f'<div id="dimh" class="clip layer" data-start="0" data-duration="{DUR:.3f}" data-track-index="1" style="z-index: 2"><div id="dim"' + (' class="side"' if "<!--takeover side-->" in markup else "") + '></div></div>'
        if takeover
        else ""
    )
    # v9b (V9-DENETIM #18/#19): mask the raw recording's clock (top right, outside balloon) and every leftover in the
    # caption band except the burned caption box (width from altyazi.json, measured <=20 px/char + box padding)
    import json as _j
    _caps = [c for c in _j.loads((HERE.parents[1] / "minimal/is3_alper/altyazi.json").read_text()) if c["t1"] > F0 and c["t0"] < F0 + DUR]
    _cw = [[round(c["t0"], 3), round(c["t1"], 3), int(20.5 * len(c["txt"]) + 90)] for c in _caps]
    masks = ('<div id="cmC" style="position: absolute; left: 1460px; top: 0px; width: 460px; height: 245px; background: #09090a; z-index: 29"></div>'
             '<div id="cmL" style="position: absolute; left: 0px; top: 930px; width: 960px; height: 150px; background: #09090a; z-index: 29"></div>'
             '<div id="cmR" style="position: absolute; left: 960px; top: 930px; width: 960px; height: 150px; background: #09090a; z-index: 29"></div>')
    capjs = ("(function(){const C=" + _j.dumps(_cw) + ";let prev=-9;"
             "C.forEach(([a,b,w],i)=>{const h=Math.min(960,w/2);tl.set('#cmL',{width:960-h},Math.max(0,L(a)));tl.set('#cmR',{left:960+h,width:960-h},Math.max(0,L(a)));"
             "const nx=C[i+1];if(!nx||nx[0]>b+0.02){tl.set('#cmL',{width:960},L(b));tl.set('#cmR',{left:960,width:960},L(b));}});})();")
    html = f"""<!doctype html>
<html lang="tr">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=1920, height=1080">
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
{css}
{extra_css}
    </style>
  </head>
  <body>
    <svg width="0" height="0" style="position: absolute"><defs id="fxdefs"></defs></svg>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR:.3f}" data-width="1920" data-height="1080">
      <video id="v" class="clip plate" src="assets/{"v6" if name.startswith(("o","e","x","y","p")) else "v5"}/{name}.mp4" muted playsinline data-start="0" data-duration="{DUR:.3f}" data-track-index="0" style="z-index: 1"></video>
      {dim}
{markup}
      {masks}
      <video id="bal" class="clip plate balloon" src="assets/{"v6" if name.startswith(("o","e","x","y","p")) else "v5"}/{name}.mp4" muted playsinline data-start="0" data-duration="{DUR:.3f}" data-track-index="9" style="z-index: 30"></video>
    </div>
    <script>
      (function () {{
        const F0 = {F0:.4f}, DUR = {DUR:.4f}; window.__F0 = F0;
{common_js}
{js}
        {capjs}
        {"ESDONE();" if name.startswith("e") else ""}
        tl.to({{}}, {{ duration: DUR }}, 0);
        window.__timelines["main"] = tl;
      }})();
    </script>
  </body>
</html>
"""
    (HF / "index.html").write_text(html)
    # SFX cues (final seconds) for the global mix
    cues = re.findall(r'sfx\(\s*([0-9.]+)\s*,\s*"([^"]+)"\s*,\s*(-?[0-9.]+)\s*\)', js)
    (HERE / f"{name}.sfx.tsv").write_text("".join(f"{a}\t{b}\t{c}\n" for a, b, c in cues))
    print(name, "F0", F0, "DUR", DUR, "takeover", takeover, "sfx", len(cues))


if __name__ == "__main__":
    build(sys.argv[1])
