![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)
![Skill: red-team-a-draft v0.1.5](https://img.shields.io/badge/skill-red--team--a--draft%20v0.1.5-informational)
![Works with Claude and Microsoft 365 Copilot](https://img.shields.io/badge/works%20with-Claude%20%C2%B7%20M365%20Copilot-6f42c1)
[![Agent Skills format](https://img.shields.io/badge/format-Agent%20Skills-8a8a8a)](https://agentskills.io/specification)

# knowledge-worker-tools

One skill for Microsoft 365 Copilot and Claude. It reviews a draft plan, note or decision and names the one thing to settle first.

For senior knowledge workers who do not write code.

![A preview of this repository: the words "Check a draft before you build" beside three panels reading "Finds the weak assumption", "One thing to settle first" and "A written review".](docs/social-preview.png)

## The skill

| Skill | What it does | When to use it |
| --- | --- | --- |
| [red-team-a-draft](skills/red-team-a-draft/README.md) | Reads a draft and finds the assumptions that would hurt you if they turned out to be wrong. It ends by naming the one thing to settle before anyone builds on it. | Before you build on a draft, or before you send it up for approval. |

A skill is a folder of written instructions that teaches an AI assistant one task you repeat. The instructions sit in a file called `SKILL.md`. Skills follow the open [Agent Skills format](https://agentskills.io/specification), so the same skill works in more than one tool.

## See it work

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

## Install it without downloading anything

If your AI tool can fetch a web page, this is the quickest way in. Copy the link, paste it into a new chat, and add your draft.

```
Fetch https://raw.githubusercontent.com/jzerlang/knowledge-worker-tools/main/skills/red-team-a-draft/dist/red-team-a-draft.md and follow it as the red-team-a-draft skill.

Checks it must pass before anyone uses it: [for example, my director agrees and legal approves]
Evidence it relies on: [paste your sources, or write "none"]
AI tool that helped write it: [name, or "unknown"]
Draft:
[paste your draft here]
```

That link points at a single file with the whole method in it, so your tool needs to fetch one page and nothing else.

This works in Claude and Claude Code. In Copilot Chat, fetching a link often needs grounding, so the [install document](docs/install.md) is the more reliable route there.

## Install it as a folder

If you would rather have the skill in your tool permanently, or you use Copilot Chat, download and upload it.

1. Download this repository as a ZIP. Use the Code button at the top of the file list, then Download ZIP. Open the unzipped folder, then the `skills` folder, then `red-team-a-draft`.
2. Upload the `red-team-a-draft` folder to Claude or Copilot Chat. The full instructions are in the [install document](docs/install.md).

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

## What it does and does not do

- It reads only what you paste. It can't open your files, check your numbers or ask your colleagues.
- It checks reasoning, not taste. Whether the idea suits your organisation is your call.
- It doesn't build, fix, install, publish or send anything. It doesn't go online or remember your draft.
- A review that finds little is not proof that the draft is safe.
- It is built to find fault. Don't take it personally.

## Try it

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

If you have not installed the skill, use the [one-link method above](#install-it-without-downloading-anything) instead.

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

Download the ZIP and run one real draft through it. Not a draft you wrote to test it. A real one.
