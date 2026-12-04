# Changelog

## 0.1.1 - 2026-12-04

The skill content itself is unchanged from the 2026-11-25 revision. No rule, heading, hard stop or output slot was touched.

- Released: this skill is released in this repository, at `skills/write-process-guide/`.
- Removed: internal references to research and review files that sit outside this package. The package now names no file a reader cannot open.
- Added: a single-file build at `dist/write-process-guide.md`, generated from the skill folder. It holds the whole method in one file, so the skill can be used by copying one URL and asking an AI tool to fetch it, with nothing to download and nothing to install.
- Docs: the README gained the one-link route.
- The skill has still never been run against a live model, and no real expert session has been run. The offline checks cover the file structure only, and the README says so.
