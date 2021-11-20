from src.catalog import detail_options, palette_options
from src.streams import compose_batch


def test_compose_batch_respects_count():
    palette = palette_options()
    detail = detail_options()
    batch = compose_batch(seed=42, count=3, palette=palette, detail=detail)
    assert len(batch.notes) == 3
    assert batch.seed == 42


def test_compose_batch_generates_unique_labels():
    palette = palette_options()
    detail = detail_options()
    batch = compose_batch(seed=1, count=2, palette=palette, detail=detail)
    labels = {note.label for note in batch.notes}
    assert labels == {"Stream-0001", "Stream-0002"}
    assert all(note.flavor in palette for note in batch.notes)
