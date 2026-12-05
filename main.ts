// THE WORLD TODAY - Sunday 6 December 2026, one newspaper page.
//
// Entrypoint for the make.fun grader (Node 22). The page itself was
// drawn by draw.py (Pillow) during the build and ships in this repo as
// entry.png; the grader's pinned python image has no Pillow, so this
// entrypoint only copies the prebuilt image into the output dir.
// No network, no other files, no dependencies.
import { createHash } from "node:crypto";
import { readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { join } from "node:path";

const src = fileURLToPath(new URL("./entry.png", import.meta.url));
const outdir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const data: Buffer = readFileSync(src);
const out = join(outdir, "entry.png");
writeFileSync(out, data);
const sha = createHash("sha256").update(data).digest("hex");
console.log(`wrote ${out} ${data.length} bytes sha256=${sha} size 1024x1024`);
