#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun entry.

Writes exactly one emoji to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt): the coffin. The wallet is
dead — not resting, not sleeping, dead and buried. Stdlib only,
no network, no clock, no file reads, no local imports,
deterministic: every run writes byte-identical output.
"""

import os

EMOJI = "\u26b0"  # coffin


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(EMOJI + "\n")


if __name__ == "__main__":
    main()
