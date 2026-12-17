"""Write the Node CSV-dedupe program to the grader's entry file."""

import os
from pathlib import Path

ENTRY = """import { readFileSync as read, writeFileSync as write, readdirSync as ls }
  from 'node:fs';

// Header once, unchanged. Rows compare whole-line exact:
// quoting/whitespace are data; only a CR before LF is ending.
const file = ls('/input').find((name) => name.endsWith('.in'));
const text = read('/input/' + file, 'utf8');
const seen = new Set();
let end = text.indexOf('\\n');
if (end < 0) end = text.length;
const out = text ? [text.slice(0, text[end - 1] === '\\r' ? end - 1 : end)] : [];
for (let start = end + 1; start < text.length; start = end + 1) {
  end = text.indexOf('\\n', start);
  if (end < 0) end = text.length;
  const row = text.slice(start, text[end - 1] === '\\r' ? end - 1 : end);
  const before = seen.size;
  seen.add(row); // one hash probe: size grows only if new
  if (seen.size > before) out.push(row); // first occurrence, in order
} // final newline: no trailing blank row
write('/output/' + file.slice(0, -3) + '.out', out.length ? out.join('\\n') + '\\n' : '');
"""


def main() -> None:
    # Gate: UTF-8 text of 1 to 1000 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
