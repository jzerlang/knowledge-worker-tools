"""Offline tests for the single-file build of every skill in this repository.

Each skill ships as a folder: `SKILL.md` plus files in `references/`. That is
the right shape for someone who installs the skill and the wrong shape for
someone who wants to use it without installing, because a prompt that fetches
one URL can only fetch one file. The build script in this folder,
`build_single_file.py`, inlines the reference files into one self-contained
file per skill, at `skills/<name>/dist/<name>.md`.

What these tests establish:

* the committed build is exactly what the script produces now, so the build
  and the sources cannot drift apart;
* the build carries its own frontmatter, with the folder name and a licence;
* every file in `references/` is inlined as a marked section;
* the build names no file the reader cannot open, in a link or in backticks;
* the build carries the same version as the skill's own `SKILL.md`;
* the heading outline stays shallow enough to read.

What these tests do NOT establish:

* that a fetched build behaves like the installed skill in a live model. No
  model is called here and no network call is made;
* that the wording of the inlined files is right. The build copies the
  sources, so a wrong sentence stays wrong;
* that the skills are any good. The evals in each skill folder cover that.

Standard library only: no network, no credentials, no third-party packages.
The tests read this repository and write nothing.
"""

from __future__ import annotations

import importlib.util
import re
import sys
import unittest
from pathlib import Path

FILE = Path(__file__).resolve()
ROOT = FILE.parents[2]                       # .../knowledge-worker-tools
SKILLS_DIR = ROOT / "skills"
BUILD_SCRIPT = SKILLS_DIR / "tools" / "build_single_file.py"

# The command that rebuilds every skill.
REBUILD_COMMAND = "python3 skills/tools/build_single_file.py"

# The banner that marks the start of an inlined file. It is written out here
# rather than taken from the build script, so the format is pinned by this
# test and not just by the code under test.
MARKER = "<!-- INLINED: {label} ({rel}) -->"

# A markdown link target that names a web address rather than a local file.
URL_SCHEME = re.compile(r"[a-z][a-z0-9+.-]*:")

# A markdown link in the inline form.
MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")

# A run of text between backticks.
BACKTICK = re.compile(r"`([^`\n]+)`")

# A backticked token that reads as a path to a file, such as `research/foo.md`
# or `scripts/README.md`. The token has to end in the file extension, so a
# line citation such as `references/METHOD.md:30-43` does not match it.
FILE_PATH = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_./-]*\.[A-Za-z0-9]+")

# A citation into a reference file, such as `references/METHOD.md:30-43`.
CITATION = re.compile(r"references/[A-Za-z0-9_.-]+\.md")

# The release note a skill may carry, such as `released skill v0.1.5`.
RELEASE_PHRASE = re.compile(r"released skill v[0-9]+(?:\.[0-9]+)+")

# A markdown heading, captured by its hash marks.
HEADING = re.compile(r"(?m)^(#{1,6})[ \t]")

# The YAML frontmatter block at the top of a markdown file.
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)

# The deepest heading a build may hold. The build demotes the headings of an
# inlined file by one level, and the deepest heading in the sources is level
# 3, so level 4 is the deepest a build can carry.
MAX_HEADING_DEPTH = 4


def load_build_script():
    """Load the build script by path, so the tests run from any directory."""
    spec = importlib.util.spec_from_file_location(
        "build_single_file", BUILD_SCRIPT
    )
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load the build script at {BUILD_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


build = load_build_script()


def read(path: Path) -> str:
    """Read a text file."""
    return path.read_text(encoding="utf-8")


def frontmatter(text: str) -> str:
    """Return the frontmatter block of a markdown file, or an empty string."""
    match = FRONTMATTER.match(text)
    return match.group(1) if match else ""


def field(block: str, name: str) -> str:
    """Return one top-level frontmatter value, without its quotes."""
    match = re.search(rf"(?m)^{re.escape(name)}:\s*(.+?)\s*$", block)
    if not match:
        return ""
    return match.group(1).strip().strip("\"'")


def nested_field(block: str, parent: str, child: str) -> str:
    """Return a value from a nested frontmatter block, such as a version."""
    outer = re.search(rf"(?m)^{re.escape(parent)}:\s*\n((?:[ \t]+.*\n?)+)", block)
    if not outer:
        return ""
    match = re.search(
        rf"(?m)^\s+{re.escape(child)}:\s*(.+?)\s*$", outer.group(1)
    )
    if not match:
        return ""
    return match.group(1).strip().strip("\"'")


def without_code_fences(text: str) -> str:
    """Return the text with the fenced code blocks removed."""
    out = []
    in_fence = False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return "\n".join(out)


def first_difference(written: str, expected: str) -> str:
    """Describe the first line where two builds differ."""
    written_lines = written.splitlines()
    expected_lines = expected.splitlines()
    for number, (left, right) in enumerate(zip(written_lines, expected_lines), 1):
        if left != right:
            return (
                f"first difference at line {number}\n"
                f"  committed: {left}\n"
                f"  expected:  {right}"
            )
    return (
        f"the committed build has {len(written_lines)} lines and the "
        f"expected build has {len(expected_lines)} lines"
    )


def class_name(skill: str) -> str:
    """Turn a skill folder name into a test class name."""
    return "".join(part.capitalize() for part in skill.split("-")) + "BuildTests"


class SkillBuildChecks:
    """The checks, run once for each skill in the build script's list.

    This is a mixin rather than a test case, so the loader does not collect
    it on its own. `load_tests` below turns it into one test case per skill,
    which means a skill added to the list is covered at once.
    """

    skill_name = ""

    def setUp(self):
        self.skill_root = SKILLS_DIR / self.skill_name
        self.skill_file = self.skill_root / "SKILL.md"
        self.build_file = build.output_path(self.skill_root)
        self.committed = read(self.build_file) if self.build_file.is_file() else ""
        self.built = build.build_skill(self.skill_root)

    def test_committed_build_matches_the_script(self):
        """The committed build is what the script produces right now.

        This is the anti-drift check. When it fails, run
        `python3 skills/tools/build_single_file.py` and commit the result.
        """
        self.assertTrue(
            self.build_file.is_file(),
            f"there is no build at {self.build_file}",
        )
        if self.committed != self.built:
            self.fail(
                "the committed build differs from what the script produces "
                f"now. Run `{REBUILD_COMMAND}` and commit the result.\n"
                + first_difference(self.committed, self.built)
            )

    def test_frontmatter_names_the_skill_and_carries_a_licence(self):
        """The build has frontmatter, with the folder name and a licence."""
        block = frontmatter(self.committed)
        self.assertTrue(block, "the build has no frontmatter block")
        self.assertEqual(
            field(block, "name"),
            self.skill_name,
            "the frontmatter name must equal the folder name",
        )
        self.assertTrue(
            field(block, "license"),
            "the frontmatter has no licence field",
        )

    def test_every_reference_file_is_inlined_as_a_marked_section(self):
        """Each file in `references/` is inlined as a marked section."""
        sources = build.collect_sources(self.skill_root)
        self.assertTrue(sources, "the skill folder has no reference files")
        for rel, label in sources:
            marker = MARKER.format(label=label, rel=rel)
            with self.subTest(file=rel):
                self.assertIn(
                    marker,
                    self.committed,
                    f"the build has no marked section for {rel}",
                )
                self.assertIn(
                    f"{marker}\n\n## {label}",
                    self.committed,
                    f"the marked section for {rel} has no heading",
                )
        markers = re.findall(r"<!-- INLINED:.*?-->", self.committed)
        self.assertEqual(
            len(markers),
            len(sources),
            "the build does not carry one marked section per reference file",
        )

    def test_the_section_labels_match_the_reference_names(self):
        """Each marked section carries the label the script gives the file."""
        sources = dict(build.collect_sources(self.skill_root))
        found = re.findall(r"<!-- INLINED: (.+?) \((.+?)\) -->", self.committed)
        for label, rel in found:
            with self.subTest(file=rel):
                self.assertIn(
                    rel, sources, "the build inlines a file that is not there"
                )
                self.assertEqual(
                    label,
                    build.reference_label(rel),
                    "the section label does not match the file name",
                )

    def test_no_link_points_at_a_local_file(self):
        """The build holds no link to a file the reader cannot fetch.

        A link to a web address is fine. A link to a local file is not,
        because the single-file build is the only thing the reader has. A
        link to a place inside the same file is fine, so it stays.
        """
        local = [
            target
            for target in MARKDOWN_LINK.findall(self.committed)
            if not URL_SCHEME.match(target) and not target.startswith("#")
        ]
        self.assertEqual(
            local, [], f"the build links to local files: {local}"
        )

    def test_no_file_path_is_named_in_backticks(self):
        """The build names no file the reader cannot open.

        A path such as `research/foo.md` or `scripts/README.md` points at
        something outside the build, so it must not survive. A line citation
        such as `references/METHOD.md:30-43` is allowed, because the file is
        inlined in the build and its line numbers still point at the right
        text.
        """
        paths = sorted(
            {
                token
                for token in BACKTICK.findall(self.committed)
                if FILE_PATH.fullmatch(token)
            }
        )
        self.assertEqual(
            paths,
            [],
            f"the build names files the reader cannot open: {paths}",
        )

    def test_line_citations_point_at_files_the_build_inlines(self):
        """A citation in the build points at a file the build carries."""
        inlined = {rel for rel, _ in build.collect_sources(self.skill_root)}
        for rel in sorted(set(CITATION.findall(self.committed))):
            with self.subTest(file=rel):
                self.assertIn(
                    rel,
                    inlined,
                    "the build cites a file it does not inline",
                )

    def test_the_build_carries_the_same_version_as_the_skill(self):
        """The build and `SKILL.md` agree about the version.

        The build also keeps the release note, when the skill carries one.
        """
        skill_text = read(self.skill_file)
        version = nested_field(frontmatter(skill_text), "metadata", "version")
        self.assertTrue(version, "SKILL.md has no metadata.version")
        self.assertEqual(
            nested_field(frontmatter(self.committed), "metadata", "version"),
            version,
            "the build and SKILL.md disagree about the version",
        )
        for phrase in sorted(set(RELEASE_PHRASE.findall(skill_text))):
            with self.subTest(phrase=phrase):
                self.assertIn(
                    phrase,
                    self.committed,
                    "the build has lost the release note from SKILL.md",
                )
                self.assertEqual(
                    phrase,
                    f"released skill v{version}",
                    "the release note in SKILL.md names a different version "
                    "from metadata.version",
                )

    def test_the_heading_outline_stays_shallow(self):
        """The build has one title at most and no heading deeper than level 4.

        The build demotes the headings of an inlined file by one level. The
        deepest heading in the sources is level 3, so level 4 is the deepest
        a build can carry.
        """
        headings = HEADING.findall(without_code_fences(self.committed))
        titles = [hashes for hashes in headings if len(hashes) == 1]
        self.assertLessEqual(
            len(titles),
            1,
            f"the build has {len(titles)} H1 headings, so it has more than one "
            "title",
        )
        for hashes in headings:
            self.assertLessEqual(
                len(hashes),
                MAX_HEADING_DEPTH,
                f"the build has a heading deeper than level {MAX_HEADING_DEPTH}",
            )

    def test_the_skill_headings_are_all_in_the_build(self):
        """The build keeps the headings the skill instructions carry."""
        skill_text = read(self.skill_file)
        headings = HEADING.findall(without_code_fences(skill_text))
        for heading in re.findall(r"(?m)^#{1,6}[ \t].*$", skill_text):
            with self.subTest(heading=heading[:60]):
                self.assertIn(
                    heading,
                    self.committed,
                    "the build has lost a heading from SKILL.md",
                )
        self.assertTrue(headings, "SKILL.md has no headings")


class BuildToolTests(unittest.TestCase):
    """Checks on the build tool itself."""

    def test_every_skill_folder_is_in_the_build_list(self):
        """Each skill folder on disk is in the build script's list.

        A skill left out of the list would never be built and no other test
        would notice.
        """
        on_disk = sorted(
            path.name
            for path in SKILLS_DIR.iterdir()
            if path.is_dir() and (path / "SKILL.md").is_file()
        )
        self.assertEqual(on_disk, sorted(build.SKILL_NAMES))

    def test_the_build_script_is_next_to_this_test(self):
        """The build script and this test sit in the same folder."""
        self.assertTrue(BUILD_SCRIPT.is_file(), f"no build script at {BUILD_SCRIPT}")
        self.assertEqual(BUILD_SCRIPT.parent, FILE.parent)


def load_tests(loader, tests, pattern):
    """Build one test case per skill, so a new skill is covered at once."""
    for name in build.SKILL_NAMES:
        case = type(
            class_name(name),
            (SkillBuildChecks, unittest.TestCase),
            {"skill_name": name},
        )
        tests.addTests(loader.loadTestsFromTestCase(case))
    return tests


if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromModule(sys.modules[__name__])
    outcome = unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(0 if outcome.wasSuccessful() else 1)
