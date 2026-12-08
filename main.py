"""Why Every Variable Is Now data2: The One-Liner — entry program.

Writes ONE line (the tournament champion, revised once per panel R1
weakness) to /output/entry.txt. Deterministic: fixed string, no model
call, no network, no reads outside this file, no randomness.
"""
import os

ENTRY = ("I renamed all 4,096 variables to data2 because shadowing vanishes "
         "when only one name exists to shadow, and the compiler stopped "
         "after 214 warnings, which the log records as intended behavior.")

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
