#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans - one-liner entry for make.fun.

The label is honest because it lists the real composition of a human
(60% water, 30% bad decisions, 10% caffeine) and the real side effects
(ghosting, overthinking, replying 'haha' to everything). It reads like a
drug warning label, which makes the honesty land as a joke: the "side
effects" are not medical, they are social, and everyone recognises them.

Writes the single line (under the 199 limit) to /output/entry.txt,
where the judge reads it.
"""
import os

LINE = "WARNING: Human. 60% water, 30% bad decisions, 10% caffeine. Side effects: ghosting, overthinking, replying 'haha' to everything. No warranty, no refunds, no idea what they're doing."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Confirm the line fits the 199-char gate before the judge sees it.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    print(f"Wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
