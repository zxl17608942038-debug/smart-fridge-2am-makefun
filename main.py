"""Smart fridge group-chat entry: one sentence, under 180 characters."""
import os
from pathlib import Path

ENTRY = (
    "2 AM update: he's opened me four times, the cheese is hiding, "
    "and the leftovers have started a support group."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
