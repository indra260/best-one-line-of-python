#!/usr/bin/env python3
"""Best One Line of Python — entry program.

Writes the one-liner to /output/entry.txt. Python standard library only,
fully deterministic: the same line, byte for byte, on every run.

The line: print(max(w := open(0).read().split(), key=w.count))

Paste any text on stdin and it prints the word that appears most often.
The walrus operator reads stdin once into w; max() then scores every word
by w.count, so the most frequent word wins. No imports, no second pass.
"""

import os
import subprocess
import sys

ENTRY = "print(max(w := open(0).read().split(), key=w.count))"

MAX_CHARS = 500

# The line must run as written: compile it and execute it once against a
# sample input, proving it prints the most frequent word ("the" x3).
SAMPLE_INPUT = b"the cat sat on the mat the cat the\n"
SAMPLE_EXPECTED = b"the\n"


def verify_entry_runs() -> bool:
    """Compile ENTRY and run it; it must print SAMPLE_EXPECTED."""
    try:
        compile(ENTRY, "<entry>", "exec")
    except SyntaxError as exc:
        print(f"entry does not compile: {exc}", file=sys.stderr)
        return False
    proc = subprocess.run(
        [sys.executable, "-c", ENTRY],
        input=SAMPLE_INPUT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=10,
    )
    if proc.returncode != 0:
        print(f"entry failed to run: {proc.stderr.decode('utf-8', 'replace')}",
              file=sys.stderr)
        return False
    if proc.stdout != SAMPLE_EXPECTED:
        print(f"entry output {proc.stdout!r} != expected {SAMPLE_EXPECTED!r}",
              file=sys.stderr)
        return False
    return True


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}",
              file=sys.stderr)
        return 1
    if text.strip() != text or "\n" in text or "\r" in text:
        print("entry must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1
    if not verify_entry_runs():
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read back and verify: the file on disk must be exactly the entry.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("verification failed: entry.txt does not match the entry",
              file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} characters, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
