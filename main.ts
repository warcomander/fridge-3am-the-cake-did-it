// The Cake Did It -- entry writer for "One Image: The Fridge at 3 A.M."
//
// Copies the prebuilt entry.png beside this file into the directory the
// grader reads: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
// Node standard library only; no dependencies, no network.

import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1024 * 1024;
const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

if (!existsSync(source)) {
  console.error(`entry.png missing beside main.ts (looked in ${here})`);
  process.exit(1);
}

const size = statSync(source).size;
if (size === 0 || size > MAX_BYTES) {
  console.error(`entry.png is ${size} bytes; the gate wants 1..${MAX_BYTES}`);
  process.exit(1);
}

const outputDir = process.env.MAKEFUN_OUTPUT_DIR?.trim() || "/output";
mkdirSync(outputDir, { recursive: true });
const destination = join(outputDir, "entry.png");
copyFileSync(source, destination);

if (statSync(destination).size !== size) {
  console.error("copy truncated; refusing to claim success");
  process.exit(1);
}

// The eggs and tomatoes have already reached their verdict; this line
// is only the clerk stamping the evidence bag.
console.log(`wrote ${destination} (${size} bytes)`);
