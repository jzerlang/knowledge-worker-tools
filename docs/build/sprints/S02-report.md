# Sprint S02 report: copy red-team-a-draft

## 1. Copy and diff

- Copy command: `cp -a <collection>/skills/red-team-a-draft <new-repo>/skills/` (destination parent created with `mkdir -p`).
- The source contained no `__pycache__` folders and no `.pyc` files, so nothing needed excluding. Ten files were copied.
- Diff command: `diff -r -x __pycache__ -x '*.pyc' <collection>/skills/red-team-a-draft <new-repo>/skills/red-team-a-draft`
- Result: empty (exit 0). The copy is byte-identical to the source.
- The source in `<collection>` was not modified.

## 2. Tests (run from the copied folder, offline)

- `python3 -I -m unittest discover -s tests`: 5 tests run, 3 passed, 2 failed (exit 1).
- `python3 -m pytest tests -q` (pytest 9.1.1 is installed): same result, 2 failed, 3 passed (exit 1).
- Failing tests: `test_canonical_method_has_eight_slots_in_order` (tests/test_package.py:88) and `test_canonical_method_marks_tail_slots_required_and_has_hard_stops` (tests/test_package.py:97). Both fail with `AssertionError: False is not true : canonical method file is missing`.
- Cause: `tests/test_package.py:31` sets `REPO_ROOT = FILE.parents[3]`, and line 59 sets `CANONICAL_METHOD = REPO_ROOT / "templates" / "red-team-review-method.md"`. In the new repo that resolves to `<new-repo>/templates/red-team-review-method.md`, which does not exist. The tests assume the collection repo layout. Not patched, as instructed.
- Test caches created by these runs were deleted from the copy.

## 3. Dead references (paths that will not exist in the new repo)

Each line below is a file:line that contains at least one reference to a path that will not exist here. There are 49 such lines in total (grep for `templates/`, `research/`, `gates/`, `WORK_CLAIMS`, `collection` and `tools/validate_skills.py`).

- `SKILL.md` (23 lines): 14, 20, 26, 38, 40, 45, 50, 52, 53, 59, 65, 66, 67, 68, 72, 76, 77, 78, 79, 83, 96, 111, 121.
- `README.md` (6 lines): 5, 30, 41, 45, 49, 56.
- `references/CONTRACT_AND_HARD_STOPS.md` (10 lines): 3, 22, 26, 37, 39, 43, 48, 52, 53, 54.
- `references/README.md` (2 lines): 9, 21.
- `references/RED_TEAM_METHOD.md` (1 line): 79.
- `scripts/README.md` (2 lines): 12, 53.
- `tests/test_package.py` (5 lines): 5, 11, 14, 31, 38.

Paths referenced: `templates/red-team-review-method.md` (canonical method), `research/red-team-method-enhancement/...` (gate and provenance records), `research/memory-skill-iteration-01/...` (`references/RED_TEAM_METHOD.md:79`), `tools/validate_skills.py` (the common validator), and `collection` (`SKILL.md:14`, `README.md:5`, `tests/test_package.py:31`). `WORK_CLAIMS` and `gates/` as a root folder do not appear. The `gates/` hits are all inside `research/` paths.

The most consequential are the `templates/red-team-review-method.md` references, which the bundled `references/RED_TEAM_METHOD.md` is meant to mirror, and the test setup at `tests/test_package.py:31` and `:59`. The `research/` references are provenance citations and will be dead links but do not affect execution.

## 4. One-sentence summary (plain English)

This skill takes a draft plan, skill, or decision and produces a fixed-format written review that attacks its weakest assumptions and names the most important thing to settle before anyone builds on it.

## 5. Sensitive-content scan

- Employer name: none found in any text file in the copy. The word is not written here.
- Machine-local paths (machine-home folder paths): none in text files. The only machine-local paths are the test-setup lines above, which are referenced in section 2.
- Credentials, API keys, tokens, passwords, private keys, or internal URLs: none found in text files.
- Hits in `.pyc` files were from my own test run and were deleted.

## Notes

- AGENTS.md asks for a commit per sprint and a push to `main`. The instruction for this sprint was no commit and no push, so neither was done. The copy is uncommitted in `<new-repo>`.
- SPRINTS.md was not edited: this sprint's write scope was limited to the skill folder and this report. SPRINTS.md shows S1 as in progress and S2 as claimed. S2 was run now as instructed, and the S2 row still needs updating, along with a claim for the S2 paths.
- Pre-existing state in `knowledge-worker-tools` (not created by this sprint): `README.md` is modified, and `AGENTS.md`, `CONTEXT.md`, `LICENSE`, `SPRINTS.md` and `skills/` are untracked. I created `sprints/` (for this report) and `skills/` (for the copy).

## Addendum: making the skill self-contained (2026-11-25)

Authorised by Julie. Work was done in the skill folder only; nothing was committed and the collection was not touched.

- Copied: no new files from the collection. The canonical method was already bundled byte for byte as `references/RED_TEAM_METHOD.md`, so it was renamed to `references/CANONICAL_METHOD.md` (one copy, no duplicate). Added `CHANGELOG.md` with the "Changes from the collection copy" section.
- Rewritten: all 49 dead-reference lines across `SKILL.md`, `README.md`, `references/*.md`, `scripts/README.md` and `tests/test_package.py`. Method citations now point to `references/CANONICAL_METHOD.md` with the same line numbers; gate and research file citations were reduced to the rule labels, and the README holds a plain-text provenance summary. Version 0.1.3, updated 2026-11-25.
- Tests: `REPO_ROOT` removed; the canonical tests read the in-skill method; the bundled-copy test was merged into them; added frontmatter and in-folder-link checks (the old validator's job). `python3 -I -m unittest discover -s tests`: 6 run, 6 passed. `evals/evals.json` parses as valid JSON (7 cases).
- Grep for the internal folder names, the local home directories and the employer name: zero hits. Pycache removed.

Unsure or needing judgement:

- `references/CANONICAL_METHOD.md` is no longer byte-identical to the collection original: line 79 (Provenance) cited a research file path, which conflicts with the zero-hit requirement. Only that line differs (checked with diff). Decide whether to keep it that way or accept the path.
- The README keeps a summary of the R1 to R18 red-team verdicts, from memory of the old text; the supporting records are not shipped. The "adopted" or "deferred" wording is unchanged in substance.
- Added two tests, so the count is now 6 rather than 5; the validator is no longer there to cover frontmatter and links.
