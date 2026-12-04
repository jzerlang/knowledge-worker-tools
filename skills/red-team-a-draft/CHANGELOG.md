# Changelog

## 0.1.3 - 2026-11-25

### Changes from the earlier version

This skill was first released in a wider set of skills and has been made self-contained so it works when installed on its own. No rule, heading, hard stop or output slot was changed.

- Moved: the canonical method now lives at `references/CANONICAL_METHOD.md` (formerly the bundled `references/RED_TEAM_METHOD.md`, which mirrored a file outside the skill). There is now one copy, so nothing can drift. One line differs from the earlier version: the Provenance line, which cited an internal file path, now describes the first run without naming internal files. Line numbers cited elsewhere are unchanged.
- Rewritten: every citation of the method now points to `references/CANONICAL_METHOD.md` with the same line numbers.
- Removed: file-path citations of gate records, research notes and an external validator. The rule labels (R1 to R14, `R11-CONTRACT`, F4, F6) stay.
- Tests: `tests/test_package.py` no longer reads anything above the skill folder. The two tests that expected the method at a repository root now read `references/CANONICAL_METHOD.md`; the duplicate bundled-copy test was dropped. Two small stdlib checks (frontmatter, relative links stay inside the folder) replace what the external validator used to do. Six tests, all offline.
- Docs: `README.md`, `references/README.md`, `references/CONTRACT_AND_HARD_STOPS.md` and `scripts/README.md` reworded to match.
- 25 Nov 2026: `README.md` rewritten quick-start first for non-technical readers. Skill behaviour is unchanged.
- Metadata: version 0.1.2 to 0.1.3; updated 2026-11-25.

## 0.1.4 - 2026-12-04

No rule, heading, hard stop or output slot was changed. The skill behaves exactly as it did in 0.1.3.

- Docs: internal development vocabulary was rewritten in plain English, so a reader outside the original project can follow it. The "Grounding status" note, the Provenance line, the hygiene rule and the references to internal plans and gates were reworded. The eight-slot contract, the method steps, the hard stops and the three evidence labels are untouched.
- Docs: the number of eval cases is now stated as seven in `scripts/README.md`, matching `evals/evals.json`.
- Metadata: version 0.1.3 to 0.1.4; updated 2026-12-04.

