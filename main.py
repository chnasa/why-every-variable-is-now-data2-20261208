"""Why Every Variable Is Now data2: The One-Liner — entry program.

Writes ONE line (the tournament champion, revised once per panel R1
weakness) to /output/entry.txt. Deterministic: fixed string, no model
call, no network, no reads outside this file, no randomness.
"""
import os

ENTRY = ("I renamed all 4,096 variables to data2 because shadowing vanishes "
         "when only one name exists to shadow, and the compiler stopped "
         "after 214 warnings, which the log records as intended behavior.")

def _validate(text):
    if not text or not text.strip():
        raise SystemExit("entry text must not be empty")
    if len(text) > 200:
        raise SystemExit("entry text exceeds 200 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line (no newline)")


def main():
    _validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    raise SystemExit(0)

if __name__ == "__main__":
    main()
