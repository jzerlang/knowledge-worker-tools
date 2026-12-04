# Release history, method coverage and working choices (maintainers only)

Do not show this file to the expert. It is not needed in a conversation.

## Current status and history

This package is released at `skills/write-process-guide/` as v0.1.1, updated 2026-11-25. The first build was staged as v0.1.0 before release. The staged wording and earlier "not installed" wording were historical records, not the current state. The canonical package is the folder under `skills/`.

The design was reviewed before it was built, and the review settled which outside methods to adopt and which to write fresh. Owner decisions from 2026-11-22 were recorded at the time. The approved revision is dated 2026-11-25.

## Where the methods come from

Outside methods are used only where the design review marks them **ADOPT-REWRITTEN**. Each is used as an idea and written fresh. No outside text, layout, question bank, example or section list is copied. The 2026-11-25 owner amendments set the bounded language tree, expanded privacy exclusions, honest host states and four-question counting rule; they do not import a new outside method. The live package uses only the repository-native JSON eval contract. Scripted multi-turn material is plain Markdown research evidence outside the package; no external eval-folder schema is used in the live package.

| Rule in this package | Where it lives | Rests on |
|---|---|---|
| One question per message; no example answers | SKILL.md non-negotiable 1; steps 6 to 13 | owner; M05, M13 |
| Show a first draft early; four post-walkthrough questions maximum | SKILL.md ceiling and step 10; early-draft.md | M05; research §6.4; owner amendment 2026-11-25 |
| The ceiling counts core facts, decision, trouble, terminology and every other pre-draft follow-up | SKILL.md ceiling; early-draft.md; matching-the-expert.md; closing-check.md | owner amendment 2026-11-25 |
| The level check follows the first draft and sits outside the pre-draft ceiling | SKILL.md step 12; matching-the-expert.md; early-draft.md | owner; M21; amendment 2026-11-25 |
| One plain label, still to check, inline and listed at the end | SKILL.md non-negotiable 2; early-draft.md; guide-layout.md | owner; M01, M28; research §6.5 |
| Write only what the expert said | SKILL.md non-negotiable 2 | M02 |
| The task as done today; ideas kept apart | SKILL.md non-negotiable 3; early-draft.md; guide-layout.md | M03 |
| Volunteered improvement note, outside the steps, saved in the same document | SKILL.md output shape; guide-layout.md; saving.md | M03; owner amendment 2026-11-25 |
| Show, correct, then save; never claim a save | SKILL.md step 15; saving.md | owner; M04 |
| Successful, document-only, no-save, failed and collision states | saving.md; SKILL.md host portability | M04; owner amendment 2026-11-25 |
| Core facts to gather | SKILL.md steps 5 and 6 | M06 |
| One person's part when work passes between people | SKILL.md boundary section | M09; research §6.8 |
| The seven parts and conditional parts | SKILL.md output shape; guide-layout.md | owner; M10 |
| One action per user-facing guide step; checking and asking separated | guide-layout.md; closing-check.md | M11; owner amendment 2026-11-25 |
| Walk through the last real time, or use supplied notes | SKILL.md steps 2 and 3; matching-the-expert.md | M12 (repo method; unproven in text) |
| Ask how they decide at a choice | SKILL.md step 7 | M13 |
| Ask once about trouble; never invent it | SKILL.md step 8; guide-layout.md | M14 |
| One closing line suggesting a real try-out; no claim of testing | SKILL.md step 16 | owner; M15 |
| Your own check; do not show it to the expert | SKILL.md step 14; closing-check.md | M17 |
| Upkeep line only when someone is named; check again on change | SKILL.md output shape; guide-layout.md | owner answer to O2; M19; research §6.2 |
| About one screen; one task per guide | SKILL.md; guide-layout.md | M20 |
| Written for a capable person new to the task | SKILL.md; matching-the-expert.md | M21 |
| Roles by default; names only on request | SKILL.md non-negotiable 4 | owner answer to O1; M30; research §6.1 |
| Expanded confidential-data exclusions and value-free omission notes | SKILL.md privacy section; saving.md; closing-check.md | M30; owner amendment 2026-11-25 |
| Expert's words and result word; never introduce SOP | SKILL.md naming section; plain-words.md | owner; repo; M38; amendment 2026-11-25 |
| One language decision tree; explicit choices accepted without confirmation | SKILL.md; early-draft.md; closing-check.md; evals | owner amendment 2026-11-25; M35 remains HOLD for full support |
| Plain words and the avoid list | SKILL.md; plain-words.md | repo; the review's "must not contain" list |
| Chat first; host-neutral saving; no terminal or file edits | SKILL.md host portability; saving.md | owner; repo; M04 |

No rejected method is used. M35 remains **HOLD** for full language support. The owner-approved bounded language tree is the only language mode in this package; it makes no quality promise and is not evidence that full support works.

## Working choices on the open items

Every item the research left open has a recorded choice. All remain **untested with a real expert or live model**. Offline structural tests do not establish behavioural effectiveness.

| §6 item | Question | Working choice | Status |
|---|---|---|---|
| 1 | Names in the guide | Roles by default; names only when the expert asks. Never include credentials, personal contacts or confidential material. | Untested. |
| 2 | Upkeep line default | Show it only when the expert names someone; then one line, "Check it again when the tools, people or rules change." | Untested. |
| 3 | Language | English is the default. Follow an explicit choice without asking again. Clarify one unclear reply; default to English if it remains unclear. Stop if the expert refuses both English and another language. Make no quality promise. | The historical review recorded English-only on 2026-11-23. The owner's 2026-11-25 approval superseded that restriction for this bounded mode. M35 stays HOLD for full language support. |
| 4 | Question budget before the first draft | Four post-walkthrough follow-ups maximum. Core facts, decision, trouble and terminology all count, as does any other pre-draft follow-up. The level check happens after the first draft and is outside the ceiling. | Untested. A ceiling, not a target. |
| 5 | Exact wording of the missing-fact label | "still to check" — one plain phrase, inline and in the closing list, never a fill-in field. | Untested. |
| 6 | Host save behaviour | Show first; use the host's actual document store; claim a save only after successful tool evidence. Cover successful, document-only, no-save, failed and collision states. Never overwrite. | Untested per host. |
| 7 | "Walk me through the last time" in text | Keep it as the opening only when notes are absent. Accept pasted notes or a transcript without repeating the opening. The closing try-out suggestion is the backstop. | Untested. |
| 8 | Scope boundary for hand-offs | Write the expert's part when work passes between people; say the whole account of hand-offs is not covered. | Embedded; routing negatives included. |
| 9 | Staged carry-over | The original v0.1.0 wording, status, save and language claims were reconciled in v0.1.1. The historical scan results are kept as a record. | Historical record retained. |
| 10 | Release state | Released at `skills/write-process-guide/` as v0.1.1. | Current state. |
| 11 | Source licences | No clip states a licence and original pages were not checked. Ideas-only in fresh words is the mitigation, not rights clearance. | Unresolved; no clip text is carried. |

## What is not yet known

Whether the conversation works with real experts. No real expert or live model session has been run. Every behavioural kill criterion from the review still needs a synthetic or real session. Host save behaviour must be checked in each host through actual tool results. These points remain unknown, not settled.
