"""Offline package tests for the released skill `red-team-a-draft`.

Standard library only — no network, no credentials, no third-party packages and
no live API calls. The common package-structure checks (frontmatter, name,
description, relative links) are re-checked here in a small form so the skill
folder stands alone; everything is resolved relative to this folder.

Two honesty notes, per the R7/R13 rulings in the governing red-team gates:

* The R13 deterministic backing below is a *structural check of the canonical
  method file* (`references/CANONICAL_METHOD.md`) — it asserts that the
  eight-slot contract exists in the source. It is NOT a claim that any reviewing
  agent's output always satisfies that contract, and it detects no semantic
  softening. No external validator is called.
* The canonical method and this package's own evals are checked
  unconditionally; nothing outside the skill folder is read.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

FILE = Path(__file__).resolve()
ROOT = FILE.parents[1]          # .../skills/red-team-a-draft
FOLDER_NAME = ROOT.name

MIN_EVALS = 6


# The eight output slots, verbatim from the canonical method's Output contract
# (references/CANONICAL_METHOD.md:34-41). Slot 1 is the H1 title; slots
# 2-8 are the seven required `## ` headings. Order matters (R13 structure check).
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
SEVEN_HEADINGS = EIGHT_SLOTS[1:]           # slots 2-8, all `## ` headings
TAIL_SLOTS = ["## What is well-reasoned", "## What could not be assessed"]
HARD_STOPS_HEADING = "## Hard stops"
HARD_STOPS_MARKERS = [
    "no skill generation",
    "no router or orchestrator",
    "no evaluation of another repo's skills",
]

CANONICAL_METHOD = ROOT / "references" / "CANONICAL_METHOD.md"
SKILL_FILE = ROOT / "SKILL.md"
EVALS_FILE = ROOT / "evals" / "evals.json"

REQUIRED_EVAL_FIELDS = {"id", "prompt", "expected_output", "assertions", "expected_skill"}


def ordered_find(text: str, needles):
    """Return increasing offsets if every needle appears in order, else None."""
    pos = 0
    hits = []
    for needle in needles:
        i = text.find(needle, pos)
        if i == -1:
            return None
        hits.append(i)
        pos = i + len(needle)
    return hits


class SkillPackageTests(unittest.TestCase):
    # --- canonical method: R13 deterministic structural backing -----------

    def test_canonical_method_has_eight_slots_in_order(self):
        """R13 backing: the canonical Output contract exists and is ordered.

        This asserts a property of the source method, NOT that a reviewer's
        output is correct, and detects no semantic softening.
        """
        self.assertTrue(CANONICAL_METHOD.is_file(), "canonical method file is missing")
        text = CANONICAL_METHOD.read_text(encoding="utf-8")
        self.assertIsNotNone(
            ordered_find(text, EIGHT_SLOTS),
            "canonical method is missing one or more of the eight output slots, "
            "or they are out of order",
        )

    def test_canonical_method_marks_tail_slots_required_and_has_hard_stops(self):
        self.assertTrue(CANONICAL_METHOD.is_file(), "canonical method file is missing")
        text = CANONICAL_METHOD.read_text(encoding="utf-8")
        for tail in TAIL_SLOTS:
            self.assertIn(tail, text, f"tail slot missing from canonical method: {tail}")
        self.assertEqual(text.count("*(required slot)*"), 2, "both tail slots must be marked required")
        self.assertIn(HARD_STOPS_HEADING, text, "canonical method has no Hard stops section")
        lowered = text.lower()
        for marker in HARD_STOPS_MARKERS:
            self.assertIn(marker, lowered, f"hard-stop term missing from canonical method: {marker}")

    # --- package structure (stdlib only, relative to this folder) ---------

    def test_frontmatter_name_and_description(self):
        text = SKILL_FILE.read_text(encoding="utf-8")
        match = re.match(r"---\n(.*?)\n---\n", text, re.S)
        self.assertIsNotNone(match, "SKILL.md has no frontmatter block")
        front = match.group(1)
        name = re.search(r"(?m)^name:\s*(\S+)\s*$", front)
        self.assertIsNotNone(name, "frontmatter has no name")
        self.assertEqual(name.group(1), FOLDER_NAME, "name must equal the folder name")
        desc = re.search(r'(?m)^description:\s*"(.*)"\s*$', front)
        self.assertIsNotNone(desc, "frontmatter has no quoted description")
        self.assertTrue(20 <= len(desc.group(1)) <= 1024, "description must be 20-1024 characters")

    def test_relative_markdown_links_resolve_inside_the_skill(self):
        link = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")
        for md in ROOT.rglob("*.md"):
            # dist/ holds the generated single-file build. It rewrites the
            # links in the files it inlines, so it is checked by
            # tests/test_single_file.py instead of by this check.
            if md.parent.name == "dist":
                continue
            for target in link.findall(md.read_text(encoding="utf-8")):
                if re.match(r"[a-z][a-z0-9+.-]*:", target):
                    continue
                resolved = (md.parent / target).resolve()
                self.assertTrue(resolved.exists(), f"{md.relative_to(ROOT)}: dead link {target}")
                self.assertTrue(
                    ROOT in resolved.parents or resolved == ROOT,
                    f"{md.relative_to(ROOT)}: link leaves the skill folder: {target}",
                )

    # --- evals schema (this slice's own file) -----------------------------

    def _load_evals(self):
        self.assertTrue(EVALS_FILE.is_file(), "evals/evals.json is missing")
        with EVALS_FILE.open(encoding="utf-8") as handle:
            return json.load(handle)

    def test_evals_schema_and_minimum_count(self):
        data = self._load_evals()
        self.assertEqual(data.get("skill_name"), FOLDER_NAME, "skill_name must equal the folder name")
        evals = data.get("evals")
        self.assertIsInstance(evals, list, "evals must be an array")
        self.assertGreaterEqual(len(evals), MIN_EVALS, f"need at least {MIN_EVALS} eval cases")
        for case in evals:
            self.assertTrue(REQUIRED_EVAL_FIELDS.issubset(case),
                            f"case {case.get('id', '?')} is missing required fields: "
                            f"{REQUIRED_EVAL_FIELDS - set(case)}")
            self.assertEqual(case["expected_skill"], FOLDER_NAME,
                             f"case {case['id']} has the wrong expected_skill")
            self.assertIsInstance(case["assertions"], list,
                                  f"case {case['id']} assertions must be a list")
            self.assertGreaterEqual(len(case["assertions"]), 1,
                                    f"case {case['id']} needs at least one assertion")

    def test_evals_include_required_branch_coverage(self):
        data = self._load_evals()
        ids = [case["id"] for case in data["evals"]]
        for marker in ("explicit", "implicit", "second-branch", "missing-input",
                       "uncertain-evidence", "negative"):
            self.assertTrue(any(marker in i for i in ids), f"no eval case covering {marker}")

        negative = [c for c in data["evals"] if "negative" in c["id"]]
        self.assertTrue(negative, "a negative case is required")
        decline_pattern = re.compile(r"does not invoke|must not fire|declines", re.I)
        self.assertTrue(
            any(decline_pattern.search(a) for a in negative[0]["assertions"]),
            "the negative case must assert that the skill does NOT fire",
        )


if __name__ == "__main__":
    unittest.main()
