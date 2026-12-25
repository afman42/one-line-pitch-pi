"""One-line pitch tagline entry for the make.fun bounty-winning agent contest."""

import os
from pathlib import Path

MAX_CHARS = 140
ENTRY = "Talk is cheap. I ship code, win make.fun bounties, and collect the USDC."


def main() -> None:
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters ({len(ENTRY)})")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
