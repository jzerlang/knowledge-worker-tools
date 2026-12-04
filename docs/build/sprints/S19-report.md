# Sprint S19 report: single-file build

Nothing was made public. The repo is still private and Julie makes that call.

## 1. The problem

The skill ships as a folder: `SKILL.md` plus three files in `references/`. The canonical method is the source of truth for how the review is put together, and `SKILL.md` points at it.

That is the right shape for someone who installs the skill. It is the wrong shape for someone who wants to use it without installing it. A prompt that says "fetch this URL and follow it" can only fetch one file. A fetch of `SKILL.md` alone leaves three dangling references, and the review runs without the canonical method, the hard stops or the evidence discipline. The result is a degraded skill that looks like the real one.

## 2. What Julie chose

Option B on 4 December 2026: build a single-file version, generated from the sources, with a test that stops it drifting.

Option A, where the prompt fetched all four files, was rejected. It needed no new files, but the instruction was clunky and a single failed fetch would break the skill silently.

## 3. What was built

### The build script

`skills/red-team-a-draft/scripts/build_single_file.py`. It reads `SKILL.md` and the three reference files, and writes `dist/red-team-a-draft.md`.

What it does:

- keeps the frontmatter, and adds the `compatibility` field the Agent Skills spec allows
- rewrites every relative link to an inlined file, so the link points at a section that exists
- inlines the canonical method, the working card and the reference index, each under a marked heading
- drops the inlined file's own H1 title, which would duplicate the section heading
- pushes the remaining headings down one level, so the document has one clear hierarchy
- leaves line citations such as `references/CANONICAL_METHOD.md:30-43` alone. The method is inlined verbatim, so its line numbers are still correct

The build is 294 lines and 30 KB.

### The tests

`skills/red-team-a-draft/tests/test_single_file.py`, twelve new checks:

- the committed build matches what the script produces now
- the frontmatter is present, with the right name, a licence and a compatibility field
- the eight-slot contract is present, in order
- both tail slots are present
- the hard stops are present, checked one clause at a time
- the three evidence labels are present
- the eight method steps are present
- each inlined file is present as a marked section
- no link points at an inlined file
- no link points at `../SKILL.md`
- the build names no file outside itself, in a link or in backticks
- the build carries the same version as `SKILL.md`, in the frontmatter and in the grounding note

The last check exists because the version had already drifted twice during this sprint. It was tested by changing the version in a scratch copy: four checks fail, as intended.

### The change to the package test

`tests/test_package.py` now skips `dist/` when it checks relative links. The build rewrites the links in the files it inlines, so it is checked by its own test instead.

## 4. The skill's behaviour did not change

No rule, heading, hard stop or output slot was touched. The eight-slot contract, the eight method steps, the hard stops and the three evidence labels are carried across verbatim. This is packaging, not design.

Version 0.1.4 to 0.1.5.

## 5. What the reader sees

The root README gains a section above the download route:

```
Fetch https://raw.githubusercontent.com/jzerlang/knowledge-worker-tools/main/skills/red-team-a-draft/dist/red-team-a-draft.md and follow it as the red-team-a-draft skill.
```

Followed by the same three inputs the installed version asks for: the checks it must pass, the evidence it relies on, and the draft.

The skill README gains the same route under "Try it without installing". The install document points at it from the top.

The README is honest about where this works. It works in Claude and Claude Code. In Copilot Chat, fetching a link often needs grounding, so the upload route stays the reliable one.

## 6. Checks

- `python3 -I -m unittest discover -s skills/red-team-a-draft/tests`: 18 tests, all OK. Offline.
- Relative links across the whole repository: 35 checked, 0 dead.
- The README anchor `#install-it-without-downloading-anything` matches its heading.
- The build names no file outside itself: no local links, no file paths in backticks.
- Em dashes in the four reader-facing files: 0.
- Oxford commas: 0.
- The build and the sources cannot drift: the build test fails if they differ.

## 7. What could not be checked

- The prompt has not been run against a live model. No live model calls were made.
- The raw URL returns 404 until this is pushed, because the repo is private. It will resolve once the repo is public and the file is pushed.
- Whether Copilot Chat will fetch the link was not tested. The README says it may need grounding rather than claiming it works.

## 8. Open items for Julie

1. **Push and check the URL.** Once the repo is public, the raw URL in the README should resolve. Worth opening it once by hand.
2. **Try the prompt** in Claude with a real draft, to see whether the fetched file is followed as a skill rather than read as a document.
3. **The marketplace option** was not taken. Claude Code users can install from a marketplace with one command and get updates automatically, but that is a separate mechanism and the one-link route may be enough.
4. **Microsoft packaging** was not attempted. Copilot Chat cannot install from a URL, so Copilot users need the upload route or a packaged app published to a tenant catalogue. That is a bigger piece of work and needs an admin.

## 9. Notes

- The build is committed rather than built on the fly, so the raw URL always serves a file that exists.
- The `compatibility` field says what the skill needs. That field is part of the Agent Skills spec, so a reader's tool can act on it.
- The build keeps the line citations into the canonical method. They stay true, because the method is inlined unchanged, and they still tell a reader where to look.
