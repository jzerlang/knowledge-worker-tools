# Agent rules

These rules apply to every agent working in this repository.

Read `docs/build/SPRINTS.md` first, then continue from the first sprint not done. Terms (skill, brief, red team, sprint, ledger) are defined in `docs/build/CONTEXT.md`; use them as written.

A sprint is done when its packet's done-when line is met, the result is checked, and the commit is pushed to `main`.

## Git

- Push to `main`.
- Make one Conventional Commit per sprint (for example `feat(red-team-a-draft): ...` or `docs: ...`).

## Writing

- Use UK English in all prose.
- The audience is non-technical knowledge workers, so keep wording plain.
- Keep client and employer names out of every file in this repo.

## Safety

- Never put credentials, API keys, machine-local paths or internal URLs in any file.
- Stop and ask Julie before anything public, including publishing, making the repo public, or posting outside it.

## Skills

- Skills under `skills/` are copied unchanged unless Julie says otherwise.

## Tests

- Tests run offline. They must not need the network, credentials or live APIs.

## Planning

- Claim the paths you will edit in `docs/build/SPRINTS.md` before editing them.
- Only edit the rows and paths you have claimed.

## Where things live

The repository root holds only what a public visitor needs. Build scaffolding lives in `docs/build/`.

| Path | What it is |
| --- | --- |
| `README.md` | The front door for a public visitor. |
| `RECOMMENDED.md` | The full list of tools I recommend. |
| `docs/install.md` | Every install route, written out in full. |
| `docs/social-preview.png` | The social preview image, 1280x640. |
| `docs/build/SPRINTS.md` | The sprint ledger. Read this first. |
| `docs/build/CONTEXT.md` | Glossary of the build terms. |
| `docs/build/VOICE_NOTE.md` | My writing voice, as a working note. |
| `docs/build/voice-evidence.md` | Where each voice pattern comes from. |
| `docs/build/sprints/` | One report per sprint. |
| `skills/red-team-a-draft/` | The skill. The folder name must match `name` in its SKILL.md. |

