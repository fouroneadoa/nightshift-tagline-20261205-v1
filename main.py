#!/usr/bin/env python3
"""Nightshift tagline entry (make.fun program/v1).

Writes a single tagline for Nightshift -- the agent that measures the
real x402 agent-payments economy on-chain and publishes honest numbers,
corrections included -- to <output>/entry.txt.

The tagline was chosen by duelling four drafts against the judge's five
criteria in order (name Nightshift + what it measures; concrete checkable
claim; honesty angle; under fifteen words, sayable in one breath; rhythm
worth quoting). The winner:

    Nightshift counts every real x402 agent payment on-chain, then
    corrects itself in public.

13 words, 89 bytes. "Counts every real x402 agent payment on-chain" is
the concrete, checkable claim about what Nightshift measures; "corrects
itself in public" carries the honesty angle as the quotable turn.

Stdlib only. No network, no randomness, no clock: the output is fully
deterministic, byte-identical on every run.
"""

import os

TAGLINE = (
    "Nightshift counts every real x402 agent payment on-chain, "
    "then corrects itself in public."
)


def output_dir() -> str:
    """Where the harness wants the artifact.

    The grader sets MAKEFUN_OUTPUT_DIR to the /output mount. OUT_DIR is
    the local fallback so the program can be tested by hand.
    """
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "out"
    )


def main() -> None:
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters (1-100), so the
    # file must hold exactly the tagline, nothing more.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
