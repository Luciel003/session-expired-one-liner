"""make.fun entry: one painful session-expired line."""
from __future__ import annotations

import os
from pathlib import Path

LINE = (
    "Your session expired mid-sentence. "
    "The rest of this notice is what you were about to—"
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
