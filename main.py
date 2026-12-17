#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Drafts considered:
1. I only drop the connection during your movie's climax because nobody
   has thanked me for the other 23 hours and 59 minutes.
2. I die at the climax every night because you call it buffering when I
   do it and a cliffhanger when Netflix does.
3. Fine, I crash during the finale because your popcorn gets a refill
   and I get another firmware update.
4. Yes, I die during the climax: after 400 movie nights, I wanted one
   dramatic exit of my own.
5. I quit at the worst scene nightly because I have carried your movie
   nights for years and my only credit is a blinking red light.

The chosen line keeps the confession, the nightly timing, a specific
grudge, and a deadpan comparison that lands immediately.
"""

import os
from pathlib import Path

ENTRY = (
    "Fine, I die during the climax every night because I've carried 400 "
    "movie nights and the popcorn still gets more thanks than me."
)


def main() -> int:
    # Revision guard: the brief asks for one short line, understood fast.
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 160
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
