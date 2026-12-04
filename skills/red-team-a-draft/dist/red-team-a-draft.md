---
name: red-team-a-draft
description: "Use when a draft skill, plan, research note or decision needs a source-backed adversarial review of its load-bearing assumptions before anyone builds on it, including after its own gates pass, with a portable verdict that travels between agents; not for writing memory records, proposing memory cleanups, building or publishing the artefact, or reviewing another repo's skills."
license: "MIT"
compatibility: "Works in any tool that reads a SKILL.md file. The single-file build at dist/red-team-a-draft.md is self-contained and needs only a tool that can fetch a URL."
metadata:
  version: "0.1.5"
  updated: "2026-12-04"
---

> **Use when:** you need a source-backed adversarial review of a draft's load-bearing assumptions before anyone builds on it, with the verdict written to a self-contained file.
> **Not for:** writing memory records or proposing memory cleanups.
> **Not for:** building, installing, publishing or promoting the artefact, evaluating another repo's skills, or any live-system action.

> **Grounding status (read first).** The method and its eight-slot output contract are in the canonical method file, the canonical method section below. It was tested during development against two known failure modes: one where the two closing sections were left out, and one where labels supplied in the prompt were copied instead of re-derived. Both were fixed. This is **released skill v0.1.5**. It is portable and self-contained, with no router, config or memory-system write. It has not been run in real use, so do not claim it has. State what is verified and what is `unknown`, cite the source, and never infer from silence. the contract and hard stops section below is the working card for emitting and checking a verdict.

---

## Purpose and mission

Produce one self-contained Markdown red-team review of a draft artefact that attacks the artefact's load-bearing assumptions and is reproducible by another model from the same inputs. "Good" means the eight-slot contract is complete and in order, every finding is evidence-labelled and cites a concrete file:line, consumers are re-derived from the artefact rather than copied from a supplied format, and the single highest-priority item to settle before building is named. The agent is responsible for the review file only — not for fixing, building, promoting or acting on the artefact. [verified from artefact / method; `references/CANONICAL_METHOD.md:3,30-43`]

## Activation conditions

Use this skill when:

- A skill, plan, research note or decision is about to be built on and its assumptions need attacking first (method "When to use", `references/CANONICAL_METHOD.md:5-9`).
- A draft has passed its own gates but still feels unsafe to build on.
- The review must be portable between agents — the deliverable is a file, not a conversation.

Do **not** use it when:

- The job is to write candidate memory records or propose memory cleanups.
- The job is to build, install, publish or promote the artefact, or to evaluate another repo's skills.
- No artefact and no named gates are supplied — stop and ask rather than invent gates (see *Required inputs*).

## Required inputs

The caller supplies all four; this skill does not invent any of them. [verified from artefact; `references/CANONICAL_METHOD.md:11-15`]

**Input-validation order (R03 determinism fix).** Before reading the artefact, check that all four required inputs are present. If a named gate is missing, flag it and stop at that point rather than reading the artefact first. A single `SKILL.md` cannot force this ordering by itself; it is stated here so a fresh agent takes the same first step on the same missing input. [from the first determinism run, finding 1; record not shipped with this skill]

- **Artefact under review** — the actual draft (skill, plan, note or decision).
- **Actual evidence base** — primary source, repo rules and support files the artefact relies on. A static artefact review is not a live system; say so plainly.
- **Declared model pin, set by the caller** — the method does not choose a model. If no pin is declared, mark it `unknown` and proceed only with that gap stated in slot 7.
- **Named gates supplied explicitly** — the gates the artefact must eventually pass. A reviewer told only to "check against the source's quality gates" will invent or miss them; that is the known failure mode at `references/CANONICAL_METHOD.md:15`. Missing gates are a stop-and-ask condition, not a licence to improvise.
- **Caller/harness precondition (R9):** a fresh-context Critic pass — the artefact and the named gates only, not the builder's reasoning. This is supplied by the caller, not produced by this file (see *Critic discipline*).

## Non-negotiables

1. **The eight-slot contract is sacred.** Emit all eight headings, in the mandated order, never merged and never dropped. Both tail slots — `What is well-reasoned` and `What could not be assessed` — are required, not optional closers. A `PASS` emits all eight with "no violations found". Violations go in slot 4, the decision in slot 8. [verified from artefact; `references/CANONICAL_METHOD.md:30-43`; blocker `R11-CONTRACT`]
2. **Evidence discipline.** Label every claim `verified` (checked against a named local file or rule — state it is not a live system), `recommendation` (a proposed correction, test or priority) or `unknown` (not established; silence is exposure, not permission to infer). Every violation cites a concrete file:line and carries a method label. Never invent a fact. [method step 1, `:19`]
3. **Fresh context is a caller/harness precondition, not a promise of this file.** Review the artefact and the caller-supplied named gates only — never the builder's reasoning. The critique is read-only and single-pass: produce the review file, do not write to the artefact. [R9/R12]
4. **Default-deny irreversible actions in prose.** Declare the blast radius (the tools this review uses: local file reads and offline checks only) and default-deny irreversible actions. Never claim this skill unloads or withholds tools, or that a tool-list check is implemented by this package — those are operator/governance controls, not properties of a Markdown file. Keep the hard stops below verbatim. [R5]
5. **Do not soften or reframe.** Never soften a finding into a "pivot opportunity"; never describe a static review as an integration test. [method step 8, `:28`]
6. **Stay in draft scope.** No build, install, publish, router, config or memory write; no promotion to `skills/`. [method hard stops, `:75`]

### On "modules" (R1 — pre-build ruling)

If this skill or its sources mention a focused number of **"modules"**, the unit is a **distinct capability or scope** — never an output-contract section. The eight slots are one mandatory output shape, not eight capabilities to be trimmed to three. A section-cap reading would delete the required tail slots and re-enact the already-observed **F4** failure (both tail sections absent, 0 hits, in the RED S3 baseline); treat any "≤3 modules" advice as bounded to capability count only. `unknown`: the supplied evidence never defines what "module" meant in the source. [R1]

### Critic discipline (R9–R12)

This review is a **fresh-context Critic pass**, separated from the Builder:

- **Artefact + named gates only (R9).** The Critic sees the artefact and the gates supplied by the caller, not the builder's reasoning or self-justification. **Caller/harness precondition (R9 gate):** a single `SKILL.md` cannot unload tools, clear a session or guarantee a fresh context, and this skill does **not** claim it can. If the caller cannot guarantee separation, record that as a limitation in slot 7; do not present the review as independent. [verified from artefact; R9; two-pass rule]
- **False-positive lean with evidence (R10).** At a pre-build gate a miss costs more than a re-check, so lean toward raising violations — but every one still cites a concrete file:line, carries a method label and states a cheap test. False-positive bias never licenses inventing a fact. [method steps 1, 3, 5; R10]
- **Subordinate R11 to the contract (`R11-CONTRACT`).** R11's "PASS or a flat violation list" format is **not** a replacement output format: violations populate slot 4 `## Attacks`, the decision goes in slot 8 `## Bottom line`, and `PASS` still emits all eight slots with "no violations found". Neither tail slot is ever suppressed. Flat-violations-only output is a defect already visible in the specs, not a future risk. [named blocker `R11-CONTRACT`]
- **Read-only, single-pass (R12).** The Critic produces a file and makes no changes to the artefact. Parallel critic lanes and a Moderator that owns writes are a router/orchestrator, banned by the hard stops and deferred to a later plan. Never inside this skill. [verified from rule; R12, R14]

### Deterministic structural backing (R13)

An external, offline checker may back the negative rules structurally: verify that all eight headings are present and in order, and flag the two forbidden literal terms ("pivot opportunity", "integration test" applied to a static review). The justification is the contract being **"a required shape"** (`references/CANONICAL_METHOD.md:32`) — **not** the unverified negation-causation claim, which is `unknown` and must not be cited. A string check cannot detect semantic softening done without the forbidden words; claim no such detection. This skill does not author scripts: the checker and its offline-test instructions belong to the harness described at the package files in the skill folder and the package files in the skill folder; see the contract and hard stops section below. [R13]

### Blast radius, done-means and independent check (R5/R6/R8)

- **Blast radius (R5):** this review reads local files and runs offline checks only; it does not send, pay, leave its workspace, install, publish or push. Irreversible actions are default-denied in prose. This is a declaration the model follows, **not** a tool-unloading mechanism; no tool list lives in this package and no tool-list check is implemented by it. The "never allowed" controls and any non-engineer tool-list check are operator/governance controls. [R5]
- **Done-means (R6):** the caller pre-registers the "done means" line in the review request or handoff **before** execution; the review is checked against it, not against a moving goalpost. [method step 5 kill criterion, `:23`; R6]
- **Independent check (R6):** any independent done-check must be **pre-existing, external, offline and not authored by this skill**. File size or a hash attests existence only — label it as such. If no valid external checker exists, mark `unknown` rather than claiming one. This is distinct from the in-package structural tests above, which are backing, not the independent check. [verified from artefact; R6]
- **Hygiene (R8):** script inspection and permission-matching belong to the install/promotion checklist and to the package's own offline-script hygiene, never to a reviewer rule over third-party repos. Report what a source actually measured. If it counted advisory findings, say that, and say whether the source was peer reviewed. Do not upgrade a finding into "exploitable". [R8]

## Workflow — the eight method steps

Follow the promoted method in order (the canonical method section below, `references/CANONICAL_METHOD.md:17-28`):

1. **Evidence discipline.** Label every claim `verified` / `recommendation` / `unknown`; say plainly that this is a static artefact review, not a live system.
2. **List load-bearing assumptions.** Only assumptions whose failure would change the artefact's shape — wording-only changes do not qualify.
3. **Steelman, then attack.** State each assumption's strongest fair version first, then construct the cheapest concrete failure from the **actual files**. Attack the assumption, not the writing style. Never invent a fact; where a source is silent, treat the silence as a risk.
4. **Rank** by impact × likelihood × cheapness-to-test. `"Confirmed internally"` is a valid likelihood when the failure is already visible in the artefacts — label it as such; do not claim it describes unobserved behaviour.
5. **For each assumption give:** the cheapest test that would settle it, the **kill criterion** (the result proving it false) and the evidence needed.
6. **Add "WHAT A MAP / CONSULT / PLAN THAT IGNORES THIS WILL GET WRONG."** One row per downstream consumer, with a one-line correction each. **Re-derive every consumer from this artefact's own lines and decisions.** Treat any supplied section name, role, label or table shape as a placeholder: a supplied slot you cannot tie to this artefact is not a consumer and gets no row. Copying supplied labels verbatim is the observed F6 failure. [method step 6, `:24-26`]
7. **Add "What is well-reasoned"**, then **"What could not be assessed"**, then a **Bottom line** naming the single highest-priority item to settle before anyone builds. Both tail sections are required slots, not optional closers.
8. **Never soften a finding into a "pivot opportunity"; never describe a static review as an integration test.**

## Output — the eight-slot contract

Write one self-contained Markdown file. Emit these sections **in this order, all present** — this is the required shape, not a suggestion. This overrides any flat PASS-or-violations format (blocker `R11-CONTRACT`); violations go in slot 4, the decision in slot 8, and `PASS` emits all eight slots with "no violations found". Never merge or drop a slot. [verbatim from `references/CANONICAL_METHOD.md:30-43`]

1. `# <title>` — name the artefact under review.
2. `## Scope and evidence` — what you read, label discipline, named-gates status.
3. `## Load-bearing assumptions` — ranked by impact × likelihood × cheapness-to-test.
4. `## Attacks — cheapest concrete failure from the actual files` — one per assumption. *(R11 violations land here.)*
5. `## WHAT A MAP / CONSULT / PLAN THAT IGNORES THIS WILL GET WRONG` — downstream-consumer table, re-derived per step 6.
6. `## What is well-reasoned` — steel the artefact back. *(required slot)*
7. `## What could not be assessed` — what the supplied evidence cannot settle; keep `unknown` here. *(required slot)*
8. `## Bottom line` — the single highest-priority item to settle before anyone builds. *(R11 decision lands here.)*

Then a short handoff: files changed, checks run, what could not be verified, top attacks, decisions made. Distil the evidence; do not reproduce sources wholesale. Keep the verdict reproducible by another model from the same inputs. Work card: the contract and hard stops section below.

## Hard stops

> No skill generation, install, upload, publish, submit or push; no router or orchestrator; no memory read, write or delete; no network or MCP calls; no PDF; no evaluation of another repo's skills; no model switch without the caller's authorisation. [verbatim: `references/CANONICAL_METHOD.md:75`]

In addition, default-deny irreversible actions and declare the blast radius in prose (R5). These are declarations and a caller/governance precondition, not mechanisms this file implements: a single `SKILL.md` cannot unload tools, enforce a tool-list check, guarantee a fresh session or certify an install. Do not claim otherwise.

## Reference files

In this build the reference files are inlined below as sections. When the skill is installed as a folder, they are separate files and this section lists them.

---

<!-- INLINED: canonical method (references/CANONICAL_METHOD.md) -->

## canonical method


A reusable method for reviewing a draft skill, plan, research note or decision **before anyone builds on it**. This is an engine-level method: any harness or model can run it. Packaging — a slash command, a skill, an agent role — is a channel decision and is deliberately not part of this method.

### When to use

- Before a first iteration is authorised, to attack the artefact's load-bearing assumptions.
- When a draft has passed its own gates but still feels unsafe to build on.
- When the review must be portable between agents: the output is a file, not a conversation.

### Inputs

- The artefact under review and its actual evidence base (primary source, repo rules, support files).
- A declared model pin, set by the caller. The method does not choose a model.
- **The named gates the artefact must eventually pass, supplied explicitly.** A reviewer told to "check against the source skill's quality gates" without being given those gates will invent or miss them — the known failure mode of a reviewer given only a generic instruction to check quality.

### Method

1. **Evidence discipline.** Label every claim `verified` (checked against named local files or rules — say plainly that this is not a live system), `recommendation` (a proposed correction, test or priority) or `unknown` (not established; silence in the source is exposure, not permission to infer).
2. **List load-bearing assumptions.** Only assumptions whose failure would change the artefact's shape belong here. An assumption that would merely change wording does not.
3. **Steelman, then attack.** For each assumption, state its strongest fair version first. Then construct the cheapest concrete failure available from the *actual files*. Attack the assumption, not the writing style. Never invent a fact; where the source is silent, treat the silence as a risk.
4. **Rank** by impact × likelihood × cheapness-to-test. "Confirmed internally" is a valid likelihood when the failure is already visible in the artefacts — label it as such, and do not claim it describes unobserved behaviour.
5. **For each assumption give:** the cheapest test that would settle it, the **kill criterion** (what result proves the assumption false), and the evidence needed.
6. **Add "WHAT A MAP / CONSULT / PLAN THAT IGNORES THIS WILL GET WRONG."** One row per downstream consumer, with a one-line correction each — this is what makes the review actionable for workers running in parallel. Derive the consumer list from this artefact:
   - **Observable trigger — re-derive on any supplied shape.** When a template, prior review, instruction or format note supplies section names, roles, labels or a table shape (e.g. "same as last quarter", "same three roles A/B/C"), treat every supplied name and label as a placeholder. Re-derive each consumer from *this* artefact's own stakeholders and decisions, and add a one-line "why" naming the artefact line that makes them a consumer. A supplied slot you cannot tie to this artefact is not a consumer; it has no row.
   - **Then fill the table** with the re-derived consumers, each with the attack it must absorb and a one-line correction.
7. **Add "What is well-reasoned"** — steel the artefact back, so the review is not pure destruction — then **"What could not be assessed"**, and a **Bottom line** naming the single highest-priority item to settle before anyone builds. Both tail sections are required slots in the output contract below, not optional closers.
8. **Never soften a finding into a "pivot opportunity".** Never describe a static review as an integration test.

### Output contract

Write one self-contained Markdown file. Emit these sections **in this order, all present** — this is the required shape, not a suggestion:

1. `# <title>` — name the artefact under review.
2. `## Scope and evidence` — what you read, label discipline, named-gates status.
3. `## Load-bearing assumptions` — ranked by impact × likelihood × cheapness-to-test.
4. `## Attacks — cheapest concrete failure from the actual files` — one per assumption.
5. `## WHAT A MAP / CONSULT / PLAN THAT IGNORES THIS WILL GET WRONG` — the downstream-consumer table, re-derived per Method step 6.
6. `## What is well-reasoned` — steel the artefact back: what the draft gets right. *(required slot)*
7. `## What could not be assessed` — what the supplied evidence cannot settle; keep `unknown` here. *(required slot)*
8. `## Bottom line` — the single highest-priority item to settle before anyone builds.

Then a short handoff: files changed, checks run, what could not be verified, top attacks, decisions made. Distil the evidence; do not reproduce sources wholesale. Keep the verdict reproducible by another model from the same inputs.

#### Worked example (shape to copy, not content to reuse)

Take a different artefact: a draft proposing to change a deployment-approval policy. Its own lines read, in part:

```
1  DRAFT — Deployment-approval policy change (v2)
2  Proposal: remove the second sign-off for "low-risk" deploys; rationale: the two-person rule adds a day to every release.
3  Omitted: "low-risk" is undefined and unclassified; a cited support-ticket extract lists 9 rollbacks the second reviewer had flagged.
```

One re-derived consumer row — the slot names a supplied format happens to give are placeholders, not consumers of this artefact:

```
| Consumer (re-derived; why) | Attack it must absorb | One-line correction |
| --- | --- | --- |
| Release engineering — named by the draft's "remove the second sign-off" / "adds a day to every release" (line 2), so it would rewire the deploy pipeline | Treating "low-risk" as a self-evident category when the draft leaves it undefined and unclassified (line 3). | Keep the second sign-off until "low-risk" has a definition and a named classifier, and the 9 flagged rollbacks are explained. |
```

Why: the label names who actually acts on this artefact and cites the line that makes them a consumer; each "why" is a re-derivation, not a restatement of the supplied format. The same move yields security review (owns the missing classifier) and support ops (holds the rollback extract) from line 3.

One kill criterion:

```
Kill the claim that the second sign-off is pure overhead — the cited support-ticket extract lists 9 rollbacks the second reviewer had flagged (line 3). Already falsified in the supplied evidence, not by a future test.
```

Why: it names the exact result, cites the line, and states whether the claim is already falsified here or would be falsified by the proposed test — so another model can replay it from the same inputs.

### Hard stops

No skill generation, install, upload, publish, submit or push; no router or orchestrator; no memory read, write or delete; no network or MCP calls; no PDF; no evaluation of another repo's skills; no model switch without the caller's authorisation.

### Provenance

First run: an earlier red-team review of a draft plan (2026-11-18, seven ranked assumptions). The method is kept as a plain file so any model can read and apply it; promote it to a skill only if the same review is asked for again and the naming and eval rules can be met.

---

<!-- INLINED: contract and hard stops (references/CONTRACT_AND_HARD_STOPS.md) -->

## contract and hard stops


Derived from the canonical method section below, the canonical method bundled in this folder. Where this card and the canonical file appear to differ, the canonical file wins. The authoritative wording of the contract is at method lines 30–43 and the hard stops at line 75.

### The eight-slot output contract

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

#### Required tail slots — never optional

Slots 6 and 7 are explicitly "*(required slot)*" in the method (`CANONICAL_METHOD.md:39-40`); method step 7 calls them required slots, "not optional closers" (`CANONICAL_METHOD.md:27`). They were the two sections dropped in the observed **F4** failure in the RED S3 baseline (both absent, 0 hits). A review missing either tail slot is non-conforming regardless of how strong its attacks are. [verified from artefact]

### R11-CONTRACT resolution (named blocker)

An external "PASS or a flat list of violations" format — R11 in the supplied evidence — is **subordinate** to the eight-slot contract. It cannot replace it: on a compliant artefact a bare `PASS` would delete mandatory sections, and on a failing one a flat list has no slot for either tail section. The conflict is already visible in the specs, not a future risk. [named blocker `R11-CONTRACT`]

The resolution, stated explicitly:

- Violations populate **slot 4 `## Attacks`** — each with a concrete file:line, a method label and a cheap test.
- The decision goes in **slot 8 `## Bottom line`** — the single highest-priority item, not a bare `PASS`.
- A `PASS` verdict **emits all eight slots** with "no violations found"; it does not emit a one-line file.
- Neither tail slot is ever suppressed, on PASS or on FAIL.

### Hard stops

> No skill generation, install, upload, publish, submit or push; no router or orchestrator; no memory read, write or delete; no network or MCP calls; no PDF; no evaluation of another repo's skills; no model switch without the caller's authorisation. [verbatim: `CANONICAL_METHOD.md:75`]

These are prompt-level hard stops. They are **not** enforced by this package: a single Markdown file cannot unload tools, block a call or guarantee a fresh session. Declare the blast radius and default-deny irreversible actions in prose (R5), and treat "never allowed" permissions, tool-list checks and sandboxing as operator/governance controls owned outside the package. [verified from artefact; R5]

### Caller-supplied preconditions — not guaranteed by this file

The method's Inputs put three things in the caller's hands (`CANONICAL_METHOD.md:11-15`):

- **The artefact and its actual evidence base** — a static review, not a live system.
- **A declared model pin** — set by the caller; the method does not choose a model. Missing pin is `unknown`, not inferred.
- **Named gates, supplied explicitly** — missing gates are a stop-and-ask condition; the reviewer must not invent them.
- **Fresh-context Critic separation (R9)** — the Critic sees the artefact and named gates only, not the builder's reasoning. A caller/harness precondition backed by the two-pass discipline; state it as such and record a limitation in slot 7 if it cannot be guaranteed. [verified from artefact; R9]

### Two bounded readings to keep

- **"Modules" (R1):** a distinct capability or scope, never an output-contract section. The eight slots are one mandatory shape; a section-cap reading re-enacts F4. [verified from artefact; R1]
- **Deterministic backing (R13):** an external offline checker may verify structure — eight headings present and in order, and the two forbidden literal terms — justified by the contract being "a required shape" (`CANONICAL_METHOD.md:32`). It claims **no** detection of semantic softening and does **not** rely on the unverified negation-causation claim. The structural checks live in `tests/`; no checker script is authored in this package. [verified from artefact; R13]
- **Independent check (R6):** pre-register "done means" before execution; any independent check must be external, offline and pre-existing. File size or hash attests existence only — label it as such; if none exists, mark `unknown`. The in-package structural tests are backing, not the independent check. [R6]

---

<!-- INLINED: readme (references/README.md) -->

## readme


`references/` holds knowledge the agent reads **on demand**, not instructions it follows unconditionally. the skill instructions above stays short and links here for detail. This folder contains only the canonical method and a working card derived from it; it does not add a second source of truth or a second output contract.

### When to load each file

| File | Load it when | What it gives you |
| --- | --- | --- |
| the canonical method section below | First, whenever a review is about to run — and any time a method step, the worked example or the contract wording is in question. | The full promoted method: inputs, eight method steps, eight-slot output contract, hard stops, worked example, provenance. This is the canonical file; the working card derives from it. |
| the contract and hard stops section below | When emitting the verdict, checking one for completeness, or resolving a format conflict (e.g. a flat PASS-or-violations template). | The eight slots in order, both required tail slots, the `R11-CONTRACT` resolution, the hard stops verbatim, and the caller-precondition / blast-radius / structural-backing notes. |

### What belongs here

- Stable, reusable knowledge the agent reads when a task needs it: the canonical method and a derived working card.
- Label discipline used in the method (`verified` / `recommendation` / `unknown`), not silently merged into prose.

### What does not belong here

- Executable code — that is `scripts/`.
- Tests or eval cases — those are `tests/` and `evals/`.
- Ad-hoc session notes, gate verdicts or research corpus material — those are not shipped with this skill.
- A second copy of the contract that could drift: the contract and hard stops section below is a card derived from the canonical method section below, not an independent authority.
