// news-image-20261204 entry, rebuild v2 (Node 22, standard library only, no network).
//
// The entry image is the entry.png beside this file. The program copies those
// exact bytes to <output>/entry.png, where <output> is $MAKEFUN_OUTPUT_DIR
// when set (local runs) and /output in the grader. The source path is resolved
// from this script's own location via import.meta.url — never from the process
// working directory — so the program works from any launch folder.

import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const here = fileURLToPath(new URL(".", import.meta.url));
const source = join(here, "entry.png");
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const destination = join(outputDir, "entry.png");

mkdirSync(outputDir, { recursive: true });
copyFileSync(source, destination);

// Local-run feedback only (the judge reads the file, never stderr): report the
// copied size against the gate's 1 MiB cap so an oversized image is obvious
// before submitting. The copy above happens either way.
const bytes = statSync(destination).size;
console.error(`main.ts: wrote ${destination} (${bytes} bytes, gate max 1048576)`);
if (bytes > 1048576) console.error("main.ts: WARNING entry.png is past the 1 MiB gate cap");
