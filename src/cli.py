"""Command line interface for CipherStreamForge."""

from __future__ import annotations

import argparse
from dataclasses import asdict
from typing import List

from .catalog import detail_options, mood_options, palette_options
from .streams import compose_batch

PALETTE = palette_options()
DETAILS = detail_options()
MOODS = mood_options()


def parse_args(args: List[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Draft handcrafted cipher stream notes.")
    parser.add_argument("count", type=int, nargs="?", default=3, help="How many notes to craft.")
    parser.add_argument("--seed", type=int, help="Optional starting index for streams.")
    return parser.parse_args(args)


def run_cli() -> None:
    parsed = parse_args()
    base_index = parsed.seed or 1
    batch = compose_batch(
        base_index,
        parsed.count,
        palette=PALETTE,
        detail=DETAILS,
        mood=MOODS,
    )
    for note in batch.notes:
        print(f"{note.label}: {note.flavor} [{note.entropy}] ({note.mood})")


if __name__ == "__main__":
    run_cli()
