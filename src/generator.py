"""Simple generator for themed cipher notes."""

from __future__ import annotations

from dataclasses import dataclass
from random import choice, randint
from typing import Sequence

@dataclass(frozen=True)
class CipherNote:
    label: str
    flavor: str
    entropy: str
    mood: str


def _pick_phrase(options: Sequence[str]) -> str:
    return choice(options)


def forge_cipher_note(
    stream_id: int,
    palette: Sequence[str],
    detail: Sequence[str],
    mood_palette: Sequence[str],
) -> CipherNote:
    label = f"Stream-{stream_id:04d}"
    flavor = _pick_phrase(palette)
    entropy = f"{_pick_phrase(detail)}-{randint(100, 999)}"
    mood = _pick_phrase(mood_palette)
    return CipherNote(label=label, flavor=flavor, entropy=entropy, mood=mood)
