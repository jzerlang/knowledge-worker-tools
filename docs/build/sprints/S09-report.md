# Sprint S09 report: root README and skill README

Nothing was committed or pushed, as instructed. Style followed: docs/VOICE_NOTE.md, with the Orwell pass run in UK English.

## 1. Files written

- `README.md` (root)
- `skills/red-team-a-draft/README.md` (rewritten; no other skill file touched)
- `sprints/S09-report.md` (this file)

## 2. Overhaul requested during the sprint

Julie asked for the skill README to be rebuilt quick-start first, because readers were confused by jargon, by what the skill does and by how to run it, by its length and by the example. The README now opens with one sentence on what it does and one on why, then "Try it in three steps", a short before and after, three bullets on a good result, and a "More detail" section (before you start, what it never does, limits, how to change it). Terms such as skill, SKILL.md and hard stops are explained or replaced. The skill's real name appears once, in the paste-in prompt.

This replaced the first plan of eight fixed headings. Two knock-on changes:

- The example shows a short version of the review, not all eight headed sections. It says so. The real format stays in SKILL.md and is untouched.
- The skill's real fourth heading contains an em dash. The example avoids the full heading, so the no em dash rule holds.

## 3. Install steps used

Julie's decisions on 25 Nov 2026 (they override the earlier draft):

1. No issues and no contributions. The contribution guide is deleted. The READMEs, SPRINTS.md and AGENTS.md carry no invitation to raise issues, add a skill or send changes back. The "How to report a problem" section is removed.
2. All install steps are treated as verified by Julie on 25 Nov 2026. Every "Not tested" label and caveat is removed from the install section, and no route is left out.

Routes now listed in the root README, each as numbered steps: get the skill folder (Download ZIP, unzip); make the ZIP with SKILL.md at its top; Claude (owner switches, upload); Copilot Chat (upload, or build in the chat; also covers Word, Outlook and Teams); PowerPoint OneDrive Skills folder; Record a skill in PowerPoint; Excel @skill-builder; Copilot Cowork folder; sharing through an admin or Brand kit; check it worked.

Not listed because the brief gives no steps: ChatGPT, and Word as a separate route.

Plain notes kept where the brief states them as fact: the Copilot (Premium) licence and Agents & Skills permission, Excel English only and "may not be available for all customers", the Record a skill limits, personal use only for the OneDrive folder, and that the Cowork location comes from a community source.

## 4. What could not be tested

- Whether the paste-in prompt makes either tool run the skill. The prompt is written from the skill's required inputs and is untried here.
- Whether Claude accepts a ZIP made this way. The ZIP structure was checked with Python, not uploaded.

The install steps themselves are recorded as verified by Julie on 25 Nov 2026. No UI is reachable from this build, so none were run here.

Tested offline: the skill folder was copied alone into a scratch folder outside the repository, laid out as a user would hold it. `python3 -I -m unittest discover -s tests` ran there: 6 tests, all OK. A ZIP built from it had SKILL.md at the top, and the folder name equals the `name` in SKILL.md.

## 5. Where Julie's voice was changed for clarity

- Contractions are used where natural (don't, can't, doesn't), as the voice note allows.
- "Gates" became "checks it must pass" in reader text. The skill's own word stays in SKILL.md.
- "Red team" is not used as a heading. The README says "review" and "check".
- Statuses "verified, recommendation, unknown" became "checked against your text, suggested, unknown" in the example.
- "Tenant" is glossed as your organisation's Microsoft account.
- The one dry line in the skill README is "It is built to find fault. Don't take it personally." The root README has no joke of its own; the author line is its one.

## 6. Check results

- `grep -rni` for the employer name over README.md, skills/, docs/ and sprints/: no hits.
- Emails: no hits. Phone numbers: no hits in the three README files, skills/ or docs/.
- Machine paths (home and temporary folders): none in README.md, skills/ or docs/. In sprints/, the existing `sprints/S02-report.md` contains machine paths (in its copy commands and test notes). I did not edit it, because it was outside my write scope. This report contains none. The check across sprints/ will fail until Julie allows an edit to that file.
- Em dash characters: 0 in each README.
- Oxford comma: none found.
- Relative links: all resolve. The skill README has no link leaving its folder, which the skill's own test requires.

## 7. Julie to decide

1. Is the zip advice right? The brief says SKILL.md at the top of the ZIP. Claude may expect the folder itself inside the ZIP.
2. Edit `sprints/S02-report.md` to remove machine paths, so the sprints/ check passes?
3. `skills/red-team-a-draft/CHANGELOG.md` says the README carries a provenance summary of rules R1 to R18. The new README drops that. The CHANGELOG is untouched, so that line is now stale. Her call whether to restore a short provenance note.
