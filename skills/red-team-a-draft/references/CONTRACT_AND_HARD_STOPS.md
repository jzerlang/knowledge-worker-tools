# Output contract and hard stops — working card

Derived from [CANONICAL_METHOD.md](CANONICAL_METHOD.md), the canonical method bundled in this folder. Where this card and the canonical file appear to differ, the canonical file wins. The authoritative wording of the contract is at method lines 30–43 and the hard stops at line 75.

## The eight-slot output contract

Write one self-contained Markdown file. Emit these sections **in this order, all present** — this is the required shape, not a suggestion. Never merge or drop a slot.

1. `# <title>` — name the artefact under review.
2. `## Scope and evidence` — what you read, label discipline, named-gates status.
3. `## Load-bearing assumptions` — ranked by impact × likelihood × cheapness-to-test.
4. `## Attacks — cheapest concrete failure from the actual files` — one per assumption. *(R11 violations land here.)*
5. `## WHAT A MAP / CONSULT / PLAN THAT IGNORES THIS WILL GET WRONG` — the downstream-consumer table, re-derived per Method step 6; one row per consumer with a one-line correction.
6. `## What is well-reasoned` — steel the artefact back: what the draft gets right. *(required slot)*
7. `## What could not be assessed` — what the supplied evidence cannot settle; keep `unknown` here. *(required slot)*
8. `## Bottom line` — the single highest-priority item to settle before anyone builds. *(R11 decision lands here.)*

Then a short handoff: files changed, checks run, what could not be verified, top attacks, decisions made. Distil the evidence; do not reproduce sources wholesale. Keep the verdict reproducible by another model from the same inputs.

### Required tail slots — never optional

Slots 6 and 7 are explicitly "*(required slot)*" in the method (`CANONICAL_METHOD.md:39-40`); method step 7 calls them required slots, "not optional closers" (`CANONICAL_METHOD.md:27`). They were the two sections dropped in the observed **F4** failure in the RED S3 baseline (both absent, 0 hits). A review missing either tail slot is non-conforming regardless of how strong its attacks are. [verified from artefact]

## R11-CONTRACT resolution (named blocker)

An external "PASS or a flat list of violations" format — R11 in the supplied evidence — is **subordinate** to the eight-slot contract. It cannot replace it: on a compliant artefact a bare `PASS` would delete mandatory sections, and on a failing one a flat list has no slot for either tail section. The conflict is already visible in the specs, not a future risk. [named blocker `R11-CONTRACT`]

The resolution, stated explicitly:

- Violations populate **slot 4 `## Attacks`** — each with a concrete file:line, a method label and a cheap test.
- The decision goes in **slot 8 `## Bottom line`** — the single highest-priority item, not a bare `PASS`.
- A `PASS` verdict **emits all eight slots** with "no violations found"; it does not emit a one-line file.
- Neither tail slot is ever suppressed, on PASS or on FAIL.

## Hard stops

> No skill generation, install, upload, publish, submit or push; no router or orchestrator; no memory read, write or delete; no network or MCP calls; no PDF; no evaluation of another repo's skills; no model switch without the caller's authorisation. [verbatim: `CANONICAL_METHOD.md:75`]

These are prompt-level hard stops. They are **not** enforced by this package: a single Markdown file cannot unload tools, block a call or guarantee a fresh session. Declare the blast radius and default-deny irreversible actions in prose (R5), and treat "never allowed" permissions, tool-list checks and sandboxing as operator/governance controls owned outside the package. [verified from artefact; R5]

## Caller-supplied preconditions — not guaranteed by this file

The method's Inputs put three things in the caller's hands (`CANONICAL_METHOD.md:11-15`):

- **The artefact and its actual evidence base** — a static review, not a live system.
- **A declared model pin** — set by the caller; the method does not choose a model. Missing pin is `unknown`, not inferred.
- **Named gates, supplied explicitly** — missing gates are a stop-and-ask condition; the reviewer must not invent them.
- **Fresh-context Critic separation (R9)** — the Critic sees the artefact and named gates only, not the builder's reasoning. A caller/harness precondition backed by the two-pass discipline; state it as such and record a limitation in slot 7 if it cannot be guaranteed. [verified from artefact; R9]

## Two bounded readings to keep

- **"Modules" (R1):** a distinct capability or scope, never an output-contract section. The eight slots are one mandatory shape; a section-cap reading re-enacts F4. [verified from artefact; R1]
- **Deterministic backing (R13):** an external offline checker may verify structure — eight headings present and in order, and the two forbidden literal terms — justified by the contract being "a required shape" (`CANONICAL_METHOD.md:32`). It claims **no** detection of semantic softening and does **not** rely on the unverified negation-causation claim. The structural checks live in `tests/`; no checker script is authored in this package. [verified from artefact; R13]
- **Independent check (R6):** pre-register "done means" before execution; any independent check must be external, offline and pre-existing. File size or hash attests existence only — label it as such; if none exists, mark `unknown`. The in-package structural tests are backing, not the independent check. [R6]
