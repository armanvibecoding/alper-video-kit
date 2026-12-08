// writes ikon.js: lucide (ISC) icon bodies as svg markup, used as large line-art hero icons
import fs from "fs";
const D = (process.env.LUCIDE_DIR || "node_modules/lucide/dist/esm/icons") + "/"; // npm i lucide
const names = ["hand", "pointer", "smartphone", "laptop", "wifi", "cable", "usb", "bookmark", "user-plus", "message-circle", "link", "heart", "eye", "crosshair", "settings", "bot", "radar", "lock", "timer", "tag", "camera", "ban", "play", "repeat", "store", "shopping-bag", "film", "scan-eye", "user", "grid-3x3", "monitor-smartphone", "refresh-cw", "check", "x"];
let out = "// lucide v1.8.0 icons (ISC license)\nconst IK = {};\n";
for (const n of names) {
  const m = await import(D + n + ".js");
  const body = m.default.map(([t, a]) => `<${t} ${Object.entries(a).map(([k, v]) => `${k}="${v}"`).join(" ")}/>`).join("");
  out += `IK[${JSON.stringify(n)}] = ${JSON.stringify(body)};\n`;
}
out += `function ikon(name, size, color, sw, extra) { return '<svg viewBox="0 0 24 24" width="' + size + '" height="' + size + '" fill="none" stroke="' + (color || "currentColor") + '" stroke-width="' + (sw || 1.6) + '" stroke-linecap="round" stroke-linejoin="round"' + (extra || "") + '>' + IK[name] + '</svg>'; }\n`;
fs.writeFileSync(new URL("./ikon.js", import.meta.url), out);
console.log("ikon.js", names.length);
