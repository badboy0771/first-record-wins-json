"""Write the entry text: a Node.js 22 program for the JSON cleanup task.

The program reads a JSON array of objects from stdin, keeps the first
record for each id, sorts the survivors by ascending numeric id, and
writes the resulting JSON array to stdout with every field preserved.
"""

import os

ENTRY = """// JSON cleanup: keep the first record for each id, then sort by id.
import { readFileSync } from "node:fs";

// Read stdin whole: the input is one valid JSON array.
const records = JSON.parse(readFileSync(0, "utf8"));

// One pass: index the first record seen for each id in a Map;
// later duplicates, even with different data, are ignored.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort numerically, never as strings: negatives and large safe
// integers order by value. Comparing with < and > rather than
// subtracting stays exact at the safe-integer extremes. Records
// pass through untouched, so every field, nested ones included,
// is preserved.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Write exactly the resulting JSON array, nothing else.
process.stdout.write(JSON.stringify(cleaned) + "\\n");
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Write straight to the target (no mkstemp: the grader runs as a
    # different user and must be able to read the file), then chmod.
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
