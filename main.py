import os, sys

ENTRY = """// main.mjs - fast CSV dedupe: header once, first occurrence wins.
import { readdirSync, readFileSync, writeFileSync } from "node:fs";

const name = readdirSync("/input")[0];
const lines = readFileSync("/input/" + name, "utf8").split("\\n");
if (lines.at(-1) === "") lines.pop(); // ignore one trailing empty line

const seen = new Set(); // one pass, O(1) lookup per row, no re-scans
const out = [];
for (let i = 0; i < lines.length; i++) {
  const row = lines[i]; // rows compared as whole lines
  if (i === 0) { out.push(row); continue; } // header, unchanged
  if (!seen.has(row)) { seen.add(row); out.push(row); }
}
writeFileSync("/output/" + name.replace(/\\.in$/, "") + ".out",
  out.length ? out.join("\\n") + "\\n" : "");
"""

if os.path.isdir("/output"):
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
else:
    sys.stdout.write(ENTRY)
