"""BTC Tomorrow: Sharpest Price Call Wins — deterministic entry writer.

Market snapshot used for the call (8 Dec, ~00:38 UTC): BTC ~$47,050-47,340,
24h range $45,830-$48,737, rebounding from Saturday's ~$40,875 low, with
resistance at $48,700 then $50,000 and support at $45,850 / $45,000.
Thesis: the rebound has already printed a clear 24h high at $48,737, so the
nearest forced flow in the next 24 hours is buy stops and short covering
triggered above $48,700, pulling price toward the $50,000 magnet. The call
commits to a close just under that magnet and dies on an hourly close back
below the $45,850 support shelf.
"""

import os

ENTRY = (
    "Tomorrow BTC will break $48,737 and close at $49,840: stops stacked "
    "above $48,700 turn Saturday's rebound from $40,875 into forced "
    "short-covering toward $50,000. Any hourly close below $45,850 kills "
    "the call."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 400, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    assert ENTRY.count(". ") == 1 and ENTRY.endswith(".")
    for token in ("Tomorrow", "BTC", "$49,840", "$45,850"):
        assert token in ENTRY, token
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY and not written.endswith("\n")


if __name__ == "__main__":
    main()
