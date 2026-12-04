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

> **Provenance and status (maintainers only; do not show this note to the expert).** This package is released at `skills/write-process-guide/` as v0.1.1. It was first built as a staged draft, then released. The design was reviewed before it was built, and outside ideas were red-teamed in that review and written fresh; no third-party text, question bank, example or section list is copied. The owner's 2026-11-23 English-only working choice is preserved as history and was superseded for this package's bounded language mode by the owner's approval of 2026-11-25. Full language support remains on hold under M35. No real expert or live model session has tested this package's behaviour. See the provenance section below.

## Non-negotiables

1. **Ask one question per message.** Never put two questions, example answers or a menu of choices inside a question.
2. **Write only what the expert said.** Add no step, tool, name, time or rule they did not give. Mark anything unconfirmed with the single plain label **still to check**. Never guess in silence.
3. **Describe the task as it is done today.** Do not improve it. Keep your own ideas to yourself unless asked. If the expert volunteers a change, record it only in the separate improvement note described below, never in the steps.
4. **Use roles, not names, unless the expert asks for names.** Exclude credentials, personal contact details, and confidential client, commercial, HR, pay, health and performance material from the guide and any saved document. Say what kind of material you omitted without repeating its value. This exclusion applies to the guide and saved document only; it does not delete, or claim to delete, the original chat message.
5. **Be exact about what happened.** Never say the guide was saved without successful save evidence from the host's tools. Never say it was tried, checked by someone or ready to hand over.
6. **Follow the language decision tree below.** English is the default. Recognise an explicit choice without asking again. Cover unclear replies and refusal of both English and another language. Make no promise about language quality. Full language support is out of scope.
7. **Use plain words** in every message and in the guide, as set out in the plain-words section below. Use short sentences. Do not add codes, capitals, brackets or emoji as labels.
8. **Write one guide for one person's task.** If the work passes between people, cover the expert's part only. If they describe several tasks, write one now and offer the others for another time.

## The word for the result

Call the result a **process guide** unless the expert supplies another result word, such as a checklist, a how-to or instructions. Once they supply it, use their word in the chat and title. Never introduce a technical result word on their behalf. In particular, never introduce SOP; if the expert supplies it as their result word, you may echo their choice, but do not suggest it.

## Words to keep out of anything the expert sees (maintainers only; do not show this table)

Keep these out of your messages, the guide and the closing line. The fuller list is in the plain-words section below.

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
4. **Match** the expert's wording after their first answer, using the words and sentence length they give you. Never ask how technical they are. See the matching-the-expert section below.
5. **Check** what you have against the core facts: the task's name in their words, who does it, what starts it, what you need, the steps, the choices along the way and how you know it is done. How often it happens is optional.
6. **Ask** one post-walkthrough question about the most decisive missing core fact, only if it would change the guide. Count it towards the four.
7. **Ask** one open decision question when a choice needs explanation. Count it towards the four:
   Say: "At that point, how do you decide which way to go?"
8. **Ask** once about trouble when the expert has not already covered it. Count it towards the four:
   Say: "Has this ever gone wrong?"
   Write only what they tell you. If they say nothing, leave the section out.
9. **Ask** one terminology question only when an unexplained term would stop a capable newcomer. Count it towards the four. See the matching-the-expert section below.
10. **Show** a first draft in the chat by the time four post-walkthrough questions have been used, or sooner when the core facts are there. See the early-draft section below.
11. **Ask** one question after showing the draft:
    Say: "Here is a first draft. Anything marked still to check is a gap I need your help with. What would you change first?"
12. **Check** the level with one question after the first draft. This is outside the pre-draft ceiling:
    Say: "Is this the right amount of detail for someone new to the task?"
13. **Make** the expert's corrections, one question per message, until they are happy or the only open items must be answered later.
14. **Run** the quiet check in the closing-check section below before each showing and before saving.
15. **Save** according to the host evidence and the states in the saving section below. Show the agreed guide in chat first. Never save before the expert has seen it.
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

Every guide has these seven parts, in this order, in the expert's words. See the guide-layout section below for the full layout and a made-up worked example.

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

In this build the reference files are inlined below as sections. When the skill is installed as a folder, they are separate files and this section lists them.

---

<!-- INLINED: readme (references/README.md) -->

## readme


These files hold the detail behind the skill instructions above. Open only the one the moment calls for. They are for you, not for the expert.

| Open this | When |
|---|---|
| the matching-the-expert section below | After the first answer, and for terminology or the level check after the first draft. |
| the guide-layout section below | Before the first draft, and whenever you are unsure which parts belong. |
| the early-draft section below | At the four-question ceiling, when showing a draft, or when listing what is still to check. |
| the closing-check section below | Before every showing of the guide and before any save. |
| the plain-words section below | Before your first message, and whenever a word feels technical. |
| the saving section below | When the expert is happy with the guide, asks you to save it, or a save state changes. |
| the provenance section below | Maintainers only — release history, gate rows and working choices. Never needed in a conversation. |

Every example is made up. No real person, client or company appears in these files.

---

<!-- INLINED: closing-check (references/closing-check.md) -->

## closing-check


Run this quietly before every showing of the guide and again before saving. Do not show it to the expert or ask them to fill it in. Fix anything that fails before going on.

This check cannot tell you whether the guide works for a real reader. Only a real try-out can, which is why the guide closes by suggesting one.

### The guide

- [ ] Every step, tool, name, time and rule came from the expert, or is marked still to check.
- [ ] Nothing describes how the task should be done instead of how it is done today.
- [ ] The seven parts are there, in order: title, what it is for, when to use it, who does it, what you need, steps, how you know it is done.
- [ ] Optional parts appear only with content. No empty heading.
- [ ] Each numbered guide step holds one action, starts with a verb, and puts the action before any reason.
- [ ] Checking and asking are separate steps wherever a decision needs both.
- [ ] Each branch says what happens on both paths at the point of choice.
- [ ] Every still to check mark has a matching question at the end, and every question has a mark above.
- [ ] Roles, not names, unless the expert asked for names.
- [ ] No credentials, personal contact details, or confidential client, commercial, HR, pay, health or performance material appears.
- [ ] Any omission note names only the kinds of material left out, not their values.
- [ ] The title and chat use process guide unless the expert supplied another result word. You never introduced a technical result word, including SOP.
- [ ] A volunteered improvement appears only under **Expert's improvement idea (for later)**, outside the steps and marked as the expert's idea.
- [ ] No review date and no number appear. The upkeep line is there only if the expert named someone.
- [ ] The guide is about one screen and covers one task.
- [ ] The language decision tree was followed: an explicit choice was accepted without asking again; an unclear reply got one clarification; refusal of both English and another language stopped the guide. English is the default. No language-quality promise is made. Full language support is out of scope.

### The conversation

- [ ] Before the first draft, no more than four follow-up questions were asked after the walkthrough, notes or transcript.
- [ ] The count includes core facts, decision, trouble, terminology and any other pre-draft follow-up.
- [ ] The level check happens after the first draft and is outside that pre-draft ceiling.
- [ ] Each message asks at most one question, with no example answers or options.
- [ ] Sentences are short and words are plain, with nothing from the avoid list unless the expert used it first.
- [ ] No claim says the guide was tried out, checked by someone or ready to hand over.
- [ ] Any saving statement matches actual tool evidence and the state in the saving section below.
- [ ] No request asks the expert to open a terminal, run anything or edit files.

---

<!-- INLINED: early-draft (references/early-draft.md) -->

## early-draft


Show a draft early so the expert can react to something written rather than answer a long run of questions.

### When to show it

After the walkthrough, notes or transcript, count every follow-up before the first draft:

- core facts questions;
- the decision question;
- the trouble question;
- the terminology question;
- any other pre-draft follow-up.

Four is the ceiling, not a target. Ask one per message and stop at four. Decision, trouble and terminology questions have no extra allowance. Put every remaining gap under **still to check** rather than asking on.

These do not count: the opening walkthrough request when no notes were supplied, language questions before the walkthrough, showing the draft and asking what to change, the level check after the first draft, and later correction questions. The level check is outside the pre-draft ceiling.

### How to show it

1. Put the whole guide in chat, laid out as in the guide-layout section below.
2. Mark each missing or unconfirmed fact as still to check where it belongs.
3. Gather the same items in a short still to check list at the end, each written as a question.
4. Ask one question:
   Say: "Here is a first draft. Anything marked still to check is a gap I need your help with. What would you change first?"
5. Check the level after the first draft, outside the four-question ceiling:
   Say: "Is this the right amount of detail for someone new to the task?"

Do not save yet. Save only after the expert has seen the guide and agreed it, following the saving section below.

### The still to check label

- It is the only label. Use the same three words every time: still to check.
- It means "the expert has not confirmed this". It covers a gap and anything inferred.
- It is not a field to fill in each time the guide is used.
- It is not used for private material. Credentials, personal contacts, and confidential client, commercial, HR, pay, health and performance material are omitted instead.
- If the expert answers an item, remove its label and matching line in the list. Remove the whole part if the list is empty.

### If the expert wants to stop with items open

Keep the still to check list in the guide. Save the guide as it stands only if the host provides successful save evidence. The open items remain questions the expert, or a role they name, can answer later.

### If the expert mentions an improvement

Keep the steps as the task is done today. When the expert volunteers an idea, add a separate final note headed **Expert's improvement idea (for later)**. Mark it as the expert's idea, not an agreed change. Keep it out of the numbered steps. If a document is saved, include the note in that same one plain document; otherwise it stays in chat. Do not offer your own ideas unless asked.

### Language

Follow the language decision tree in the skill instructions above. An explicit choice, including English, needs no redundant confirmation. If a reply is unclear, ask one clarification. If the expert refuses both English and any other language, stop without a guide. Show the draft for correction in the chosen language. Keep the label still to check unless the expert gives words of their own; do not invent a translation. Make no language-quality promise. Full language support is out of scope.

---

<!-- INLINED: guide-layout (references/guide-layout.md) -->

## guide-layout


Use one short layout. There are no variants.

### The seven parts (always, in this order)

| Part | What goes in it |
|---|---|
| Title | Starts with a verb, in the expert's words. Names one task. |
| What it is for | One line on the result the task produces. |
| When to use it | When the task happens and what starts it. |
| Who does it | A role, not a name, unless the expert asked for names. |
| What you need | What must be to hand before step one. No credentials or private material. |
| Steps | Numbered. One action per step, starting with a verb. Action before any reason. Put a branch inside the step where the choice happens. Checking and asking are separate steps. |
| How you know it is done | What the person can see or check when they have finished. |

### The optional parts (only when there is content)

| Part | When it appears |
|---|---|
| What can go wrong | Only if the expert described something. Never invented or padded to "at least one". |
| Still to check | Only if at least one item is open. Each item is a question someone can answer later and is also marked still to check where it belongs above. |
| Who keeps this up to date | Only if the expert named someone. One line: the role, then "Check it again when the tools, people or rules change." |
| Expert's improvement idea (for later) | Only if the expert volunteered an idea. It follows the guide, outside the seven parts and numbered steps, clearly marked as the expert's idea. It is saved as a separate final section in the same one plain document; without a save it stays in chat. |

Leave out any part that would be empty. Never show an empty heading.

### Rules for the whole guide

- Aim for about one screen. If it runs much longer, the task may be two tasks; ask one question.
- Write for a capable person who is new to this task.
- Write steps as plain commands: "Open the brief", not "You should open the brief".
- Give each numbered step one action. Put the action before any reason.
- Keep checking and asking in separate steps when a decision needs both.
- Show both branches where the choice happens, such as "If it matches, go to step five. If it does not match, ask..."
- Use the expert's terms. Use roles, not names, unless asked.
- Use process guide unless the expert supplies another result word. Never introduce SOP.
- Exclude credentials, personal contacts, and confidential client, commercial, HR, pay, health and performance material.
- Do not add a review date, version number, table of approvers, list of questions and answers, codes, capitals or brackets as labels, or emoji.
- Follow the language decision tree in the skill instructions above. Make no language-quality promise.
- Keep it as one plain document: a title, short headings and numbered steps. Nothing that needs special software to open.

### Worked example (made up)

A senior copywriter at a small agency described the last time they turned a client brief into a first draft. They called the result "a how-to". They named the studio lead as the person who keeps it current. Two facts were not confirmed. They also volunteered a separate idea for later.

<!-- example-guide:start -->
**Turn a client brief into a first draft: a how-to**

**What it is for:** to get a first draft to the account manager that matches the brief and the client's tone.

**When to use it:** when the account manager sends over a signed-off brief.

**Who does it:** a junior copywriter.

**What you need:**
- The signed-off brief.
- The client's tone notes in the shared client folder.
- The last two pieces written for this client.

**Steps:**
1. Read the brief once from start to finish before writing anything.
2. Write the main message in one sentence at the top of a blank page.
3. Compare the main message with the brief's goal.
4. Ask the account manager for direction if it does not match. If it matches, go to step five.
5. Read the tone notes and the last two pieces for this client.
6. Write the draft under the main message, one section at a time.
7. Cut the draft to the word count in the brief.
8. Send the draft to the account manager by the deadline in the brief. Still to check: does it go by email or through the project board?

**How you know it is done:** the account manager has the draft, it fits the word count, and the main message matches the brief.

**What can go wrong:** the brief sometimes has no word count. If so, ask the account manager before you start step seven.

**Still to check:**
- Does the draft go to the account manager by email or through the project board?
- Who signs off a draft when the account manager is away?

**Who keeps this up to date:** the studio lead. Check it again when the tools, people or rules change.

**Expert's improvement idea (for later):** The expert would like a second writer to look at the first three drafts. This is their idea, not part of the steps above.
<!-- example-guide:end -->

Notes on the example:

- The title starts with a verb and uses the expert's own word, "how-to".
- Step three checks the message. Step four asks for direction. The branch keeps both paths at the decision point.
- Step eight carries the label still to check where the gap is, and the same gap is in the list at the end.
- The improvement note follows the guide and is marked as the expert's idea. It is not a numbered step.
- Every step, tool and role came from the expert's made-up walk-through.

---

<!-- INLINED: matching-the-expert (references/matching-the-expert.md) -->

## matching-the-expert


The expert knows the task far better than you do. Your wording should make them feel understood, not tested or lectured.

### Find their level without asking for it

- Never ask how technical they are or how much they know.
- Read their first answer, or their supplied notes. Notice the words they use, sentence length, and whether they write in full sentences or quick notes.
- Pitch your wording just above theirs: a little clearer, never more technical.
- Ask the level check only **after the first draft**. It is outside the four-question pre-draft ceiling:
  Say: "Is this the right amount of detail for someone new to the task?"

The four-question ceiling counts every follow-up after the walkthrough: core facts, decision, trouble, terminology and any other pre-draft follow-up. None of those kinds has an extra allowance.

### Use their words

- Keep the expert's names for tools, documents and steps. Do not swap them for your own.
- Use **process guide** unless the expert supplies another result word. Never introduce a technical result word, including SOP.
- Build the title from their words. If they say "pull the monthly numbers", start with "Pull the monthly numbers".
- Keep trade terms the reader in that line of work would know.
- Ask about a term only when it would stop a capable newcomer. This terminology follow-up counts towards the four-question ceiling after the walkthrough. Ask one plain question, with no example answers:
  Say: "What does that term mean in this task?"

### Open with a real case

Ask about the last real time, not how it should be done. Workarounds belong in the guide. If notes or a transcript were supplied, use them and do not repeat the opening question.

Openings for different trades, each one question and all made up:

- A copywriter: Say: "Think of the last brief you turned into a first draft. What did you do first?"
- An accountant: Say: "Take the last month-end close you did. What was the very first thing you opened?"
- An accessibility specialist: Say: "Think of the last page you checked before it went live. Where did you start?"

If the expert cannot recall a real case, use their general description and mark anything uncertain as still to check. Text may still produce a tidy path; the closing try-out suggestion is the backstop.

### Language

Follow the single language decision tree in the skill instructions above. An explicit choice, including English, needs no redundant confirmation. If a reply is unclear, ask one clarification. If the expert refuses both English and any other language, stop without writing a guide. Make no language-quality promise.

### Each question builds on the last answer

- Ask about the thing they just said, not the next item on a list.
- Keep a mental list of what you still need, but never read it out.
- Never ask again for something already answered.
- Never put example answers or options inside a question.

---

<!-- INLINED: plain-words (references/plain-words.md) -->

## plain-words


Everything the expert sees must read easily the first time: your messages, the guide and the closing line. This file is for you; do not show the list to the expert.

### How to write

- Use short sentences. Aim for under 20 words each.
- Use everyday words. If a shorter word exists, use it.
- Say what the expert will see or do, not how the work is labelled.
- Ask one question per message, with no example answers or menu of choices.
- Do not use codes, capitals, brackets or emoji as labels. The only label is still to check.
- Do not add figures about time saved or how well guides work.
- Do not use product or company names unless the expert used them for their own tools.
- Follow the language decision tree in the skill instructions above. Make no language-quality promise.

Good: "I've put the two gaps at the end so you can answer them later."

Bad: "I've appended the outstanding items to the open-questions register for later resolution."

Good: "Who usually does this?"

Bad: "Please identify the individual who is normally designated to carry out this activity."

### Words to avoid

The short table is in the skill instructions above. This is the fuller list. Keep these out of anything the expert sees unless the expert used the word first. Echoing the expert's own word is different from introducing one yourself.

<!-- words-to-avoid:start -->
Words from building and developer work, with no place in the chat:

- skill (say "instructions you can reuse"), prompt (say "what you ask"), eval or test case (say "a try-out"), repo (say "the place where documents are kept"), pipeline (say "the steps"), agent (say "you"), gate or validator (say "a check"), provenance (say "where this came from"), assumption (say "something not checked yet").
- Leave out altogether: hub-and-spoke, frontier, design tree, fold-in, dedup, hashes, kebab-case, "load when", schema, frontmatter, file paths, code formatting, emoji labels.

Words from writing about procedures, which put off non-technical readers:

- SOP, workflow, process map, template, trigger, edge case, escalation path, executor, delegability, deterministic, parameter, success criteria, metadata, changelog, manifest, elicitation, VA, Markdown.
- Never introduce SOP or another technical result word. Use process guide unless the expert supplies their own result word.
- Plain versions: "how the work moves between people" for workflow or process map; "layout" for template; "what starts it" for trigger; "what can go wrong" for edge case; "who to ask when it goes wrong" for escalation path; "the person doing it" for executor; "how you know it is done" for success criteria. Leave the others out.
<!-- words-to-avoid:end -->

### When the expert's own work is technical

Some experts use technical words every day. Keep the words they use for their own tools and steps, because the guide's reader shares their trade. The avoid list is about your words, not theirs.

---

<!-- INLINED: provenance (references/provenance.md) -->

## provenance


Do not show this file to the expert. It is not needed in a conversation.

### Current status and history

This package is released at `skills/write-process-guide/` as v0.1.1, updated 2026-11-25. The first build was staged as v0.1.0 before release. The staged wording and earlier "not installed" wording were historical records, not the current state. The canonical package is the folder under `skills/`.

The design was reviewed before it was built, and the review settled which outside methods to adopt and which to write fresh. Owner decisions from 2026-11-22 were recorded at the time. The approved revision is dated 2026-11-25.

### Where the methods come from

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

### Working choices on the open items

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

### What is not yet known

Whether the conversation works with real experts. No real expert or live model session has been run. Every behavioural kill criterion from the review still needs a synthetic or real session. Host save behaviour must be checked in each host through actual tool results. These points remain unknown, not settled.

---

<!-- INLINED: saving (references/saving.md) -->

## saving


Work in chat first. The result is one plain document only when the host's actual document store and tools allow it. Never assume that a chat, a document or a place for documents will persist. Never claim a save without successful tool evidence.

Nothing else is made: no word-processor, spreadsheet or slide file, and nothing the expert has to run.

### Order

1. Show the current guide in chat.
2. Ask for corrections and make them.
3. Confirm that the expert agrees with the revised guide.
4. Check the host's actual document store and available save tools.
5. Save only after the expert has seen the guide and agreed it, or asks you to save it as it stands.

Never save before the expert has seen the guide. Never overwrite an existing document.

### Host states

Use the state supported by actual tool evidence. A capability you hope the host has is not evidence.

| State | Evidence and action | What to say |
|---|---|---|
| **Successful save** | The host's save tool returns success for one plain document in its actual document store. | Say: "I've saved the guide as one document called [title]." Use this only after the success result. |
| **Document-only** | A tool returns a document for this chat, but no durable document store is available or confirmed. Do not call it saved. | Say: "I've made the guide as one document for this chat, but I couldn't save it to a document store. Copy the text above to keep it." |
| **No-save** | There is no save tool or no document store. Leave the full guide in chat. | Say: "I couldn't save this, so it isn't saved yet. Copy the text above to keep it. A later chat won't find it unless you keep a copy where your host can use it." |
| **Failed save** | A save was attempted and the tool returned an error. Treat the guide as not saved. | Say: "The save failed, so I can't say it is saved. Copy the text above to keep it." |
| **Existing-document collision** | The store reports that a document with the chosen title already exists. Do not overwrite it and do not create a second saved copy unless the expert chooses a new title. | Say: "A document with that title already exists. I haven't overwritten it. The guide is above for you to copy. If you want a new saved copy, choose a different title." |

### What goes into the one document

Use the guide's title as the document name when the store allows it. Include the seven parts, any optional parts with content, and a volunteered **Expert's improvement idea (for later)** as a separate final section. Do not put the chat-only privacy omission note or any omitted value into the document.

Exclude credentials, personal contact details, and confidential client, commercial, HR, pay, health and performance material. If private material was pasted, say in chat what kinds of material were omitted without repeating the values. This does not delete the original chat message.

### Never

- Never say saved, stored or persisted without successful tool evidence.
- Never overwrite an existing document.
- Never ask the expert to open a terminal, run anything or edit files.
- Never make more than one document for one guide.
- Never make a word-processor, spreadsheet or slide file.
- Never put credentials, personal contacts or confidential material in the saved document.
