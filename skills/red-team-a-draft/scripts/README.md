# scripts/ — no executable harness in this folder

This folder is intentionally empty of executable code. `red-team-a-draft` is a
channel-agnostic review method whose output is a self-contained Markdown file
(`SKILL.md` and `references/` own the method and its eight-slot output contract).
There is nothing here for an agent to run as part of the skill.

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

Structure checks live in `tests/test_package.py` and run with
`python3 -m unittest discover -s tests`. They are pure offline operations:

- frontmatter parses, the name matches the folder, the description is between
  20 and 1024 characters, and the YAML quoting is clean;
- relative Markdown links in this folder resolve;
- the canonical method (`references/CANONICAL_METHOD.md`) has its eight output
  slots present and in order (the R13 deterministic backing — a check of the
  source contract, **not** a claim that any reviewer's output is correct, and no
  detection of semantic softening);
- the eval file has seven well-formed cases, including a negative one.

No external validator is invoked from these tests; they depend on nothing
outside this folder.
