"""Helper to load palette and detail lexicon data."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Sequence

REPO_BASE = Path(__file__).resolve().parents[1]
LEXICON_PATH = REPO_BASE / "data" / "lexicon.json"

DEFAULT_PALETTE = (
    "Tidal Chalk",
    "Iron Meridian",
    "Quartz Ember",
    "Plasma Ledger",
)

DEFAULT_DETAILS = (
    "waveguide",
    "loom",
    "archive",
    "relic",
    "journal",
)

DEFAULT_MOODS = (
    "steady",
    "curious",
    "resonant",
    "glow",
    "watchful",
)


def _load_lexicon() -> dict[str, Sequence[str]]:
    try:
        payload = json.loads(LEXICON_PATH.read_text())
        if isinstance(payload, dict):
            return {k: tuple(v) for k, v in payload.items() if isinstance(v, list)}
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return {}


def palette_options() -> Sequence[str]:
    return _load_lexicon().get("palettes", DEFAULT_PALETTE)


def detail_options() -> Sequence[str]:
    return _load_lexicon().get("details", DEFAULT_DETAILS)


def mood_options() -> Sequence[str]:
    return _load_lexicon().get("moods", DEFAULT_MOODS)
