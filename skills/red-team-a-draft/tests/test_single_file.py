"""Offline tests for the single-file build.

The build at `dist/red-team-a-draft.md` is generated from `SKILL.md` and the
three files in `references/`. These tests check three things:

* The committed build matches what the script produces right now. If it does
  not, the build is stale and someone changed a source without rebuilding.
* The build carries the whole method. The eight-slot contract, the eight
  method steps and the hard stops must all be present, because a fetch that
  misses them is a degraded skill.
* The build has no dangling links. Every reference to a file that was inlined
  must point at a section that exists in the build.

Standard library only. No network, no credentials, no live API calls.
"""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

FILE = Path(__file__).resolve()
ROOT = FILE.parents[1]                     # .../skills/red-team-a-draft

sys.path.insert(0, str(ROOT / "scripts"))
import build_single_file  # noqa: E402

OUTPUT = ROOT / "dist" / "red-team-a-draft.md"

# The eight output slots, verbatim from the canonical method's Output contract.
EIGHT_SLOTS = [
    "# <title>",
    "## Scope and evidence",
    "## Load-bearing assumptions",
    "## Attacks — cheapest concrete failure from the actual files",
    "## WHAT A MAP / CONSULT / PLAN THAT IGNORES THIS WILL GET WRONG",
    "## What is well-reasoned",
    "## What could not be assessed",
    "## Bottom line",
]
TAIL_SLOTS = ["## What is well-reasoned", "## What could not be assessed"]

# The hard stops, one marker per clause. All of them must survive the build.
HARD_STOP_MARKERS = [
    "no skill generation",
    "no router or orchestrator",
    "no evaluation of another repo's skills",
    "no memory read, write or delete",
]

# The three evidence labels.
EVIDENCE_LABELS = ["verified", "recommendation", "unknown"]


class SingleFileBuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not OUTPUT.is_file():
            raise unittest.SkipTest(
                "single-file build not present; run scripts/build_single_file.py"
            )
        cls.text = OUTPUT.read_text(encoding="utf-8")

    def test_build_is_current(self):
        """The committed build matches what the script produces now."""
        expected = build_single_file.build()
        self.assertEqual(
            self.text,
            expected,
            "dist/red-team-a-draft.md is stale. "
            "Run: python3 scripts/build_single_file.py",
        )

    def test_build_has_frontmatter(self):
        match = re.match(r"^---\n(.*?)\n---\n", self.text, re.S)
        self.assertIsNotNone(match, "build has no frontmatter block")
        front = match.group(1)
        name = re.search(r"(?m)^name:\s*(\S+)\s*$", front)
        self.assertIsNotNone(name, "build frontmatter has no name")
        self.assertEqual(name.group(1), "red-team-a-draft")
        self.assertIn("license:", front)
        self.assertIn("compatibility:", front)

    def test_build_carries_the_eight_slot_contract(self):
        """Every slot is present, in order. A build that loses one is broken."""
        pos = 0
        for slot in EIGHT_SLOTS:
            index = self.text.find(slot, pos)
            self.assertNotEqual(
                index, -1, f"build is missing the slot: {slot}"
            )
            pos = index

    def test_build_carries_both_tail_slots(self):
        """The two closing sections are required slots, never optional."""
        for tail in TAIL_SLOTS:
            self.assertIn(tail, self.text, f"build is missing the tail slot: {tail}")

    def test_build_carries_the_hard_stops(self):
        lowered = self.text.lower()
        for marker in HARD_STOP_MARKERS:
            self.assertIn(
                marker, lowered, f"build is missing a hard stop: {marker}"
            )

    def test_build_carries_the_evidence_labels(self):
        for label in EVIDENCE_LABELS:
            self.assertIn(label, self.text, f"build is missing the label: {label}")

    def test_build_carries_the_eight_method_steps(self):
        """Each of the eight method steps appears as a numbered step."""
        for number in range(1, 9):
            pattern = rf"(?m)^{number}\. \*\*"
            self.assertRegex(
                self.text,
                pattern,
                f"build is missing method step {number}",
            )

    def test_build_inlines_every_reference_file(self):
        """Each inlined source is present as a marked section."""
        for rel, label in build_single_file.INLINE_SOURCES:
            self.assertIn(
                f"## {label}", self.text, f"build is missing the section: {label}"
            )
            self.assertIn(
                f"<!-- INLINED: {label} ({rel}) -->",
                self.text,
                f"build is missing the marker for: {rel}",
            )

    def test_build_has_no_dangling_reference_links(self):
        """No markdown link points at a file that is not in the build.

        The three reference files are inlined, so a link to one of them would
        be dead. Links to files outside the package, such as the licence,
        are allowed to leave.
        """
        link = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")
        inlined = {
            "references/CANONICAL_METHOD.md",
            "references/CONTRACT_AND_HARD_STOPS.md",
            "references/README.md",
            "CANONICAL_METHOD.md",
            "CONTRACT_AND_HARD_STOPS.md",
        }
        for target in link.findall(self.text):
            if re.match(r"[a-z][a-z0-9+.-]*:", target):
                continue
            self.assertNotIn(
                target,
                inlined,
                f"build still links to an inlined file: {target}",
            )

    def test_build_has_no_dangling_skill_link(self):
        """A link back to SKILL.md would be dead in the inlined files."""
        link = re.compile(r"\[[^\]]*\]\(\.\./SKILL\.md\)")
        self.assertEqual(
            link.findall(self.text),
            [],
            "build still links to ../SKILL.md",
        )

    def test_build_points_at_nothing_outside_itself(self):
        """The build names no file that is not inside it.

        This is the check that makes the build usable from a single URL. If
        the build mentions a file in the package, whoever fetched it has no
        way to read that file.
        """
        # A markdown link to a local path.
        link = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")
        for target in link.findall(self.text):
            if re.match(r"[a-z][a-z0-9+.-]*:", target):
                continue          # an external link, which is fine
            self.fail(f"build links to a local file: {target}")

        # A file path written in backticks, such as `references/SOMETHING.md`.
        path = re.compile(r"`([A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+)`")
        for target in path.findall(self.text):
            self.fail(f"build names a file path: {target}")

    def test_build_version_matches_the_skill(self):
        """The build carries the same version as SKILL.md.

        The version appears in the frontmatter and again in the grounding
        note, so both are checked here. A build that quotes a stale version
        would tell a reader it is running something it is not.
        """
        source = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        match = re.search(r'(?m)^\s*version:\s*"([^"]+)"', source)
        self.assertIsNotNone(match, "SKILL.md frontmatter has no version")
        version = match.group(1)
        self.assertIn(
            f'version: "{version}"',
            self.text,
            f"build does not carry the skill version {version}",
        )
        self.assertIn(
            f"released skill v{version}",
            self.text,
            f"build does not name the released version v{version}",
        )


if __name__ == "__main__":
    unittest.main()
