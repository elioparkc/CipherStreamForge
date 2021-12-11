"""Utility to bundle cipher notes into batches for records."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from .generator import CipherNote, forge_cipher_note


@dataclass(frozen=True)
class StreamBatch:
    seed: int
    notes: tuple[CipherNote, ...]


def compose_batch(
    seed: int,
    count: int,
    palette: Sequence[str],
    detail: Sequence[str],
    mood: Sequence[str],
) -> StreamBatch:
    notes = tuple(
        forge_cipher_note(
            stream_id=seed + index,
            palette=palette,
            detail=detail,
            mood_palette=mood,
        )
        for index in range(count)
    )
    return StreamBatch(seed=seed, notes=notes)
