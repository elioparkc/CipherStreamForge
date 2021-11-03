"""Command line interface for CipherStreamForge."""

from __future__ import annotations

import argparse
from dataclasses import asdict
from typing import List

from .generator import forge_cipher_note

PALETTE = [
    "Tidal Chalk",
    "Iron Meridian",
    "Quartz Ember",
    "Plasma Ledger",
]

DETAILS = [
    "waveguide",
    "loom",
    "archive",
    "relic",
    "journal",
]


def parse_args(args: List[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Draft handcrafted cipher stream notes.")
    parser.add_argument("count", type=int, nargs="?", default=3, help="How many notes to craft.")
    parser.add_argument("--seed", type=int, help="Optional starting index for streams.")
    return parser.parse_args(args)


def run_cli() -> None:
    parsed = parse_args()
    base_index = parsed.seed or 1
    for offset in range(parsed.count):
        note = forge_cipher_note(stream_id=base_index + offset, palette=PALETTE, detail=DETAILS)
        print(f"{note.label}: {note.flavor} [{note.entropy}]")


if __name__ == "__main__":
    run_cli()
