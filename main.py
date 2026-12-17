#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe entry."""
import os
from pathlib import Path

ENTRY = """HOTEL-LOBBY VANILLA COFFEE SIMMER (room scent only)
Need: 500g water, 18g whole coffee beans lightly cracked, 6g vanilla sugar (or 1/2 split vanilla pod), 4g cocoa nibs, 2g cinnamon stick, 3g dried orange peel, 1g salt.
1. Add all to a small pan; bring to a bare simmer — lazy bubbles, never a rolling boil, which makes coffee harsh.
2. Simmer uncovered on lowest heat 20 min, adding 100g hot water if it falls below half.
3. Rest 5 min off heat, simmer 10 min more: the second warm-up blooms vanilla over coffee.
Scent: warm espresso softened by vanilla cream, cocoa and orange underneath — a quiet hotel lobby at 7am, not a coffee queue.
Safety: room only, never on skin; no oils/solvents. Never leave unattended; keep from children/pets; discard after use."""

CAP = 800


def main() -> None:
    assert 1 <= len(ENTRY) <= CAP, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        Path(out_dir).mkdir(parents=True, exist_ok=True)
        target = Path(out_dir) / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
