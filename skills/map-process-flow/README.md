# map-process-flow: hand-off list package

**Version:** 0.1.1
**Status:** released at `skills/map-process-flow/`

This package helps a team lead see how work passes between several people before anyone writes step-by-step guides. From supplied notes or a short interview, it draws out who hands what to whom and shows a plain hand-off list in chat. It uses one row per hand-off, repeats roles for hand-backs, uses one row per recipient for a fork, and marks unknown facts where they belong.

The conversation stays short: one question per message, an early map, and at most six follow-up questions before that map. Roles are the default. Supplied operational numbers, role names, document names and time limits are kept exactly. The map describes today only. It closes by suggesting a check with the people who do the work.

The output is chat first, plus one plain document only when the host's document tool confirms a save. If there is no save, or a save fails, the whole map stays in chat as text to copy. Existing documents are never overwritten. No Office file, spreadsheet, diagram or executable is required.

It does not write one person's step-by-step guide. That remains the job of its sibling package, `write-process-guide`; the two meet where one person's part ends and the next hand-off begins. Task-owner lists, action lists, policies, proofreading, instructions for an AI, improvement or future-state planning, business cases and automation assessments are outside this package.

## Try it without installing

There is a single-file version of this skill, with the whole method in it. If your AI tool can fetch a web page, this is the quickest way in. Paste this into a new chat and add what the skill asks for.

```
Fetch https://raw.githubusercontent.com/jzerlang/knowledge-worker-tools/main/skills/map-process-flow/dist/map-process-flow.md and follow it as the map-process-flow skill.

[your notes here]
```

The file is generated from this folder by the repository build script, and a test checks it has not drifted. The skill behaves the same either way.

## Contents

| Path | Purpose |
|---|---|
| `SKILL.md` | Frontmatter, non-negotiables, conversation steps and the hand-off list shape. |
| `evals/evals.json` | Repository-native routing and first-turn cases, including sparse and complete supplied notes. |
| `references/` | On-demand detail: matching the lead, map shape, early map, own closing check, plain words, saving and provenance. |
| `tests/test_package.py` | Offline skill-specific tests; standard library only, no network. |
| `scripts/` | No helpers; see its README. |
| `LICENSE` | MIT terms, so they travel with the folder. |

## Grounding and release history

The original design passed its review on 2026-11-23, and the first build was promoted after that. This 0.1.1 revision follows the owner's approval on 2026-11-25.

The historical review records an English-only default. The owner's later approval authorises bounded follow-the-lead language use: English remains the default, an explicit choice is followed without redundant confirmation, and no language-quality promise is made. Full language support remains out of scope.

The rule-to-verdict map, superseded working choices and remaining unknowns are in [references/provenance.md](references/provenance.md). No outside text or example is copied.

## Privacy

The map and any saved document exclude confidential client, commercial, HR, pay, health and performance material, as well as credentials and personal contact details. The assistant says what was omitted without repeating the sensitive value. It does not claim that the original chat message was deleted.

## Checks

Run the package checks from this folder:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests
```

The tests are offline. Most contract checks are structural phrase checks. The worked-example tests parse table cells and compare row placement and gap-question correspondence relationally. They do not test live model behaviour.

## Unknowns

No real team lead session has been run. The six-question ceiling, the early-map wording and the "last real time" opening remain working choices. Host saving must be checked on each call; no host guarantee is made. Live model behaviour was not tested for this revision. Full non-English support and reading ease remain out of scope or unknown.
