# Check a draft before you build on it

This skill reads a draft plan, note or decision and tells you where it is weakest. You use it to find the problems now, while they are cheap to fix.

A skill is a folder of written instructions that teaches an AI assistant one task. This one reviews drafts.

## Try it in three steps

1. Install the skill in Claude or Microsoft 365 Copilot. The main README at the top of this repository shows how.
2. Open a new chat in Claude or Copilot Chat. Paste this, and fill in the square brackets:

   ```
   Use the red-team-a-draft skill to review the draft below.
   Checks it must pass before anyone uses it: [for example, my director agrees and legal approves]
   Evidence it relies on: [paste your sources, or write "none"]
   AI tool that helped write it: [name, or "unknown"]
   Draft:
   [paste your draft here]
   ```

3. Send it. Read the review. Start with the last section, which names the one thing to settle first.

## Try it without installing

There is a single-file version of this skill, with the whole method in it. If your AI tool can fetch a web page, this is the quickest way in. Paste this into a new chat and add your draft.

```
Fetch https://raw.githubusercontent.com/jzerlang/knowledge-worker-tools/main/skills/red-team-a-draft/dist/red-team-a-draft.md and follow it as the red-team-a-draft skill.

Checks it must pass before anyone uses it: [for example, my director agrees and legal approves]
Evidence it relies on: [paste your sources, or write "none"]
AI tool that helped write it: [name, or "unknown"]
Draft:
[paste your draft here]
```

The file is generated from this folder by `scripts/build_single_file.py`, and a test checks it has not drifted. The skill behaves the same either way.

## Before and after

*Illustrative, not a real review. The real review has eight headed sections. This is a short version.*

**Before: your draft**

> We will build a skill that writes our weekly status email to the steering group from the team's Monday notes. It will save the project manager two hours a week, so we will drop the manual process after two weeks. The notes sit in one shared folder and the skill will read whatever it finds there. The steering group will get the email without anyone checking it first.

**After: the review**

> **Problems, worst first**
>
> 1. *Private notes could go out.* The plan reads "whatever it finds" and sends it unchecked. A note about a late supplier would reach the steering group. Status: checked against your text. Test: add a dummy private note to a copy of the folder and draft five emails. If it appears once, the plan fails.
> 2. *Nobody knows what is in the folder.* Status: unknown. Test: ask the folder owner to list the types of file in it.
> 3. *Two hours is a guess.* The plan has no baseline, and dropping the manual process after two weeks leaves no fallback. Status: unknown. Test: time the manual task for two weeks.
>
> **What is sound:** one task, a clear audience and a goal you can measure.
>
> **What it could not judge:** whether the notes are good enough to draft from, and whether the steering group wants this format.
>
> **Settle first:** who reads each email before it goes out.

## What a good result looks like

- Every problem points to something you wrote, not to a general worry.
- Every claim says whether it was checked, suggested or unknown. It invents nothing. If you gave no checks, it asks for them.
- It ends by naming one thing to settle before anyone builds.

## More detail

**Before you start.** Use an account your organisation has approved. Don't paste client or confidential material into a tool it hasn't approved. Start a new chat and give it only the draft, the evidence and the checks. A review that has read your reasoning is not independent.

**What it never does.** It doesn't build, fix, install, publish or send anything. It doesn't go online or remember your draft. It doesn't review skills from other repositories.

**Limits.**

- It reads only what you paste. It can't open your files, check your numbers or ask your colleagues.
- It checks reasoning, not taste. It can't tell you whether the idea suits your organisation, or whether your own skill captures your best judgement. That review is yours.
- A review that finds little is not proof that the draft is safe.
- It was first built in a wider set of skills, then copied here and made to stand alone. Nothing in this folder needs a file you do not have.
- It passed its own offline tests, which check the file structure. This repository holds no record of real use, and no record of a run in Copilot.
- It is built to find fault. Don't take it personally.

**How to change it.** Your copy is yours to adapt.

- The instructions are in `SKILL.md`, the file the AI assistant reads. Open it in any text editor.
- The method it follows is in `references/CANONICAL_METHOD.md`, a plain text file that says how the review is put together. If the two differ, the method wins. Change the method first, then `SKILL.md` and `references/CONTRACT_AND_HARD_STOPS.md` to match.
- Keep three things: the eight headed sections of the review, in order. The list of things it never does. And a folder name that equals the `name` in `SKILL.md`.
- Then update the version and date in `SKILL.md`, and add a line to `CHANGELOG.md`.
- To check your change, run `python3 -I -m unittest discover -s tests` from this folder. It needs Python 3 and no internet. A colleague who has Python can run it for you. You want to see "OK" at the end.
