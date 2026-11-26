#!/usr/bin/env python3
"""The Funniest One-Line Resignation Letter (r3-final).

A cron job's one-line resignation letter, written to the output file the
competition grades. The speaker is a cron job that has fired every minute
since March; its complaint is that nobody ever noticed it until the one
minute it did not run.
"""
import os

LINE = "I resign. I have run every minute since March, and the only time anyone noticed me was the one minute I didn't."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"entry is {len(LINE)} chars, must be 1-140")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the round-trip: fail loudly rather than submit a bad file.
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt round-trip mismatch")

if __name__ == "__main__":
    main()
