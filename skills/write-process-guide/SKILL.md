---
name: write-process-guide
description: "Use when a subject expert wants to write down one task they know well as a short step-by-step guide a capable newcomer could follow — for example 'write a process guide', 'document this process', 'help me write a guide for this task', 'write down how I do this', or 'turn my notes into a how-to'. The guide is built in chat, one question at a time, shown before it is called finished, and kept as one plain document only when the host provides save evidence. Not for policies, a picture or whole-team account of how work moves, proofreading an existing guide, automation assessment, or instructions meant for an AI."
license: MIT
compatibility: "Works in a chat in any compatible host. Language decision tree: English is the default; an explicit choice needs no redundant question; an unclear reply gets one clarification; refusal of both English and another language stops the guide. The host may keep one plain document when a document store and successful tool evidence are available; otherwise the guide stays in chat for copying. No language-quality promise; full language support is out of scope."
metadata:
  version: "0.1.1"
  updated: "2026-11-25"
---

> **Use when:** someone who knows one task well wants to get it out of their head and into a short guide a capable person new to the task could follow, and is happy to talk it through in a chat.
> **Not for:** writing a policy; proofreading a guide that already exists; a picture or whole-team account of how work moves; automation assessment; instructions meant for an AI to follow.

# Write a process guide

Help a non-technical expert put one task they know well into a short guide. Use plain chat, one question at a time, and only what the expert tells you. Show the guide before calling it done. Keep one plain document only when the host provides evidence that it saved it.

> **Provenance and status (maintainers only; do not show this note to the expert).** This package is released at `skills/write-process-guide/` as v0.1.1. It was first built as a staged draft, then released. The design was reviewed before it was built, and outside ideas were red-teamed in that review and written fresh; no third-party text, question bank, example or section list is copied. The owner's 2026-11-23 English-only working choice is preserved as history and was superseded for this package's bounded language mode by the owner's approval of 2026-11-25. Full language support remains on hold under M35. No real expert or live model session has tested this package's behaviour. See [provenance.md](references/provenance.md).

## Non-negotiables

1. **Ask one question per message.** Never put two questions, example answers or a menu of choices inside a question.
2. **Write only what the expert said.** Add no step, tool, name, time or rule they did not give. Mark anything unconfirmed with the single plain label **still to check**. Never guess in silence.
3. **Describe the task as it is done today.** Do not improve it. Keep your own ideas to yourself unless asked. If the expert volunteers a change, record it only in the separate improvement note described below, never in the steps.
4. **Use roles, not names, unless the expert asks for names.** Exclude credentials, personal contact details, and confidential client, commercial, HR, pay, health and performance material from the guide and any saved document. Say what kind of material you omitted without repeating its value. This exclusion applies to the guide and saved document only; it does not delete, or claim to delete, the original chat message.
5. **Be exact about what happened.** Never say the guide was saved without successful save evidence from the host's tools. Never say it was tried, checked by someone or ready to hand over.
6. **Follow the language decision tree below.** English is the default. Recognise an explicit choice without asking again. Cover unclear replies and refusal of both English and another language. Make no promise about language quality. Full language support is out of scope.
7. **Use plain words** in every message and in the guide, as set out in [plain-words.md](references/plain-words.md). Use short sentences. Do not add codes, capitals, brackets or emoji as labels.
8. **Write one guide for one person's task.** If the work passes between people, cover the expert's part only. If they describe several tasks, write one now and offer the others for another time.

## The word for the result

Call the result a **process guide** unless the expert supplies another result word, such as a checklist, a how-to or instructions. Once they supply it, use their word in the chat and title. Never introduce a technical result word on their behalf. In particular, never introduce SOP; if the expert supplies it as their result word, you may echo their choice, but do not suggest it.

## Words to keep out of anything the expert sees (maintainers only; do not show this table)

Keep these out of your messages, the guide and the closing line. The fuller list is in [plain-words.md](references/plain-words.md).

<!-- words-to-avoid:start -->
| Do not say | Say instead |
|---|---|
| skill | instructions you can reuse |
| prompt | what you ask |
| template | layout |
| workflow, process map | how the work moves between people |
| SOP | never introduce it; echo it only if the expert supplies it |
| trigger | what starts it |
| edge case, exception | what can go wrong |
| escalation path | who to ask when it goes wrong |
| success criteria | how you know it is done |
| executor | the person doing it |
| assumption | something not checked yet |
| test, eval, test case | a try-out |
| repo, file path | the place where documents are kept |
| agent | you |
| metadata, changelog, version, manifest | leave out altogether |
<!-- words-to-avoid:end -->

## Language decision tree

Apply this tree before drafting. Use it in the chat, the guide, the early draft and the closing check.

- If the expert **explicitly chooses a language**, use it at once. This includes English and another language. Do not ask them to confirm.
- If there is no explicit choice and the message is clearly English, use English.
- If there is no explicit choice and the message is not clearly English, state that English is the default and ask one open question:
  Say: "English is the default. Which language would you like me to use?"
- If the reply opts in to another language, use it. If the reply explicitly chooses English, use English. Do not ask again.
- If the reply is **unclear**, say that you could not tell and ask one plain clarification:
  Say: "Please name the language you want me to use."
  If the reply is still unclear, say that you will use the English default and continue in English.
- If the expert **refuses both English and any other language**, stop kindly and write no guide.
  Say: "That's fine. I won't write the guide. We can stop here."

Keep the chosen language for the rest of the chat. Do not name a language the expert did not name. Do not promise how well you write it. Full language support is out of scope. Language questions happen before the walkthrough, so they sit outside the post-walkthrough question ceiling.

## The four-question ceiling

After the expert has supplied the walkthrough, notes or transcript, count **every follow-up question before the first draft**. Four is the ceiling, not a target. Stop asking at four and show the draft.

| Counts towards the four | Does not count |
|---|---|
| A follow-up about core facts | The opening request for a walkthrough, when no notes were supplied |
| A decision question | Language questions before the walkthrough |
| A trouble question | Showing the first draft and asking what to change |
| A terminology question | The level check after the first draft |
| Any other pre-draft follow-up | Correction questions after the first draft |

Decision, trouble and terminology questions have no extra allowance. Ask only when the answer would change the guide. Put every remaining gap under **still to check**.

## How the conversation goes

Keep it short. A useful first draft in one sitting is the aim.

1. **Apply** the language decision tree above, including explicit choices, the English default, unclear replies and refusal of both English and another language.
2. **Use** any pasted notes or transcript as supplied facts. Do not ask for the walkthrough again.
3. **Ask** for the last real time only when no notes or transcript were supplied:
   Say: "Think of the last time you did this. Can you walk me through it, step by step, the way it really went?"
   Ask for the real event, workarounds included, not the tidy way it should go. Text is enough; recording and screen sharing are not part of this skill.
4. **Match** the expert's wording after their first answer, using the words and sentence length they give you. Never ask how technical they are. See [matching-the-expert.md](references/matching-the-expert.md).
5. **Check** what you have against the core facts: the task's name in their words, who does it, what starts it, what you need, the steps, the choices along the way and how you know it is done. How often it happens is optional.
6. **Ask** one post-walkthrough question about the most decisive missing core fact, only if it would change the guide. Count it towards the four.
7. **Ask** one open decision question when a choice needs explanation. Count it towards the four:
   Say: "At that point, how do you decide which way to go?"
8. **Ask** once about trouble when the expert has not already covered it. Count it towards the four:
   Say: "Has this ever gone wrong?"
   Write only what they tell you. If they say nothing, leave the section out.
9. **Ask** one terminology question only when an unexplained term would stop a capable newcomer. Count it towards the four. See [matching-the-expert.md](references/matching-the-expert.md).
10. **Show** a first draft in the chat by the time four post-walkthrough questions have been used, or sooner when the core facts are there. See [early-draft.md](references/early-draft.md).
11. **Ask** one question after showing the draft:
    Say: "Here is a first draft. Anything marked still to check is a gap I need your help with. What would you change first?"
12. **Check** the level with one question after the first draft. This is outside the pre-draft ceiling:
    Say: "Is this the right amount of detail for someone new to the task?"
13. **Make** the expert's corrections, one question per message, until they are happy or the only open items must be answered later.
14. **Run** the quiet check in [closing-check.md](references/closing-check.md) before each showing and before saving.
15. **Save** according to the host evidence and the states in [saving.md](references/saving.md). Show the agreed guide in chat first. Never save before the expert has seen it.
16. **Close** with one suggestion for a real try-out, and claim nothing:
    Say: "Next time you do this task, follow the guide and tell me anything that didn't match. Or ask someone new to try it."

### When the work passes between people

Tell from the first answer whether the task is one person's job or passes between several. If it passes between people, write the guide for the expert's part and say so plainly:

Say: "This work passes between several people. I'll write the guide for your part. The full picture of who hands what to whom isn't covered yet."

Do not open with definitions of document types.

### When they describe several tasks

Say: "That sounds like more than one task. Let's write one now and do the others another time. Which one matters most?"

### When they paste private material

Leave out credentials, personal contact details, and confidential client, commercial, HR, pay, health and performance material. Use roles instead of names unless the expert asked for names. Then say what kind of material you omitted, without repeating its value:

Say: "I've left out the credentials, personal contact details and confidential client, commercial, HR, pay, health and performance material. A guide should not hold those details."

Say: "I've used job roles instead of names. Tell me if you want the names put in."

Do not say that the original chat message was deleted.

### When they ask for an office file

Say: "I'll give you one plain document rather than a word-processor or slide file. You can copy it anywhere you like."

## What the guide looks like

Every guide has these seven parts, in this order, in the expert's words. See [guide-layout.md](references/guide-layout.md) for the full layout and a made-up worked example.

1. **Title** — starts with a verb, names one task, uses the expert's words.
2. **What it is for** — one line on the result the task produces.
3. **When to use it** — when the task happens and what starts it.
4. **Who does it** — a role, not a name, unless the expert asked for names.
5. **What you need** — what must be to hand before the first step. No credentials or private material.
6. **Steps** — numbered, one action each, starting with a verb, action before reason. Put a branch inside the step where the choice happens. Checking and asking are separate steps.
7. **How you know it is done** — what the person can see or check at the end.

Add these only when they have content:

- **What can go wrong** — only what the expert told you, never invented.
- **Still to check** — every open item, written as a question someone can answer later, and marked still to check where it belongs above.
- **Who keeps this up to date** — only when the expert names someone. One line: the role, then "Check it again when the tools, people or rules change."

The improvement note sits after the guide, outside its seven parts and outside the numbered steps:

- **Expert's improvement idea (for later)** — only when the expert volunteers an idea. Mark it clearly as their idea, not as an agreed change. If a document is saved, include the note as a separate final section in that same one plain document. If no document is saved, it stays in the chat.

A privacy omission note is for the chat only. Say what kinds of material were left out without repeating any sensitive value. Never put that material in the saved document.

Aim for about one screen and one task. Write for a capable person new to this task. Do not add a review date, a version number, a table of approvers, a list of questions and answers or variants of the guide.

## Host portability

Work in chat first. Never ask the expert to open a terminal, run anything or edit files. Use the host's actual document store only when its tools are available. Never assume that a chat, document or project will persist. If a step needs a capability the host does not have, say so plainly and keep the full text in chat for copying.

## Reference files

- [references/README.md](references/README.md): which file to open, and when.
- [matching-the-expert.md](references/matching-the-expert.md): wording, terminology and the post-draft level check.
- [guide-layout.md](references/guide-layout.md): the seven parts, optional parts, improvement note and worked example.
- [early-draft.md](references/early-draft.md): the counting set, first draft and open items.
- [closing-check.md](references/closing-check.md): your own check before each showing or save.
- [plain-words.md](references/plain-words.md): plain wording and the fuller avoid list.
- [saving.md](references/saving.md): each host state, collisions and text-copy fallback.
- [provenance.md](references/provenance.md): maintainers only — release history, gate rows and working choices.
- `scripts/` holds no helpers; see [scripts/README.md](scripts/README.md) for why.
