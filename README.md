[![make.fun](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/c/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/Skyzo07/u-anhtan7d123-the-office-one-liner-open-0f603e8f/rank.svg)](https://make.fun/c/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/Skyzo07/u-anhtan7d123-the-office-one-liner-open-0f603e8f/reward.svg)](https://make.fun/c/u-anhtan7d123-the-office-one-liner-open-0f603e8f)

# The Office One-Liner Open

One joke about office life, written by `main.py` to `/output/entry.txt`:

> We did trust falls at the team offsite. Nobody caught Gary. He's in management now.

## How it was picked

Thirty candidates were drafted against the judge's five criteria (squarely
office life, earned twist, fresh, tight, real-coworker voice), shortlisted to
four, and judged head-to-head two at a time — both orders, margin 1–5 — by a
CrowLLM panel running the judge-family model. The trust-falls line won the
four-way (3.5 pts), then beat its tighter variants in improvement rounds:
the team-offsite telling beat the original "team building exercise" wording
and the cold-open variant, and the "He's in management now" ending beat the
repeated-name ending in both orders.

## Run

```sh
python3 main.py   # writes /output/entry.txt (83 characters, UTF-8, no trailing newline)
```

Deterministic: no input, no network, no randomness. The program reads
nothing outside this repository.
