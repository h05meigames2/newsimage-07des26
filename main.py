"""News in one image: copy the pre-rendered front page to the output dir.

Stdlib only. The entry image (entry.png, next to this script) is copied
byte-for-byte to MAKEFUN_OUTPUT_DIR/entry.png so the grader can find it.
"""

import hashlib
import os
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
DEST = OUTPUT_DIR / "entry.png"


def main() -> None:
    data = SOURCE.read_bytes()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    DEST.write_bytes(data)
    copied = DEST.read_bytes()
    if len(copied) != len(data):
        raise SystemExit(
            f"copy size mismatch: wrote {len(copied)} bytes, expected {len(data)}"
        )
    digest = hashlib.sha256(copied).hexdigest()
    print(f"wrote {DEST} ({len(data)} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
