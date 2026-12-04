# Sprint ledger

## Resume rule

A new session reads this file first and continues from the first sprint not done.

Note: the repo name is `knowledge-worker-tools` (Julie created it; the plan said `knowledge-worker-skills`).

Note: sprints S3 to S7 and S10 to S15 belong to the site repo and are tracked there, not here.

## Ledger

| Sprint | Goal | Status | Next step |
| --- | --- | --- | --- |
| S1 | Foundations | done | None |
| S2 | Copy red-team-a-draft skill byte for byte | done | Skill made self-contained at Julie's request (v0.1.3): method bundled, references rewritten, 6 tests pass. See docs/build/sprints/S02-report.md and the skill CHANGELOG |
| S3 | Belongs to site repo | not started | None in this repo |
| S4 | Belongs to site repo | not started | None in this repo |
| S5 | Belongs to site repo | not started | None in this repo |
| S6 | Belongs to site repo | not started | None in this repo |
| S7 | Belongs to site repo | not started | None in this repo |
| S8 | Voice note and Orwell skill | done | Voice note approved by Julie (docs/build/VOICE_NOTE.md, evidence in docs/build/voice-evidence.md). Orwell writing skill installed locally and kept out of the repo. Tell it: 'Use UK English. The style guide is docs/build/VOICE_NOTE.md' |
| S9 | Root README and skill README | drafted | Root README and skill README written in Julie's voice. Julie decided on 25 Nov 2026: no issues and no contributions, and the contribution guide is deleted; all install steps listed as verified by her. Julie to review before S16. Series website link added when live; public visibility is Julie's step |
| S10 | Belongs to site repo | not started | None in this repo |
| S11 | Belongs to site repo | not started | None in this repo |
| S12 | Belongs to site repo | not started | None in this repo |
| S13 | Belongs to site repo | not started | None in this repo |
| S14 | Belongs to site repo | not started | None in this repo |
| S15 | Belongs to site repo | not started | None in this repo |
| S16 | Final report | not started | Write the final report once S1 to S9 are done |
| S17 | Public-facing restructure for a public launch | done | Five-lens review, root cut to five entries, install split into docs/install.md, preview image added, build scaffolding moved to docs/build/, skill docs de-jargonised to v0.1.4. Tests 6/6. See docs/build/sprints/S17-report.md. Julie to upload the preview image and set the About field |
| S18 | Scrub the git history before going public | done | Squashed 15 commits into one clean commit, so the machine paths and the deleted contribution guide are no longer reachable. Force-pushed to origin/main. Backup bundle at /private/var/folders/.../kwtools-backup.bundle and the pre-scrub branch was deleted |
| S19 | Single-file build so a skill can be used from one URL | done | `dist/red-team-a-draft.md` built by `scripts/build_single_file.py`, 12 new tests, 18/18 pass. Skill behaviour unchanged, v0.1.5. See docs/build/sprints/S19-report.md. Julie to push, check the raw URL and try the prompt |
| S20 | Add map-process-flow and write-process-guide | done | Two skills added and scrubbed of internal paths, one-link route for all three, social preview reworked to be general, shared build test at skills/tools/. Tests: map 36, guide 35, red-team 6, shared 32. See docs/build/sprints/S20-report.md |
| S21 | Make the repository public and set its metadata | done | Public. About description, five topics and the social preview image set. Issues tab switched off to match the no-issues decision. See the S21 goal below |

## S20 goal

Add two more skills to the public repo: `map-process-flow` and `write-process-guide`.

Julie chose these two on 4 December 2026 from the seven in her private collection. They are process-work skills that senior knowledge workers would recognise as their own job. The two memory skills stay private, because they describe a personal memory system and cite research paths. `assess-automation-potential` was also left out: it was never formally promoted, and its own record says the design gate cleared a staged build only.

Every skill gets the same one-URL route, so nobody needs to download anything.

The social preview image is reworked to be general: the repository name, one line about the repository and the bolt mark. It does not name a skill, so more skills can be added later without redrawing it.

### About field

GitHub's About field holds one short description, a website and a topic. It is set in repo settings, not in a file. Set on 4 December 2026:

- **Description:** `Open-source skills for the work you already do. Three for Microsoft 365 Copilot and Claude: check a draft, map a process, write a guide.`
- **Topics:** `agent-skills`, `claude`, `copilot`, `knowledge-workers`, `skills`
- **Website:** empty until the series site is live.
- **Social preview:** set. The image is `docs/social-preview.png`, 1280x640.

### Repository features

The **Issues** tab is switched off, which matches the decision of 25 November 2026 that there are no issues and no contributions. No public file invites an issue or a contribution, so nothing in the repository points a reader to a tab that is not there. To switch it back on: `gh api --method PATCH repos/jzerlang/knowledge-worker-tools -F has_issues=true`.

Wiki and Discussions are off. Projects is on, which needs no action.

## S21 goal

Make the repository public and set its metadata. Done on 4 December 2026.

Julie made the repository public. The About description, the topics and the social preview image are in place. The Issues tab was switched off to match the standing decision that the repository takes no issues and no contributions.

The content was checked before the repository went public: no employer name, no client names, no credentials, no internal URLs, no machine-local paths and no internal development vocabulary. The git history was squashed to one commit in S18, so the old paths and the deleted contribution guide are no longer reachable.


## S19 goal

Let someone use the skill by copying one URL and asking their AI tool to fetch it. No download, no ZIP, no install.

The skill is a folder, not a file. `SKILL.md` points at three files in `references/`, and the canonical method is the source of truth for how the review is put together. A prompt that fetches only `SKILL.md` gives a degraded skill with no method and no hard stops.

So the sprint builds a single-file version: the method, the working card and the reference index inlined into one `SKILL.md`. It is generated from the source files by a script, and a test fails if the generated file drifts from them.

Julie chose option B on 4 December 2026. The skill's behaviour must not change: the eight-slot contract, the eight method steps, the hard stops and the three evidence labels stay exactly as they are. This is packaging, not design.


## S17 goal

Make the repo read well to a public visitor while keeping the skill itself byte-identical in behaviour. The public root should hold a README, a licence, a recommended list, a docs folder and the skill. Build scaffolding moves to `docs/build/`.

Julie approved the restructure on 4 December 2026, after a five-lens review: first impression, clutter audit, public-launch risk, voice and style, and README structure.

## S18 goal

Scrub the git history so the machine paths and the deleted contribution guide are no longer reachable. Squashed all 15 commits into one clean commit, then force-pushed to `origin/main`.

Julie chose the squash on 4 December 2026. A backup bundle was written first, to a temp folder outside the repository, and the pre-scrub branch was deleted afterwards.

Verified after the push: the remote holds one commit, and a grep across every reachable blob finds no employer name, no machine paths, no contribution wording and no internal development vocabulary.


## Decisions from Julie

- Licence line (README and site): "MIT licence. Free to use and change. If it helps you, help someone else." The LICENSE file stays standard MIT.
- The site links to this repo with a GitHub icon, so readers can read the skill before downloading. The repo is made public before release, by Julie, after the scrub check in S16. Nothing is made public before then.
- S9 styling scope: README layout and badges, a social preview image, deferred: it will be made alongside the LinkedIn carousel (out of scope for this build), at 1280x640 and uploaded by Julie in repo settings, a pay-it-forward section, and a link back to the website once it has a URL.
- Recommended list: short list in the README, full list in RECOMMENDED.md. Julie populates it over time. Seeded with Matt Pocock's skills only (25 Nov 2026).
