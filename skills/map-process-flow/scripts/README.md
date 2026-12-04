# scripts/

This package needs no executable helpers. It works through a chat and keeps one plain document only when the host's document tool confirms a save; there is nothing to compile or run. The hand-off list is plain text so a person can edit it in any text tool without a renderer.

The package's own checks live in `tests/` and run offline with the standard library only. If a later iteration genuinely needs a helper, add it here: standard library first, no network, no file writes at import, and a short note in [SKILL.md](../SKILL.md) saying when the assistant should run it.
