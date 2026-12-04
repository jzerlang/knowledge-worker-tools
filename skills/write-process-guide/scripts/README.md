# scripts/

This package needs no executable helpers. It works through a chat and saves a plain document through whatever the host offers; there is nothing to compile or run.

The package's own checks live in `tests/` and run offline with the standard library only. If a later iteration genuinely needs a helper, add it here: standard library first, no network, no file writes at import, and a short note in [SKILL.md](../SKILL.md) saying when the host should run it.
