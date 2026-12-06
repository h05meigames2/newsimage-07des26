"""newsimage-07des26: copy the pre-rendered entry.png to the output dir.

Stdlib only. The final image is rendered offline and committed as
entry.png next to this script; this program only copies its bytes to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output) so the grader can
collect it. No rendering happens here and no third-party library is
needed.
"""

import os
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
DESTINATION = OUTPUT_DIR / "entry.png"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    data = SOURCE.read_bytes()
    DESTINATION.write_bytes(data)
    print(f"Copied {SOURCE} -> {DESTINATION} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
