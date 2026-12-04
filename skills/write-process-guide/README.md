# write-process-guide, v0.1.1

Released package at `skills/write-process-guide/`. This is the canonical copy.

## What it does

Helps a non-technical expert write down one task they know well as a short guide a capable newcomer could follow. It works in chat, one question at a time, shows a draft before calling it done, and keeps one plain document only when the host provides successful save evidence. Otherwise the full text stays in chat for copying.

English is the default. An explicit language choice is recognised without a redundant question. The skill makes no language-quality promise, and full language support is out of scope.

## Try it without installing

There is a single-file version of this skill, with the whole method in it. If your AI tool can fetch a web page, this is the quickest way in. Paste this into a new chat and add what the skill asks for.

```
Fetch https://raw.githubusercontent.com/jzerlang/knowledge-worker-tools/main/skills/write-process-guide/dist/write-process-guide.md and follow it as the write-process-guide skill.

[your notes here]
```

The file is generated from this folder by the repository build script, and a test checks it has not drifted. The skill behaves the same either way.

## Contents

| Path | Purpose |
|---|---|
| `SKILL.md` | Frontmatter, non-negotiables, language tree, question ceiling, conversation steps and output shape. |
| `evals/evals.json` | 25 repository-native JSON cases: routing, first replies, main branches, host states and 6 protective negatives. |
| `references/` | On-demand detail: matching the expert, layout, early draft, own closing check, plain words, saving and provenance. |
| `tests/test_package.py` | Offline contract tests; standard library only, no network. |
| `scripts/` | No helpers; see its README. |
| `LICENSE` | MIT terms, so they travel with the folder. |

The live package contains 25 JSON cases, including 6 protective negatives. Assertions use `Routing:` and `Output:` prefixes inside the repository's single `assertions` list; the shared consumer reads that list as a whole.

Scripted multi-turn review material is kept outside this package. Those 15 plain Markdown scenarios are research evidence, not part of the live package or its executable eval contract.

## Grounding

Built from a design review that settled which outside methods to adopt, in fresh words. No outside text or example is copied. The rule-to-review-row map, release history, working choices and superseded language record are in [references/provenance.md](references/provenance.md).

The owner's approval of 2026-11-25 authorises this revision, including the bounded language tree, expanded privacy exclusions and evidence-based saving states. Historical review records are unchanged.

## Checks

Run from this folder:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests
```

The tests are offline and cover the package's own contracts. They do not run a live model, call an API or prove host save behaviour.

## Unknowns

No real expert or live model session has tested the conversation. The question ceiling, label wording, names and upkeep defaults, language mode and "last time" opening remain working choices. Host capabilities vary and must be checked through actual tool results. Full language support remains out of scope. Source licences were not checked; this package carries no clip text.
