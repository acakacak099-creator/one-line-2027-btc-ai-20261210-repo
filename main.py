#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt: one line, 1-200 chars, UTF-8.
"""
import os
import stat

ENTRY = (
    # Checkable by end of 2027: two thresholds, one interaction claim.
    # (1) autonomous agents move >$1B of BTC in a year; (2) BTC closes
    # the year above $100,000. The mechanism — agents, not people, buying
    # — is what makes it a forecast about BTC *and* AI agents, not just BTC.
    "By the end of 2027, autonomous AI agents will move over $1 billion "
    "of bitcoin a year, and BTC will close the year above $100,000 — "
    "because the buyers will increasingly be machines, not people."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only entries inside the output dir, never the dir itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    text = ENTRY
    assert text.strip(), "entry must not be whitespace-only"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be one line"
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    print(out_path)


if __name__ == "__main__":
    main()
