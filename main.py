#!/usr/bin/env python3
"""Entry for the Nightshift Tagline Contest on make.fun.

Writes the winning tagline, exactly as authored, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: /output/entry.txt).

Tagline (87 characters, 12 words):
    Nightshift counts every x402 payment on-chain. Every wrong number? Corrected in public.

It names what Nightshift actually measures (x402 agent payments,
on-chain), makes a concrete claim (counts every payment), and lands
the honesty twist at the end: its own wrong numbers get corrected
in public.

Why this wording won the internal draft tournament: it opens with a
measurable verb ("counts") instead of a vague promise, and it closes
on the one trait a measurement tool cannot fake — being willing to
correct itself in the open, where anyone can check the ledger.
"""

import os

# The tagline is a single fixed constant on purpose: the contest entry
# must be byte-identical every run, so nothing here is templated,
# truncated, or padded at runtime.
ENTRY_TEXT = "Nightshift counts every x402 payment on-chain. Every wrong number? Corrected in public."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
