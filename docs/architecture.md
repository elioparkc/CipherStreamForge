# Architecture Notes

CipherStreamForge is intentionally small, but I treat the code as layers:

- `src.generator` describes how a single note is forged using palette/detail pairs.
- `src.catalog` hides the configuration loading and can grow into a plugin loader.
- `src.streams` bundles the notes so I can keep a tidy record of every run.
- `src.cli` orchestrates the experience for future me when I just want to jot a stream quick.

I plan to add a persistence layer (probably a YAML-based log) and a basic web view in a later sprint.
