# References index

`references/` holds knowledge the agent reads **on demand**, not instructions it follows unconditionally. [SKILL.md](../SKILL.md) stays short and links here for detail. This folder contains only the canonical method and a working card derived from it; it does not add a second source of truth or a second output contract.

## When to load each file

| File | Load it when | What it gives you |
| --- | --- | --- |
| [CANONICAL_METHOD.md](CANONICAL_METHOD.md) | First, whenever a review is about to run — and any time a method step, the worked example or the contract wording is in question. | The full promoted method: inputs, eight method steps, eight-slot output contract, hard stops, worked example, provenance. This is the canonical file; the working card derives from it. |
| [CONTRACT_AND_HARD_STOPS.md](CONTRACT_AND_HARD_STOPS.md) | When emitting the verdict, checking one for completeness, or resolving a format conflict (e.g. a flat PASS-or-violations template). | The eight slots in order, both required tail slots, the `R11-CONTRACT` resolution, the hard stops verbatim, and the caller-precondition / blast-radius / structural-backing notes. |

## What belongs here

- Stable, reusable knowledge the agent reads when a task needs it: the canonical method and a derived working card.
- Label discipline used in the method (`verified` / `recommendation` / `unknown`), not silently merged into prose.

## What does not belong here

- Executable code — that is `scripts/`.
- Tests or eval cases — those are `tests/` and `evals/`.
- Ad-hoc session notes, gate verdicts or research corpus material — those are not shipped with this skill.
- A second copy of the contract that could drift: [CONTRACT_AND_HARD_STOPS.md](CONTRACT_AND_HARD_STOPS.md) is a card derived from [CANONICAL_METHOD.md](CANONICAL_METHOD.md), not an independent authority.
