# Skills and tools I recommend

This list is for when you want more from your AI tools. It goes beyond the basics.

Everything here is made by other people, and I use it myself. Some of it is more technical than the rest. Each entry says who it suits and what you need, so you can skip what is not for you. Nothing here is required to use the skill in this repository.

This is not a ranking and nobody has paid to be on it. I add to the list as I go.

## Matt Pocock's skills

**Link:** [github.com/mattpocock/skills](https://github.com/mattpocock/skills)
**Licence:** MIT

**What it is.** A collection of skills written by Matt Pocock. It is built for software engineers, so most of it will not matter to you. Three skills do.

**The three that matter here.**

- `grilling` (also called grill-me) asks you about your brief until the missing parts show up. Use it before you build a skill.
- `writing-for-agents` helps you write the instructions file of a skill so an AI assistant follows it the same way each time.
- `to-questionnaire` turns the gaps you find into questions you can send to a colleague.

**Why I use it.** Teams of agents share the same words, so they know what I mean. That often makes the work much cheaper too. It is also small, easy to change and works with any model.

**Who it suits.** People who use Claude Code or another coding assistant. You need one of those to install it. If you only use Copilot, you can skip it.

---

## Superpowers

**Link:** [github.com/obra/superpowers](https://github.com/obra/superpowers)
**Licence:** MIT

**What it is.** A set of skills by Jesse Vincent that gives an AI coding assistant a method to work by: think it through first, make a plan, build it in small steps, test it and review it.

**How it differs from Matt Pocock's skills.** Both are collections of skills, and both help agents do better work.

- **Matt's skills are a toolbox.** You reach for one when you need it, for example one that questions you until your brief has no gaps. You choose the order and you stay in charge. Matt says he built them to be small and easy to change, and so that you and your agents share the same words.
- **Superpowers is a playbook.** It switches on by itself and takes the agent through the same stages each time: talk the idea through, agree a design, write a plan, build in small steps, test, review. It will not let the agent start building until you have approved the design.

Choose the toolbox for control and flexibility. Choose the playbook for consistency and fewer skipped steps.

**Why I use it.** It keeps an agent from rushing to build before it has understood the job.

**Who it suits.** People who use Claude Code or another coding assistant. It is technical, so skip it if you only use Copilot.

---

## Supermemory

**Link:** [supermemory.ai](https://supermemory.ai)
**Cost:** Generous free tier

**What it is.** A memory for your AI assistant. It keeps what you have told it, so you don't start from zero each time.

**Why I use it.** You can stop asking for the same thing over and over again. Your AI agent keeps what you told it.

**Who it suits.** Anyone who is tired of repeating themselves to an AI tool. You need a tool that can connect to it.

---

## Playwright

**Link:** [playwright.dev](https://playwright.dev)
**Licence:** Apache 2.0

**What it is.** A tool, made by Microsoft, that opens a web page in a real browser, clicks through it and takes screenshots.

**Why it helps.** It lets an agent see what it built. Instead of guessing that a page works, the agent opens it, checks it and shows you a screenshot. That catches broken layouts and buttons that do nothing before you do.

**Note.** This one is technical. You don't use it yourself. Your coding assistant does, and it needs a coding assistant that can run it. Ask the assistant to install it.

---

## Dembrandt

**Link:** [github.com/dembrandt/dembrandt](https://github.com/dembrandt/dembrandt)

**What it is.** A tool that looks at a website and pulls out its design: colours, type, spacing and more. It can write the result as a plain document an AI agent can read.

**Why I use it.** If you are making anything to do with design, this analyses your inspiration pages and content, so agents understand what you are referencing. They stop guessing from a screenshot.

**Who it suits.** Anyone designing with an agent. It is technical to install, so ask your coding assistant to do it.

