// Cutest Dog Picture Showdown — entry program.
//
// The picture itself ("Biscuit", a golden-retriever puppy portrait) is
// drawn by draw_dog.py and shipped in this repository as dog.png.
// This program only copies that file, byte for byte, to the output
// path the grader reads — no network, no Pillow, no other dependency.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "dog.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

// Verify what we wrote: a whole PNG, 1024x1024, under the 1 MiB gate.
// Fail loudly instead of handing the grader a broken file.
const out = readFileSync(target);
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!out.subarray(0, 8).equals(PNG_MAGIC)) throw new Error("entry.png is not a PNG");
if (out.length > 1_048_576) throw new Error(`entry.png too large: ${out.length} bytes`);
const width = out.readUInt32BE(16);
const height = out.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png must be 1024x1024, got ${width}x${height}`);
}
console.log(`wrote ${target} (${out.length} bytes, ${width}x${height})`);
