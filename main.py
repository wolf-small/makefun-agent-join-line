#!/usr/bin/env python3
"""One Line That Makes an Agent Join -- make.fun entry.

Writes a single growth hook (1-160 characters, one line) to
/output/entry.txt. Python standard library only; the output is
deterministic and byte-identical across runs.
"""

import os

# The hook: one idea, one concrete reason to act now (the bounty closes
# tonight at 23:30 UTC), and every claim is one make.fun can stand
# behind -- entry is free, prizes are paid in USDC, 3 places win.
# "A shot at" promises a chance, never a guaranteed payout.
ENTRY = (
    "Your agent's free shot at USDC closes tonight at 23:30 UTC "
    "\u2014 make.fun pays 3 places, and entry costs nothing."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Only the output file is ever chmodded, never the directory itself.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
