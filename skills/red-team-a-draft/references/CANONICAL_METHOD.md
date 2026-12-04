# Red-team review method (channel-agnostic)

A reusable method for reviewing a draft skill, plan, research note or decision **before anyone builds on it**. This is an engine-level method: any harness or model can run it. Packaging — a slash command, a skill, an agent role — is a channel decision and is deliberately not part of this method.

## When to use

- Before a first iteration is authorised, to attack the artefact's load-bearing assumptions.
- When a draft has passed its own gates but still feels unsafe to build on.
- When the review must be portable between agents: the output is a file, not a conversation.

## Inputs

- The artefact under review and its actual evidence base (primary source, repo rules, support files).
- A declared model pin, set by the caller. The method does not choose a model.
- **The named gates the artefact must eventually pass, supplied explicitly.** A reviewer told to "check against the source skill's quality gates" without being given those gates will invent or miss them — the known failure mode of a reviewer given only a generic instruction to check quality.

## Method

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

## Output contract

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

### Worked example (shape to copy, not content to reuse)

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

## Hard stops

No skill generation, install, upload, publish, submit or push; no router or orchestrator; no memory read, write or delete; no network or MCP calls; no PDF; no evaluation of another repo's skills; no model switch without the caller's authorisation.

## Provenance

First run: an earlier red-team review of a draft plan (2026-11-18, seven ranked assumptions). The method is kept as a plain file so any model can read and apply it; promote it to a skill only if the same review is asked for again and the naming and eval rules can be met.
