#!/usr/bin/env python3
"""The Office One-Liner Open — entry program.

Writes one joke about office life to /output/entry.txt.
The joke was chosen by head-to-head judging (CrowLLM panel, judge-family
model glm-5.3-flash) over 30 drafted candidates: it beat the other
finalists in both orders, then beat its tighter variants on the same
head-to-head test. Deterministic: no input, no network, no randomness.
"""

from pathlib import Path

JOKE = "We did trust falls at the team offsite. Nobody caught Gary. He's in management now."
# Verified: 83 characters, plain ASCII, no trailing newline — gate is 1-280 chars.


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
