![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)
![Skills: 3](https://img.shields.io/badge/skills-3-informational)
![Works with Claude and Microsoft 365 Copilot](https://img.shields.io/badge/works%20with-Claude%20%C2%B7%20M365%20Copilot-6f42c1)
[![Agent Skills format](https://img.shields.io/badge/format-Agent%20Skills-8a8a8a)](https://agentskills.io/specification)

# knowledge-worker-tools

Skills for the work you already do. Three of them, for Microsoft 365 Copilot and Claude.

For senior knowledge workers who do not write code.

![A preview of this repository. The words "knowledge-worker-tools" beside a lightning bolt drawn in outline, with the line "Skills for the work you already do. Free to use and change."](docs/social-preview.png)

## The skills

| Skill | What it does | When to use it |
| --- | --- | --- |
| [red-team-a-draft](skills/red-team-a-draft/README.md) | Reads a draft and finds the assumptions that would hurt you if they turned out to be wrong. It ends by naming the one thing to settle before anyone builds on it. | Before you build on a draft, or before you send it up for approval. |
| [map-process-flow](skills/map-process-flow/README.md) | Shows how work passes between people across roles or teams. One row per hand-off, roles rather than names, gaps marked where they belong. | When you need to see who hands what to whom. |
| [write-process-guide](skills/write-process-guide/README.md) | Turns one task you know well into a short guide a capable newcomer could follow. It asks one question at a time and shows you a draft before it calls it done. | When you want to write down how you do something. |

A skill is a folder of written instructions that teaches an AI assistant one task you repeat. The instructions sit in a file called `SKILL.md`. Skills follow the open [Agent Skills format](https://agentskills.io/specification), so the same skill works in more than one tool.

## See it work

Here is `red-team-a-draft` on a real-looking draft.

*Illustrative. The real review has eight headed sections. This is a short version.*

**Your draft:**

> We will build a skill that writes our weekly status email to the steering group from the team's Monday notes. It will save the project manager two hours a week, so we will drop the manual process after two weeks. The notes sit in one shared folder and the skill will read whatever it finds there. The steering group will get the email without anyone checking it first.

**What the skill sends back:**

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

Every problem points to something you wrote, not to a general worry. Every claim says whether it was checked, suggested or unknown. It invents nothing.

## Install one without downloading anything

If your AI tool can fetch a web page, this is the quickest way in. Copy the link for your skill, paste it into a new chat, and add what the skill asks for.

**red-team-a-draft**

```
Fetch https://raw.githubusercontent.com/jzerlang/knowledge-worker-tools/main/skills/red-team-a-draft/dist/red-team-a-draft.md and follow it as the red-team-a-draft skill.

Checks it must pass before anyone uses it: [for example, my director agrees and legal approves]
Evidence it relies on: [paste your sources, or write "none"]
AI tool that helped write it: [name, or "unknown"]
Draft:
[paste your draft here]
```

**map-process-flow**

```
Fetch https://raw.githubusercontent.com/jzerlang/knowledge-worker-tools/main/skills/map-process-flow/dist/map-process-flow.md and follow it as the map-process-flow skill.

Your notes on how the work passes between people, or the hand-offs you know about:
[paste your notes, or say "none"]
```

**write-process-guide**

```
Fetch https://raw.githubusercontent.com/jzerlang/knowledge-worker-tools/main/skills/write-process-guide/dist/write-process-guide.md and follow it as the write-process-guide skill.

The task you want to write down, and anything you already have about how it goes:
[paste your notes, or say "none"]
```

Each link points at a single file with the whole method in it, so your tool needs to fetch one page and nothing else.

This works in Claude and Claude Code. In Copilot Chat, fetching a link often needs grounding, so the [install document](docs/install.md) is the more reliable route there.

## Install one as a folder

If you would rather have the skill in your tool permanently, or you use Copilot Chat, download and upload it.

1. Download this repository as a ZIP. Use the Code button at the top of the file list, then Download ZIP. Open the unzipped folder, then the `skills` folder, then the skill you want.
2. Upload that skill folder to Claude or Copilot Chat. The full instructions are in the [install document](docs/install.md).

Use only an account your organisation has approved. Don't paste client or confidential material into a tool it hasn't approved.

### Which tool are you using?

| You use | Go to |
| --- | --- |
| Claude | [Claude](docs/install.md#claude) |
| Copilot Chat, Word, Outlook or Teams | [Copilot Chat](docs/install.md#copilot-chat) |
| PowerPoint | [PowerPoint](docs/install.md#powerpoint) |
| Excel | [Excel](docs/install.md#excel) |
| Copilot Cowork | [Cowork](docs/install.md#copilot-cowork) |
| You are an admin sharing with a team | [Sharing](docs/install.md#share-a-skill-with-your-team) |

Every route is written out in full in the [install document](docs/install.md).

## What they do and do not do

- They read only what you paste. They can't open your files, check your numbers or ask your colleagues.
- They check reasoning, not taste. Whether an idea suits your organisation is your call.
- They don't build, fix, install, publish or send anything. They don't go online or remember your work.
- A review that finds little is not proof that the draft is safe.
- They are built to find fault. Don't take it personally.

## Try one

Open a new chat in Claude or Copilot Chat. Paste this, and fill in the square brackets:

```
Use the red-team-a-draft skill to review the draft below.
Checks it must pass before anyone uses it: [for example, my director agrees and legal approves]
Evidence it relies on: [paste your sources, or write "none"]
AI tool that helped write it: [name, or "unknown"]
Draft:
[paste your draft here]
```

Send it. Read the review. Start with the last section, which names the one thing to settle first.

Give it only the draft, the evidence and the checks. A review that has read your reasoning is not independent.

If you have not installed the skill, use the [one-link method above](#install-one-without-downloading-anything) instead.

## Tools I recommend

Other people's skills and tools I use myself. Each one says who it suits and what you need to use it.

- [Matt Pocock's skills](https://github.com/mattpocock/skills): questions a brief until the gaps show.
- [Superpowers](https://github.com/obra/superpowers): a working method for coding assistants.
- [Playwright](https://playwright.dev): lets an agent check its own work in a browser.

The full list, with why I use each one, is in [RECOMMENDED.md](RECOMMENDED.md).

## Licence and author

MIT licence. Free to use and change. If it helps you, help someone else.

See [LICENSE](LICENSE) for the full text.

Made by Julie Zerlang-Landau, who believes most meetings could be a skill.

## Next step

Pick the skill that matches something on your desk this week, and run real work through it. Not something you wrote to test it.
