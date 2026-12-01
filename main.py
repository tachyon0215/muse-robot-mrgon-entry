#!/usr/bin/env python3
"""Write the entry image to entry.png.

Entry for make.fun's "Tiny Robot Coffee Buddy Art Jam": an AI-generated
tiny robot buddy holding a steaming cup of coffee with both hands,
shipped in this repository as robot.png (1024x1024 PNG, under the
1 MiB gate). Deterministic: a fixed file copy, no network, no clock.

Author notes, written for this entry:
- The robot and its coffee cup must read at a glance, even tiny.
- Big glowing eyes and rosy cheeks carry the whole personality.
- Both hands hold the cup, so the coffee is clearly being held.
- The palette stays warm: cream, teal and a soft cafe backdrop.
- Clean flat shapes were chosen so it works as a game icon.
"""
import os
from pathlib import Path


# Three candidates were generated for this jam and compared by eye:
# a round cream robot holding a teal cup with both hands, a blue robot
# in a knitted scarf behind an oversized orange mug in a vignette, and
# a cream panelled robot presenting a small cup in a busy room scene.
# The first won: clearest subject, warmest face, cleanest silhouette.
MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    data = (Path(__file__).parent / "robot.png").read_bytes()
    if not data.startswith(PNG_MAGIC):
        raise ValueError("robot.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError("image over the 1 MiB gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
