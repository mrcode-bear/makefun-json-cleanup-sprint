"""JSON Cleanup Sprint: One Program, Perfect Output.

The entry text is a Node.js 22 program (standard library only) that
reads a JSON array of objects from stdin, keeps the first record for
each id, sorts survivors by ascending numeric id, and writes the
resulting JSON array to stdout with every field preserved. This
program writes that source code to /output/entry.txt.

Revision: verified the Map keeps the first record per id in one pass
and the numeric comparator handles negative and large safe ids.
"""

import os

ENTRY = """// Keep the first record per id, sort by numeric id, preserve all fields.
const chunks = [];
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => chunks.push(chunk));
process.stdin.on("end", () => {
  const records = JSON.parse(chunks.join(""));
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }
  const cleaned = [...firstById.values()].sort((a, b) => a.id - b.id);
  process.stdout.write(JSON.stringify(cleaned));
});
"""

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
