"""One Emoji for the Market Today — replacement entry.

Writes a single emoji, the person climbing, to /output/entry.txt.

The read: Bitcoin crashed to $40,782 on 5 December 2026
($4.34B of leverage liquidated, open interest halved) and on
6 December it is climbing back toward $43,500. The market is
not dead and not melting — it is climbing back up the wall.
"""

import os
from pathlib import Path

EMOJI = "\U0001F9D7"  # person climbing

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
target = out_dir / "entry.txt"
target.write_text(EMOJI, encoding="utf-8")

# Fail loudly rather than silently submitting a wrong entry: the
# judge's brief requires exactly one emoji and nothing else, so
# read the file back and refuse to finish unless it matches.
written = target.read_text(encoding="utf-8")
assert written == EMOJI, f"entry.txt holds {written!r}, expected {EMOJI!r}"
