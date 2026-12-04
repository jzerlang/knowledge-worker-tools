# Sprint S20 report: add map-process-flow and write-process-guide

Nothing was made public. The repo is still private and Julie makes that call.

## 1. What was added

Two skills from Julie's private collection, released here for the first time:

- `map-process-flow`. Shows how work passes between people across roles or teams.
- `write-process-guide`. Turns one task the expert knows well into a short guide a capable newcomer could follow.

The repo now holds three skills: `red-team-a-draft`, `map-process-flow` and `write-process-guide`.

## 2. What was left out, and why

Julie reviewed all seven skills in the collection and chose two.

| Skill | Decision | Reason |
| --- | --- | --- |
| `map-process-flow` | in | Process work a team lead would recognise as their own job. |
| `write-process-guide` | in | Same. It is the other half of the pair. |
| `assess-automation-potential` | out | The design gate cleared a staged build only and promotion was not authorised. The skill's own record says so. |
| `prepare-memory-logs` | out | Describes a personal memory system and cites research paths. |
| `propose-memory-cleanup` | out | Same. It also names the memory system it targets. |
| `danish-native-localisation` | out | Depends on an MCP tool or an SDK script. Not a general knowledge-worker skill. |
| `red-team-a-draft` | already in | Released in S2. |

## 3. The scrubbing

Both skills were copied from the collection and then scrubbed. The substance of each skill was not changed.

What was removed:

- References to research and review files outside the package. The paths sat in the provenance record, in the README and in the test files.
- Internal names for the review process: the gate file names, the folder names under `research/`, the team and board folder names, and the session role names.
- A mention of an external validator script that is not in this repository.

What was kept:

- The rule-to-review-row map, the working choices and the open items. They are the record of why the skill behaves as it does.
- The dates, the version, the licence and the licence year.
- Every honest statement about what has not been tested.

The test files were changed with the prose, because several of them asserted on the internal paths. Where a test checked that a citation was unambiguous, it now checks the opposite: that the package names no file outside itself.

`map-process-flow`: 36 tests pass. `write-process-guide`: 35 tests pass, 4 skipped. The skipped tests read scripted multi-turn review material that lives outside the package. They were skipped in the collection too when that material was absent.

## 4. The one-link route, for all three skills

S19 built the single-file build for `red-team-a-draft`. S20 generalises it.

The build script moved from `skills/red-team-a-draft/scripts/build_single_file.py` to `skills/tools/build_single_file.py`, because it now builds every skill in the repository. It reads each skill's `SKILL.md` and every file in its `references/` folder, inlines them as sections, and rewrites the links that pointed at them.

The result for each skill:

- one self-contained file at `skills/<name>/dist/<name>.md`
- no link to a local file, because there is no local file to link to
- no file path in the text, because a reader who fetched the file cannot open anything else

The last point needed the build script to strip path mentions from the inlined reference files as well as from `SKILL.md`. It now does.

A second gap was found and closed. The script rewrote links to known package files, but a link to any other local file inside an inlined reference file survived the build, and would have been dead for a reader who fetched one URL. The script now rewrites every remaining link that has no web address and does not point inside the document. It was tested by planting such a link in a scratch copy: the build dropped it.

Nothing about the skills' behaviour changed. No rule, heading, hard stop or output slot was touched.

## 5. The social preview image

Reworked to be general, so more skills can be added without redrawing it. It no longer names a skill.

It carries:

- the repository name, `knowledge-worker-tools`, set in Mona Sans at a heavy weight
- the line "Skills for the work you already do. Free to use and change."
- Julie's bolt mark, small in rust beside the word "Open source" and large in outline on the dark panel
- the licence, the platform and the author along the bottom

It uses the same palette and the same self-hosted fonts as the encode-your-expertise site. 1280x640, 49 KB.

## 6. The About field

GitHub sets the About field in repo settings, so it is not a file. The text is recorded in the ledger for Julie to paste:

- Description: `Open-source skills for the work you already do. Three for Microsoft 365 Copilot and Claude: check a draft, map a process, write a guide.`
- Topic: `agent-skills`
- Website: empty until the series site is live.

## 7. Checks

- `python3 -I -m unittest discover -s skills/map-process-flow/tests`: 36 tests, all OK.
- `python3 -I -m unittest discover -s skills/write-process-guide/tests`: 35 tests, all OK, 4 skipped.
- `python3 -I -m unittest discover -s skills/red-team-a-draft/tests`: 6 tests, all OK.
- `python3 -I -m unittest discover -s skills/tools -t .`: 32 tests, all OK. The shared build test.
- `python3 skills/tools/build_single_file.py`: three skills built, all up to date.
- The drift check was tested: changing a reference file in a scratch copy makes the shared test fail with a message telling the reader to rebuild and commit.
- The three builds contain no local link and no file path.
- Relative links across the whole repository: 109 checked, none dead.
- The six anchors the root README uses still resolve against `docs/install.md`.
- Em dashes in the reader-facing files: 0.
- Oxford commas: 0.
- The licence line stands alone and byte-exact.

## 8. What could not be checked

- Neither new skill has been run against a live model. Their own READMEs say so, and this sprint adds no record of one.
- The one-link route was not tested with a live model for the two new skills.
- The raw URLs return 404 until the repo is public.

## 9. Notes

- Two em dashes in the two skill README titles were replaced with a colon and a comma, so the no-em-dash rule holds across the reader-facing files.
- `map-process-flow` and `write-process-guide` reference each other in their scope notes. That is deliberate: one draws the hand-offs between people, the other writes one person's part of the work.
- The `dist/` folder is committed, not built on the fly, so the raw URL always serves a file that exists.
