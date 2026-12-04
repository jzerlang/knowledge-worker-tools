# scripts/

This folder holds no code. `red-team-a-draft` is a
channel-agnostic review method whose output is a self-contained Markdown file
(`SKILL.md` and `references/` own the method and its eight-slot output contract).
There is no script here for an agent to run as part of a review.

## The single-file build

The skill ships as a folder: `SKILL.md` plus three files in `references/`. That
is the right shape for someone who installs the skill. It is the wrong shape
for someone who pastes a URL into a chat window and asks an AI tool to fetch it,
because a fetch of `SKILL.md` alone leaves the reference links dangling and the
review runs without the canonical method.

The build script lives at `skills/tools/build_single_file.py`, because it builds
every skill in the repository, not just this one. It writes
`dist/red-team-a-draft.md`, the single-file version of this skill.

The build inlines the canonical method, the working card and the reference index
into one file, and rewrites the links that pointed at them. The skill's
behaviour does not change: the eight-slot contract, the eight method steps, the
hard stops and the three evidence labels are carried across verbatim. Only the
packaging changes.

Run it from the repository root:

```
python3 skills/tools/build_single_file.py
```

It needs Python 3 and no internet. The shared build test at
`skills/tools/test_single_file.py` regenerates the
file and fails if it differs, so the build and the sources cannot drift apart.
## Where determinism evidence comes from

Determinism was checked during development, using a repeated-run protocol that
compared what each reviewing agent did first on identical input. That protocol
is not shipped with this skill, and this package makes no live model calls and
no network calls of any kind.

The protocol needs fresh agent sessions on identical input and a comparison of
the first tool or step taken across repetitions. A script inside a skill folder
cannot create fresh sessions, cannot load a skill by description the way a real
harness does, and cannot observe another agent's tool use. Building a fake
runner here would produce a vacuous pass and a false assurance. So we do not
build one.

## Honest limitation — there is no external trace mechanism

No external, per-run tool-use trace mechanism appears in any governed file, and
none exists today. The "first tool or step" reading is therefore recorded from
each reviewing agent's own tool log (a self-report), and a split between runs
is only meaningful when both the input and that trace are identical across
repetitions. Until a capturable trace and a named owner exist, a recorded split
is `unknown`, not a verified defect. This is stated plainly so no one mistakes
a self-report for a measured signal.

## Offline checks that DO ship with the package

Structure checks live in `tests/` and run with
`python3 -m unittest discover -s tests`. They are pure offline operations:

- frontmatter parses, the name matches the folder, the description is between
  20 and 1024 characters, and the YAML quoting is clean;
- relative Markdown links in this folder resolve;
- the canonical method (`references/CANONICAL_METHOD.md`) has its eight output
  slots present and in order (the R13 deterministic backing — a check of the
  source contract, **not** a claim that any reviewer's output is correct, and no
  detection of semantic softening);
- the eval file has seven well-formed cases, including a negative one;
- the single-file build matches what the build script produces, and carries the
  contract, the hard stops, the method steps and the evidence labels.

No external validator is invoked from these tests; they depend on nothing
outside this folder.
