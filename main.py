"""Entry for make.fun: What Your Smart Fridge Judges You For at 2 AM."""
import os
from pathlib import Path

LINE = "2 AM update: he's opened me four times, the cheese is hiding, and the leftovers have started a support group."

def write_entry():
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    write_entry()
