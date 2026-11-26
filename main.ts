// News-image entry for 25 November 2026 (Node 22, standard library only).
// The image is entry.png beside this file: a one-page newspaper front page
// summing up the world's news of Wednesday 25 November 2026, drawn from
// stories verified against Reuters / AP / CNN / WSJ / Nature.
// The program copies it to /output/entry.png, failing fast if anything is off.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

// sha256 of the entry.png committed beside this file, so a corrupted or
// swapped image fails loudly instead of being submitted silently.
const EXPECTED_SHA256 = 'be25c484fd98d895d4b7508729cc40720ed5895c0aaf8d72ae6ea938749f6c98';

const here = fileURLToPath(new URL('.', import.meta.url));
const out = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = join(here, 'entry.png');

if (!existsSync(src)) {
  throw new Error('entry.png is missing from the repository');
}
const bytes = readFileSync(src);
// PNG magic: 89 50 4E 47 0D 0A 1A 0A
if (bytes.length < 8 || bytes[0] !== 0x89 || bytes[1] !== 0x50 || bytes[2] !== 0x4e || bytes[3] !== 0x47) {
  throw new Error('entry.png is not a PNG file');
}
if (bytes.length > 1048576) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
}
const sha256 = createHash('sha256').update(bytes).digest('hex');
if (sha256 !== EXPECTED_SHA256) {
  throw new Error(`entry.png sha256 mismatch: got ${sha256}`);
}
// PNG IHDR: width and height are big-endian uint32 at offsets 16 and 20.
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
}

mkdirSync(out, { recursive: true });
copyFileSync(src, join(out, 'entry.png'));
console.log(`copied entry.png (${bytes.length} bytes) to ${out}`);
