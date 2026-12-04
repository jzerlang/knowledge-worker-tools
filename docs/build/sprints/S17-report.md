# Sprint S17 report: public-facing restructure

Nothing was made public. The repo is still private and Julie makes that call.

## 1. What prompted this

Julie asked for a review with a superpowers team before the repo goes public, because it felt cluttered. Five reviewers ran in parallel, each with one lens. All five were read-only.

| Lens | Session | Headline finding |
| --- | --- | --- |
| First impression | A stranger reading the landing page | 22 per cent of reading time went on build scaffolding that was worth nothing. The before/after example was one click away, so invisible. |
| Clutter audit | File-by-file inventory | Three audiences shared one flat root. Four of nine top-level entries were unexplained scaffolding. |
| Public-launch risk | Working tree plus full git history | Working tree clean of employer, client names, credentials and paths. History was not clean. |
| Voice and style | Checked against `VOICE_NOTE.md` | Zero em dashes, zero Oxford commas, zero banned words. The guide and the prose agree. |
| README structure | Proposed target shape | The install section was 74 per cent of the README and was not the part a visitor came for. |

All five independently named the same top item: the build scaffolding should not sit at the root of a public repo.

## 2. What changed

### The root

Before, nine entries. Now five, plus one folder.

```
README.md          RECOMMENDED.md     LICENSE     .gitignore
AGENTS.md          docs/              skills/
```

`AGENTS.md` stays at the root as a four-line pointer, because agent tools look for it there automatically. The full rules moved to `docs/build/AGENTS.md`.

### Moves

| From | To |
| --- | --- |
| `AGENTS.md` | `docs/build/AGENTS.md` |
| `CONTEXT.md` | `docs/build/CONTEXT.md` |
| `SPRINTS.md` | `docs/build/SPRINTS.md` |
| `docs/VOICE_NOTE.md` | `docs/build/VOICE_NOTE.md` |
| `docs/voice-evidence.md` | `docs/build/voice-evidence.md` |
| `sprints/` | `docs/build/sprints/` |

Path references inside the moved files were updated. The sprint reports keep their original paths, because they are historical records of what was true at the time.

### New files

- `docs/install.md`. All nine install routes, written out in full. The root README now gives the common case in two steps and points here for the rest.
- `docs/social-preview.png`. 1280x640, 101 KB. Built from the `encode-your-expertise` tokens: the palette, Mona Sans for headlines, General Sans for body, Basically A Mono for labels, self-hosted WOFF2, all fonts licensed. Julie to upload it in repo settings.
- `AGENTS.md` at the root, four lines, pointing at `docs/build/AGENTS.md`.

### The root README

169 lines to 111. The before/after example moved up from the skill README, because it is the most persuasive thing in the repo and it was one click from the pitch. Install went from 125 lines across nine routes to two steps plus a six-row table. The anchor list of eight routes was dropped. Badges added. The preview image embedded.

### The skill

No rule, heading, hard stop or output slot changed. The eight-slot contract, the eight method steps and the three evidence labels are untouched. Version 0.1.3 to 0.1.4.

Changes are documentation only:

- `SKILL.md`: the "Grounding status" note rewritten in plain English. The internal rule identifiers, a dangling citation and the reference to an internal plan were removed. The hygiene rule rewritten to drop a statistic that had no traceable source.
- `references/CANONICAL_METHOD.md`: the Provenance line no longer names an internal harness, a model build or a third team. A stray glyph and an unexplained pattern name removed.
- `scripts/README.md`: the development protocol described in two sentences instead of a paragraph. "The validator" replaced with the actual bound. Eval count now says seven, matching `evals/evals.json`.
- `CHANGELOG.md`: the stale line about a provenance summary removed, since the summary is not in the README. A 0.1.4 entry added.
- `README.md`: the bracketed glossary and a redundant line removed. The "other collections" reference reworded. The claim about passing development checks made concrete and modest.

### `docs/build/voice-evidence.md`

Julie chose to strip it rather than delete it. The three verbatim application-letter quotes are gone, replaced with a description of the pattern. "Stored memory" is gone. The em dash conflict now records its resolution. The private sources are named as categories only.

### `RECOMMENDED.md`

The "Add an entry" block is removed. It was a template for Julie's own list but read as an invitation to contribute, which contradicts the decision of 25 November. Five smaller wording fixes from the voice review.

### `.gitignore`

`.DS_Store` and Python bytecode added. `.DS_Store` was previously untracked and not ignored, so any `git add -A` would have committed it before the repo went public.

## 3. Checks

- `python3 -I -m unittest discover -s skills/red-team-a-draft/tests`: 6 tests, all OK. Offline.
- Relative links across the whole repository: 37 checked, 0 dead.
- `docs/install.md` anchors: all 6 anchors used by the root README match a heading.
- Em dashes in the four reader-facing files: 0.
- Oxford commas: 0.
- Banned hype and filler words: 0.
- The licence line stands alone and byte-exact: `MIT licence. Free to use and change. If it helps you, help someone else.`
- Grep for the employer name, the internal development vocabulary and the contribution wording: no hits in the reader-facing files.

## 4. What could not be checked

- The preview image has not been uploaded to GitHub. It sits in the repository at `docs/social-preview.png` for Julie to set in repo settings.
- The badge URLs were not fetched. They are static shields.io badges.
- The README has not been viewed on github.com. It was checked as Markdown.
- The skill's behaviour was not re-tested against a live model. No live model calls were made.

## 5. Open items for Julie

1. **S18, the history scrub.** Two commits held machine paths, and a deleted contribution guide was fully recoverable from the history. Julie chose to squash all 15 commits into one clean commit, which needs a force-push to `origin/main`. Done in S18.
2. **`hello@juliezerlang.com`** is the author on the initial commit. It is a personal domain and it is visible on every commit view. Julie's call whether to leave it.
3. **The website link.** The old README said "Series website: link added when the site is live". That placeholder is gone. The link can go back when the site is live.
4. **The "About" field.** Suggested: `One skill for Copilot and Claude: red-team-a-draft. Reviews a draft and names the one thing to settle first.`
5. **The social preview image** needs uploading in repo settings.

## 6. Notes

- The root `README.md` now carries two dry lines: "It is built to find fault. Don't take it personally." and "who believes most meetings could be a skill". The voice note allows one per README. If Julie counts the pair as two, the first one can go.
- `docs/build/AGENTS.md` has a "Where things live" table, so a future agent session finds the layout in one read.
- The skill's own test caught a link I introduced. The skill requires every relative link to stay inside the skill folder, so the skill README points at "the main README at the top of this repository" in words rather than by link. The test is doing its job.
