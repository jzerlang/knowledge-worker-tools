# Provenance, release history and remaining unknowns (maintainers only)

Never needed in a conversation, and never shown to the team lead.

## Release status

This package is released at `skills/map-process-flow/`, version 0.1.1, updated 2026-11-25.

The design was reviewed before it was built, and the review recorded nine criteria the package had to meet. All nine were cleared, so the review passed. The first build was promoted after that review.

The 0.1.1 revision follows the owner's "all approved" decision on 2026-11-25. It keeps the original scope: today's hand-offs only, a plain chat table, roles by default, and no Office or diagram dependency.

## Where each rule comes from

Every rule in this package was either written for it or taken as an idea from an earlier review and written fresh here. No outside text, layout, question bank, example or table is copied. "Owner" rules come from recorded owner decisions and approved revisions. "Repo" rules come from the guidance that governs this repository.

| Rule in this package | Where it lives | Rests on |
|---|---|---|
| One question per message; no example answers | SKILL.md non-negotiable 1; conversation steps 4 to 6 | owner; review item 1; M05 |
| Supplied notes first; no repeated question | SKILL.md step 2; matching-the-expert.md; early-map.md | 2026-11-25 approved amendment; owner constraint against re-asking supplied material |
| Show the whole map early; at most six follow-ups before it | SKILL.md step 5; early-map.md | review item 9; M04, M28; ceiling remains untested with real leads |
| One row per hand-off; repeated roles; one row per fork recipient | SKILL.md "What the map looks like"; handoff-map.md; closing-check.md | 2026-11-25 approved amendment; review item 3's plain table, corrected |
| Unknown sender in role cell; unknown receiver in receiver cell | SKILL.md "What the map looks like"; handoff-map.md; closing-check.md | 2026-11-25 approved amendment |
| One-to-one inline mark and end-list question | SKILL.md step 5; handoff-map.md; early-map.md; closing-check.md | 2026-11-25 approved amendment; review item 9's single gap label |
| Write only what the lead said; preserve supplied operational terms | SKILL.md non-negotiable 2; handoff-map.md; plain-words.md | M02; 2026-11-25 approved amendment |
| How work passes today; ideas kept apart | SKILL.md non-negotiable 3; "When they volunteer a change" | M03, P23; review item 5 |
| Privacy exclusions and value-free omission notice | SKILL.md non-negotiable 4; saving.md; closing-check.md | owner; review item 3; 2026-11-25 shared correction |
| Show, correct, then save; four honest save states | SKILL.md step 8; saving.md | owner; review item 2; 2026-11-25 shared correction |
| No overwrite on a document-title collision | saving.md; closing-check.md | 2026-11-25 approved amendment |
| One closing line suggesting a check with the doers; no check claimed | SKILL.md step 9; closing-check.md | P24, M15; review item 8 |
| Start from the last real walk-through only when needed | SKILL.md step 2; matching-the-expert.md | P26, M12; still unproven in text |
| Three layers kept as a design split, never taught to the lead | SKILL.md "When the work stays with one person" | P22; review item 1 ADOPT-REWRITTEN |
| Today's hand-offs only; no improvement or future-state half | SKILL.md non-negotiable 3; handoff-map.md | P23, M25; review item 5 |
| Roles by default; names only on request | SKILL.md non-negotiable 4; handoff-map.md | review item 3; owner answer to O1 |
| Chat first; one plain document; text-copy fallback | SKILL.md step 8; saving.md | review item 2, output option (b); review A8 |
| The seam: one-person steps stay with the guide skill | SKILL.md one-person and steps branches | review item 6 |
| English default; bounded follow-the-lead choice; no quality promise | SKILL.md non-negotiable 6 and step 1; early-map.md; closing-check.md | review O3 history; owner-authorised 2026-11-25 amendment |
| Plain words and the avoid list | SKILL.md; plain-words.md | repo; original review's banned-word condition |
| Chat-first host portability; no terminal or file-edit request | SKILL.md "Where this runs"; saving.md | owner; repo; 2026-11-25 shared correction |
| Routing negatives for task lists, one-person guides, AI instructions, improvement planning and automation assessment | SKILL.md description; evals/evals.json | 2026-11-25 approved suite architecture |

No rejected method is used. In particular this package has no improvement map, improvement roadmap, business case, names-and-contacts grid, spreadsheet or drawing dependency, definitions for the lead, multi-session sprint, recording or watching, and no claim that the map was checked. Full language support remains out of scope; only the owner-authorised bounded language choice is implemented.

## Historical language decision and its amendment

The original review recorded the language decision on 2026-11-23: English only, with full language support held back. It also noted that a skill could carry on in another language, but that was not then an owner decision.

On 2026-11-25 the owner authorised the existing bounded follow-the-lead mode. English remains the default. An explicit language choice is followed without a redundant confirmation question. A non-English message without a choice gets one bounded question; a no or unclear answer gets one question about English; refusal of both stops the map. The skill makes no language-quality promise. Full language support remains out of scope and untested.

## Working choices and their status

| Item | Working choice | Status |
|---|---|---|
| O1: names | Roles by default; names only if the lead asks. Private material is always omitted. | Owner-settled; no real lead try-out. |
| O2: upkeep line | Not included. No owner or date is invented. | Out of scope unless reopened. |
| O3: language | English default with bounded follow-the-lead choice and no quality promise. | Owner-authorised 2026-11-25; full support remains out of scope. |
| Question budget | At most six follow-up questions after the walk-through or supplied notes, one per message, then show the map. | Working ceiling; untested with real leads. |
| Gap label | "still to check" — one plain phrase, inline and in the end list, with exact question correspondence. | Working wording; untested with real leads. |
| Host save behaviour | Four evidence-based states: saved, document only, no save, failed save. No overwrite. | Must be checked on each call; no host guarantee. |
| Opening | Use supplied notes first; ask about the last real time only when a story is needed. | The value of the last-time opening is untested with real leads. |
| Scope boundary | Draw only hand-offs, never one person's steps. Keep separate chains separate. | Embedded in the skill and negative evals. |

## Evaluation and verification

The package carries only repository-native routing and first-turn cases in `evals/evals.json`. Scripted multi-turn scenarios are research material outside the portable package. Offline tests use structural phrase checks for most contracts and relational parsing for the worked example's row placement and gap-question correspondence. They do not establish live model behaviour.

No live model behaviour was tested for this revision. No real team lead session has been run. The same-model behavioural comparison and owner review remain integration work. Host save behaviour remains unknown until a real document tool is used. Reading ease has no named offline measurement and remains unknown.

The original review recorded a full clip re-read and a no-copy scan with zero eight-word overlap runs. This revision introduces no outside source or copied example, but does not claim a new live or external-source test.
