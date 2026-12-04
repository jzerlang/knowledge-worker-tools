# Install a skill

Every route on this page installs one of the three skills in this repository: `red-team-a-draft`, `map-process-flow` or `write-process-guide`. Pick the skill you want first, then follow the route for the tool you use. Where you put it depends on the tool.

Use only an account your organisation has approved. Don't paste client or confidential material into a tool it hasn't approved.

## Try it without installing

If your AI tool can fetch a web page, you do not need to download anything. Each skill has a single-file build, so you paste one link into a new chat and add what the skill asks for. The links are in the [root README](../README.md#install-one-without-downloading-anything).

## Step 1: Get the skill folder

1. On this page in GitHub, select the Code button.
2. Select Download ZIP.
3. Unzip the file you downloaded.
4. Open the unzipped folder, then the `skills` folder.
5. Find the skill folder you want. There are three: `red-team-a-draft`, `map-process-flow` and `write-process-guide`.

The folder name must match the `name` written at the top of its SKILL.md. If it doesn't, the skill may not load. A skill is a folder with a SKILL.md file at its root. It may also hold `references` and `assets` folders.

## Step 2: Make the ZIP for upload

A skill with one file, SKILL.md, can go up on its own. Each of the three skills here has several files, so use a ZIP.

1. Open the skill folder you picked in step 1.
2. Select everything inside it.
3. Right-click the selection and compress it into a ZIP file.
4. Open the ZIP and check that SKILL.md sits at the top, not inside another folder.

## Claude

You need an enterprise or other approved Claude account. Custom skills need code execution switched on.

If you are the organisation owner on Claude Enterprise:

1. Open Organisation settings.
2. Switch on "Code execution and file creation".
3. Switch on "Skills".

On a Team plan, skills are on by default.

Then upload the skill:

1. Open Claude.
2. Go to Customize, then Skills.
3. Select Upload a skill.
4. Choose the ZIP from step 2. A single SKILL.md file also works.

Skills don't sync across Claude surfaces (claude.ai, the API and Claude Code). Upload the skill on each one you use. Claude's own "record a skill" exists only in Cowork on Mac.

## Copilot Chat

This route also covers Word, Outlook and Teams, because you use the skill from Copilot Chat.

You need a Microsoft Copilot (Premium) licence. Microsoft's support page says Copilot Chat (Basic) users can't use skills. You also need permission to open Agents & Skills. Your admin may hide it.

To upload a skill:

1. Open Copilot Chat.
2. Open Agents & Skills.
3. Upload SKILL.md, or the ZIP from step 2 with SKILL.md at its top.

To build a skill in the chat instead:

1. Open Copilot Chat.
2. Open Agents & Skills.
3. Create a skill from a conversation. Paste your brief as the instruction.
4. Refine the skill in the builder.
5. Save it.
6. Test it on an example input.

## PowerPoint

This puts the skill in your own OneDrive. It is for your own use only.

1. In the app, go to Settings, then Manage plugins & skills, then Custom skills, then Create OneDrive folder. This makes a Skills folder in your personal OneDrive.
2. Put the skill folder inside it. For example: Skills/map-process-flow/SKILL.md.
3. Refresh in the app. Do this after every time you add or change a skill.
4. Choose the skill with + then Choose skills, or type @ and the skill name.

## Record a skill in PowerPoint

This makes a new skill from a task you do on screen. It works on Windows, Mac and iPad. It doesn't install the skill from this repository.

1. Start recording in Copilot in PowerPoint.
2. Do the task. Keep it under 10 minutes.
3. Stop the recording.
4. Review the skill it makes.

Voice is not recorded. Actions in other apps are not recorded, so add your intent to the skill text afterwards.

## Excel

This makes a new skill in Excel. It doesn't install the ZIP from step 2. Excel skills are English only. Microsoft says @skill-builder "may not be available for all customers".

1. Open Copilot in Excel.
2. Type @skill-builder.
3. Give it your instructions, earlier prompts, examples of finished work or a workflow.
4. Review the skill it makes.
5. Save it.

## Copilot Cowork

1. Open your OneDrive.
2. Open the Documents folder, then the Cowork folder, then the skills folder.
3. Put the skill folder inside it. For example: Documents/Cowork/skills/write-process-guide/SKILL.md.

Microsoft's own pages don't give this folder path. This location comes from a community source.

## Share a skill with your team

Skills in your OneDrive Skills folder are yours alone. To share one, ask your admin. There are two routes.

1. An admin uploads a packaged skill in the Microsoft 365 admin centre. The admin chooses who sees it.
2. A brand manager shares a skill through the Brand kit.

## Check it worked

The skill shows in the @ list or the skills picker. Then follow the quick start in the README for the skill you installed: [red-team-a-draft](../skills/red-team-a-draft/README.md), [map-process-flow](../skills/map-process-flow/README.md) or [write-process-guide](../skills/write-process-guide/README.md).

Menu names come from Microsoft's and Anthropic's help pages and change often. Your organisation's Microsoft account (its tenant) may show them differently.
