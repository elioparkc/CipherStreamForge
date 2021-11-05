# Usage Notes

CipherStreamForge aims to let me jot short cipher stream fragments while pretending to sketch network rituals. The current CLI is very simple but I plan to expand it step by step.

## Workflow

1. Install the package locally via `pip install -e .` once a packaging story exists.
2. Run `python -m src.cli` and adjust the count to batch together as many stream notes as needed.
3. Use the optional `--seed` flag if you want reproducible starting labels.

## Next items

- Add a config layer so colleagues can drop their own palettes.
- Expand the generator so it tracks provenance metadata (timestamp, mood, etc.).
- Drop sample exports into `./exports` later if I need to keep artifacts.
