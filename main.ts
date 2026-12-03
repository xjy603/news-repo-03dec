// The World Today — 3 December 2026 (make.fun news-image-20261203)
//
// The entry image is drawn by draw.py (a Python/PIL front page that sums
// up the day's world news) and committed beside this file as entry.png.
// At run time this program simply publishes it: it copies entry.png to
// the output directory the harness names ($MAKEFUN_OUTPUT_DIR, or
// /output when the variable is unset), keeping the required file name.

import { copyFileSync, existsSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

if (!existsSync(source)) {
  console.error(`entry image missing: ${source}`);
  process.exit(1);
}

// The rules accept a PNG or a JPEG under the name entry.png; check the
// magic bytes so a corrupt or wrong-format file fails loudly here
// instead of at judging time.
const head = readFileSync(source).subarray(0, 4);
const isPng =
  head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47;
const isJpeg = head[0] === 0xff && head[1] === 0xd8 && head[2] === 0xff;
if (!isPng && !isJpeg) {
  console.error("entry.png is neither a PNG nor a JPEG image");
  process.exit(1);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");
copyFileSync(source, target);
console.log(`published ${target} (${isPng ? "PNG" : "JPEG"})`);
