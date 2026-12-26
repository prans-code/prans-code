// Turns design/build/*.svg into assets/*.png. Needs: npm install @resvg/resvg-js
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
const require = createRequire(process.env.RESVG_FROM ?? import.meta.url);
const { Resvg } = require("@resvg/resvg-js");
const dir = new URL("./build/", import.meta.url), out = new URL("../assets/", import.meta.url);
for (const f of readdirSync(dir).filter((f) => f.endsWith(".svg"))) {
  const png = new Resvg(readFileSync(new URL(f, dir), "utf8"), { font: { loadSystemFonts: false } }).render().asPng();
  writeFileSync(new URL(f.replace(".svg", ".png"), out), png);
  console.log(f, Math.round(png.length / 1024) + " KB");
}
