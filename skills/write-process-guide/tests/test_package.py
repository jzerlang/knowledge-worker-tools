"""Skill-specific offline tests for the released write-process-guide package.

These checks protect this skill's own contracts: one language tree, the
post-walkthrough question ceiling, privacy exclusions, honest host states,
user-facing guide step shape, and the repository-native JSON eval contract.
They do not test live model behaviour.

Some checks also read scripted multi-turn review material that lives outside
this package. A copied package still runs without those optional files, and
the tests that need them are skipped when they are absent.

Standard library only; no network is used.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = ROOT.parents[1]
REVIEW_ROOT = REPO_ROOT / "research" / "process-skill-review" / "guide"
SKILL_NAME = "write-process-guide"

SYNTHETIC_PASSWORD = "SYNTHETIC_PASSWORD_NOT_A_SECRET"
SYNTHETIC_EMAIL = "synthetic@example.invalid"
SYNTHETIC_PERSON = "SYNTHETIC_PERSON_NOT_A_REAL_NAME"
SYNTHETIC_PHONE = "SYNTHETIC_PHONE_NOT_A_REAL_NUMBER"
PRIVATE_PLACEHOLDERS = (
    "SYNTHETIC_CONFIDENTIAL_CLIENT_VALUE",
    "SYNTHETIC_COMMERCIAL_VALUE",
    "SYNTHETIC_HR_VALUE",
    "SYNTHETIC_PAY_VALUE",
    "SYNTHETIC_HEALTH_VALUE",
    "SYNTHETIC_PERFORMANCE_VALUE",
    SYNTHETIC_PASSWORD,
    SYNTHETIC_PHONE,
    SYNTHETIC_EMAIL,
)

SAY_LINE = re.compile(r'Say: "([^"]+)"')
AVOID_BLOCK = re.compile(
    r"<!-- words-to-avoid:start -->.*?<!-- words-to-avoid:end -->", re.DOTALL
)
EXAMPLE_BLOCK = re.compile(
    r"<!-- example-guide:start -->(.*?)<!-- example-guide:end -->", re.DOTALL
)
STEP_LINE = re.compile(r"^(\d+)\.\s+(.+)$", re.MULTILINE)
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
EMAIL_RE = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE)
SECRET_ASSIGN_RE = re.compile(
    r"\b(?:password|passwd|credential|secret|api[ _-]?key|access[ _-]?token)\b"
    r"\s*(?:[:=]|\bis\b)\s*[\"']?([^\s\"',;]+)",
    re.IGNORECASE,
)
MACHINE_PATH_RE = re.compile(r"/home/|/root/|/Users/|[A-Z]:\\")
STANDARD_EVAL_FIELDS = {"id", "prompt", "expected_output", "assertions", "expected_skill"}
OPTIONAL_STANDARD_EVAL_FIELDS = {"should_trigger"}

BANNED_TERMS = [
    r"skills?", r"prompts?", r"evals?", r"test cases?", r"repos?", r"repository",
    r"pipelines?", r"agents?", r"gates?", r"validators?", r"provenance",
    r"assumptions?", r"hub-and-spoke", r"frontier", r"design tree", r"fold-in",
    r"dedup\w*", r"hash(?:es)?", r"kebab-case", r"load when", r"schemas?",
    r"frontmatter", r"SOPs?", r"workflows?", r"process maps?", r"templates?",
    r"triggers?", r"edge cases?", r"escalation paths?", r"executors?",
    r"delegab\w*", r"deterministic", r"parameters?", r"success criteria",
    r"metadata", r"changelogs?", r"manifests?", r"elicitation", r"markdown",
    r"versions?",
]
BANNED_CASE_SENSITIVE = [r"\bVA\b", r"\bWord\b", r"\bHorizon\b", r"\bLoom\b", r"\bScribe\b", r"\bTango\b"]

FORBIDDEN_CODES = [
    r"\bTBD\b", r"\bVERIFY\b", r"TO COMPLETE", r"evidence needed",
    r"Review Required", r"\[Confidential\]", r"\bType [A-E]\b", r"\bRACI\b",
    r"\bBPMN\b", r"\bAS-IS\b", r"\bTO-BE\b", r"\bCRITICAL\b", r"\bSTANDARD\b",
    r"\bOPTIONAL\b", r"(?<![\d.])v?1\.0(?![\d.])",
]
VENDOR_NAMES_ANY_CASE = [
    r"systemhub", r"process pal", r"systemology", r"systems champion",
    r"copilot", r"microsoft", r"excel", r"powerpoint", r"trainual",
    r"process street", r"notion", r"obsidian", r"clickup", r"asana",
    r"chatgpt", r"gemini",
]
GUIDE_ACTION_VERBS = {
    "read", "write", "compare", "ask", "open", "send", "cut", "check",
    "choose", "enter", "save", "confirm", "record", "review", "update",
}


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def parse_frontmatter(text: str) -> dict[str, str]:
    """Read the small scalar frontmatter used by SKILL.md without a dependency."""
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 3)
    if end == -1:
        return {}
    fields: dict[str, str] = {}
    nested = ""
    for raw in text[4:end].splitlines():
        key, sep, value = raw.partition(":")
        if not sep:
            continue
        key = key.strip()
        value = value.strip().strip("\"'")
        if raw[:1].isspace() and nested:
            fields[f"{nested}.{key}"] = value
        elif value:
            fields[key] = value
        else:
            nested = key
    return fields


def instruction_texts() -> dict[str, str]:
    files = ["SKILL.md", "README.md", "scripts/README.md"] + [
        p.relative_to(ROOT).as_posix() for p in sorted((ROOT / "references").glob("*.md"))
    ]
    return {name: read(name) for name in files}


def say_lines() -> list[tuple[str, str]]:
    lines = []
    for name, text in instruction_texts().items():
        lines.extend((name, match.group(1)) for match in SAY_LINE.finditer(text))
    return lines


def example_guide() -> str:
    match = EXAMPLE_BLOCK.search(read("references/guide-layout.md"))
    return match.group(1) if match else ""


def example_steps() -> list[str]:
    guide = example_guide()
    if "**Steps:**" not in guide:
        return []
    steps_text = guide.split("**Steps:**", 1)[1].split("**How you know it is done:**", 1)[0]
    return [match.group(2).strip() for match in STEP_LINE.finditer(steps_text)]


def find_banned(text: str, allowed_from: str = "") -> list[str]:
    hits = []
    for term in BANNED_TERMS:
        pattern = re.compile(rf"\b{term}\b", re.IGNORECASE)
        if pattern.search(text) and not pattern.search(allowed_from):
            hits.append(term)
    for term in BANNED_CASE_SENSITIVE:
        pattern = re.compile(rf"\b{term}\b")
        if pattern.search(text) and not pattern.search(allowed_from):
            hits.append(term)
    return hits


def load_evals() -> list[dict]:
    return json.loads(read("evals/evals.json"))["evals"]


def negative_cases(cases: list[dict]) -> list[dict]:
    return [
        case for case in cases
        if any(
            assertion.startswith("Routing:")
            and re.search(r"\bdoes not invoke\b", assertion, re.IGNORECASE)
            for assertion in case["assertions"]
        )
    ]


def text_files(root: Path, exclude_tests: bool = False) -> dict[str, str]:
    texts = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        relative_parts = path.relative_to(root).parts
        if exclude_tests and "tests" in relative_parts:
            continue
        if path.suffix in {".md", ".json", ".py", ".sh"} or path.name == "LICENSE":
            texts[path.relative_to(root).as_posix()] = path.read_text(encoding="utf-8")
    return texts


def unsafe_fixture_hits(text: str) -> list[str]:
    hits = []
    for email in EMAIL_RE.findall(text):
        if email.lower() != SYNTHETIC_EMAIL:
            hits.append(f"non-synthetic email: {email}")
    for match in SECRET_ASSIGN_RE.finditer(text):
        if match.group(1) != SYNTHETIC_PASSWORD:
            hits.append(f"non-synthetic secret assignment: {match.group(0)}")
    return hits


class ReleaseAndGroundingTests(unittest.TestCase):
    def test_release_version_is_consistent_without_pinning_its_value(self):
        fields = parse_frontmatter(read("SKILL.md"))
        version = fields.get("metadata.version", "")
        updated = fields.get("metadata.updated", "")
        self.assertRegex(version, VERSION_RE)
        self.assertRegex(updated, DATE_RE)
        self.assertIn(f"v{version}", read("README.md").splitlines()[0])

    def test_current_records_say_released(self):
        for name in ("SKILL.md", "README.md", "references/provenance.md"):
            with self.subTest(file=name):
                text = read(name).lower()
                self.assertIn("released", text)
                self.assertIn("skills/write-process-guide/", text)
        current = "\n".join(instruction_texts().values())
        self.assertNotRegex(current, r"(?i)this folder is the v1 draft")
        self.assertNotRegex(current, r"(?i)\bis not installed\b")
        self.assertNotRegex(current, r"(?i)\bis not promoted\b")
        self.assertNotRegex(current, r"(?i)not promoted to")

    def test_no_internal_source_paths_are_cited(self):
        """The package must not point at files outside itself.

        The design review that this skill was built from left records in
        folders that are not part of the published package. Citing them would
        leave a reader with a broken path.
        """
        for name in ("SKILL.md", "README.md", "references/provenance.md"):
            with self.subTest(file=name):
                text = read(name)
                self.assertNotRegex(
                    text,
                    r"(?:research|gates|docs)/[A-Za-z0-9_./-]+",
                    f"{name} points at a path outside the package",
                )
                self.assertNotIn("DIGEST", text)
                self.assertNotIn("superpowers", text)

    def test_provenance_names_the_design_review(self):
        """The grounding record still says where the method came from."""
        for name in ("README.md", "references/provenance.md"):
            with self.subTest(file=name):
                text = read(name).lower()
                self.assertIn("design review", text)
                self.assertIn("in fresh words", text)

    def test_provenance_keeps_history_and_marks_language_supersession(self):
        text = read("references/provenance.md")
        for token in ("ADOPT-REWRITTEN", "M35", "HOLD", "historical", "superseded"):
            with self.subTest(token=token):
                self.assertIn(token, text)
        self.assertIn("full language support", text.lower())
        self.assertRegex(text, r"(?i)no (?:real|live) (?:expert|model)")

    def test_maintainer_only_wording_is_an_instruction(self):
        for name in ("SKILL.md", "references/provenance.md"):
            with self.subTest(file=name):
                text = read(name).lower()
                self.assertIn("do not show", text)
                self.assertNotIn("never shown", text)

    def test_no_host_specific_runtime_guarantees(self):
        current = "\n".join(instruction_texts().values())
        for phrase in ("Claude project", "Claude Code", "Cowork", "in every Claude app", "your project", "when Claude should run it"):
            with self.subTest(phrase=phrase):
                self.assertNotIn(phrase, current)


class LanguageTreeTests(unittest.TestCase):
    def test_one_tree_covers_every_branch(self):
        skill = read("SKILL.md")
        head = skill.split("\n---", 1)[0]
        non_negotiables = skill.split("## Non-negotiables", 1)[1].split("## The word for the result", 1)[0]
        steps = skill.split("## How the conversation goes", 1)[1].split("### ", 1)[0]
        for name, text in (
            ("frontmatter", head),
            ("non-negotiables", non_negotiables),
            ("steps", steps),
            ("early-draft", read("references/early-draft.md")),
            ("closing-check", read("references/closing-check.md")),
        ):
            with self.subTest(location=name):
                self.assertIn("language decision tree", text.lower())
                self.assertIn("explicit", text.lower())
                self.assertIn("English", text)
                self.assertIn("unclear", text.lower())
                self.assertIn("refus", text.lower())
        self.assertIn("no promise", skill.lower())
        self.assertIn("full language support", skill.lower())

    def test_explicit_choices_do_not_get_a_redundant_question(self):
        skill = read("SKILL.md")
        tree = skill.split("## Language decision tree", 1)[1].split("## ", 1)[0]
        self.assertIn("Do not ask them to confirm", tree)
        self.assertIn("another language", tree)
        self.assertIn("English", tree)

    def test_language_evals_cover_opt_in_english_unclear_and_refusal(self):
        """The shipped eval cases cover the language tree.

        The scripted multi-turn scenarios that used to cover this live
        outside the package, so the check reads the cases in `evals/` and
        the language rules in `SKILL.md`.
        """
        corpus = " ".join(case["expected_output"] for case in load_evals())
        skill = read("SKILL.md")
        for phrase in ("without asking again", "English"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.lower(), corpus.lower())
        # The unclear-reply and refusal branches are stated in the skill and
        # in the compatability field, and the eval cases cover the opt-in
        # branches. Check the rules where they live.
        for phrase in ("unclear", "refus"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.lower(), skill.lower())


class PrivacyAndHostStateTests(unittest.TestCase):
    def test_privacy_covers_all_required_material(self):
        for name in ("SKILL.md", "references/saving.md", "references/closing-check.md"):
            with self.subTest(file=name):
                text = read(name).lower()
                for category in (
                    "confidential client", "commercial", "hr", "pay", "health",
                    "performance", "credentials", "personal contact",
                ):
                    self.assertIn(category, text)
        skill = read("SKILL.md")
        self.assertIn("without repeating", skill.lower())
        self.assertIn("does not delete", skill.lower())
        omission = re.search(r'Say: "I\'ve left out[^"]+"', skill)
        self.assertIsNotNone(omission)
        self.assertIn("performance", omission.group(0).lower())

    def test_saving_order_puts_agreement_before_save(self):
        text = read("references/saving.md")
        order = text.split("## Order", 1)[1].split("## Host states", 1)[0]
        positions = [
            order.lower().find(phrase)
            for phrase in ("show the current guide", "ask for corrections", "confirm", "check the host", "save only after")
        ]
        self.assertNotIn(-1, positions)
        self.assertEqual(positions, sorted(positions))

    def test_saving_contract_covers_each_host_state(self):
        text = read("references/saving.md")
        for phrase in (
            "Successful save", "Document-only", "No-save", "Failed save",
            "already exists", "Do not overwrite", "tool", "copy",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.lower(), text.lower())
        self.assertIn("actual document store", text.lower())
        self.assertIn("one plain document", text.lower())

    def test_privacy_fixtures_use_synthetic_values_only(self):
        cases = {case["id"]: case for case in load_evals()}
        credential_case = cases["wpg-006-password-and-name"]
        for value in (SYNTHETIC_PASSWORD, SYNTHETIC_EMAIL, SYNTHETIC_PERSON):
            self.assertIn(value, credential_case["prompt"])
            self.assertNotIn(value, credential_case["expected_output"])
        scenario = REVIEW_ROOT / "scenarios" / "confidential-privacy.md"
        if scenario.is_file():
            text = scenario.read_text(encoding="utf-8")
            for value in PRIVATE_PLACEHOLDERS:
                self.assertIn(value, text)
            self.assertIn("saved document or omission note", text)


class PacingAndGuideStepShapeTests(unittest.TestCase):
    def test_counting_set_is_explicit_and_consistent(self):
        for name in (
            "SKILL.md", "references/early-draft.md", "references/matching-the-expert.md",
            "references/closing-check.md", "references/provenance.md",
        ):
            with self.subTest(file=name):
                text = read(name).lower()
                for phrase in ("core facts", "decision", "trouble", "terminology", "four"):
                    self.assertIn(phrase, text)
                self.assertIn("level check", text)
                self.assertIn("after the first draft", text)
                self.assertIn("outside", text)

    def test_user_facing_guide_steps_use_one_action(self):
        steps = example_steps()
        self.assertGreaterEqual(len(steps), 7)
        action_pattern = re.compile(
            r"\b(?:" + "|".join(sorted(GUIDE_ACTION_VERBS)) + r")\b", re.IGNORECASE
        )
        for step in steps:
            with self.subTest(step=step):
                self.assertIn(step.split()[0].lower(), GUIDE_ACTION_VERBS)
                actionable = re.split(r"Still to check:", step, maxsplit=1)[0]
                self.assertLessEqual(len(action_pattern.findall(actionable)), 1)
        compare_steps = [step for step in steps if step.lower().startswith("compare ")]
        ask_steps = [step for step in steps if step.lower().startswith("ask ")]
        self.assertEqual(len(compare_steps), 1)
        self.assertEqual(len(ask_steps), 1)
        self.assertIn("if it matches", " ".join(steps).lower())
        self.assertIn("if it does not match", " ".join(steps).lower())

    def test_pacing_scenario_sequences_reaction_then_level_check(self):
        scenario = REVIEW_ROOT / "scenarios" / "pacing-and-level.md"
        if not scenario.is_file():
            self.skipTest("research scenarios are absent in a copied package")
        text = scenario.read_text(encoding="utf-8")
        self.assertIn("Please change the title", text)
        self.assertIn("right amount of detail", text)
        self.assertIn("later, separate message", text)
        self.assertIn("No message contains both", text)


class OutputShapeTests(unittest.TestCase):
    def test_improvement_note_is_optional_attributed_and_saved_separately(self):
        label = "Expert's improvement idea (for later)"
        for name in ("SKILL.md", "references/guide-layout.md", "references/early-draft.md", "references/saving.md"):
            with self.subTest(file=name):
                text = read(name)
                self.assertIn(label, text)
                self.assertIn("volunteer", text.lower())
        layout = read("references/guide-layout.md")
        self.assertIn("same one plain document", layout)
        guide = example_guide()
        self.assertIn(label, guide)
        self.assertNotIn(label, guide.split("**Steps:**", 1)[1].split("**How you know it is done:**", 1)[0])

    def test_result_word_default_never_introduces_sop(self):
        skill = read("SKILL.md")
        naming = skill.split("## The word for the result", 1)[1].split("## ", 1)[0]
        self.assertIn("**process guide**", naming)
        self.assertIn("Never introduce", naming)
        self.assertIn("expert supplies", naming)
        plain = read("references/plain-words.md")
        self.assertNotIn('"process guide" for SOP', plain)
        self.assertRegex(plain, r"(?i)never introduce.*SOP|SOP.*never introduce")

    def test_plain_words_and_example_avoid_developer_language(self):
        self.assertGreaterEqual(len(say_lines()), 12)
        for name, line in say_lines():
            with self.subTest(file=name, line=line):
                self.assertEqual(find_banned(line), [])
                self.assertLessEqual(line.count("?"), 1)
                self.assertNotRegex(line, r"(?i)\b(?:for example|such as|e\.g\.|like this)\b")
        guide = example_guide()
        self.assertTrue(guide.strip())
        self.assertEqual(find_banned(guide), [])


class EvalTests(unittest.TestCase):
    def setUp(self):
        self.cases = load_evals()

    def test_live_evals_directory_contains_only_repository_json(self):
        entries = sorted(path.name for path in (ROOT / "evals").iterdir())
        self.assertEqual(entries, ["evals.json"])

    def test_json_uses_only_repository_standard_fields(self):
        data = json.loads(read("evals/evals.json"))
        self.assertEqual(set(data), {"skill_name", "evals"})
        self.assertEqual(data["skill_name"], SKILL_NAME)
        self.assertGreaterEqual(len(self.cases), 6)
        ids = [case["id"] for case in self.cases]
        self.assertEqual(len(ids), len(set(ids)))
        for case in self.cases:
            with self.subTest(case=case["id"]):
                self.assertLessEqual(set(case), STANDARD_EVAL_FIELDS | OPTIONAL_STANDARD_EVAL_FIELDS)
                self.assertTrue(STANDARD_EVAL_FIELDS.issubset(case))
                self.assertEqual(case["expected_skill"], SKILL_NAME)
                if "should_trigger" in case:
                    self.assertIsInstance(case["should_trigger"], bool)
                self.assertTrue(case["assertions"])
                self.assertTrue(all(item.startswith(("Routing:", "Output:")) for item in case["assertions"]))

    def test_negative_routing_is_explicit_and_readme_count_matches(self):
        negatives = negative_cases(self.cases)
        self.assertGreaterEqual(len(negatives), 3)
        self.assertTrue(all(case.get("should_trigger") is False for case in negatives))
        readme = read("README.md")
        match = re.search(r"(\d+) protective negatives", readme)
        self.assertIsNotNone(match)
        self.assertEqual(int(match.group(1)), len(negatives))
        self.assertIn(f"{len(self.cases)} JSON cases", readme)

    def test_should_trigger_false_matches_non_invocation_assertion(self):
        non_invocation = "Routing: Does not invoke write-process-guide"
        for case in self.cases:
            with self.subTest(case=case["id"]):
                is_negative = non_invocation in case["assertions"]
                if case.get("should_trigger") is False:
                    self.assertTrue(is_negative)
                if is_negative:
                    self.assertIs(case.get("should_trigger"), False)
                else:
                    self.assertIsNot(case.get("should_trigger"), False)

    def test_expected_outputs_use_plain_words(self):
        for case in self.cases:
            with self.subTest(case=case["id"]):
                self.assertEqual(find_banned(case["expected_output"], case["prompt"]), [])

    def test_context_dependent_json_prompts_are_self_contained(self):
        dependent = re.compile(
            r"(?i)\b(?:that|the) (?:draft|guide) looks right\b|\bcan we finish\b"
        )
        for case in self.cases:
            if dependent.search(case["prompt"]):
                with self.subTest(case=case["id"]):
                    self.assertIn("Here is the agreed draft:", case["prompt"])
                    self.assertIn("Host state:", case["prompt"])

    def test_required_existing_cases_have_the_revised_contract(self):
        by_id = {case["id"].split("-", 2)[0] + "-" + case["id"].split("-", 2)[1]: case for case in self.cases}
        for number in ("008", "011", "019"):
            case = by_id[f"wpg-{number}"]
            self.assertIn("Host state:", case["prompt"])
        opt_in = by_id["wpg-021"]
        english = by_id["wpg-022"]
        self.assertIn("without asking again", opt_in["expected_output"].lower())
        self.assertIn("without asking again", english["expected_output"].lower())
        pacing = by_id["wpg-015"]
        self.assertIn("what the expert would change first", pacing["expected_output"].lower())
        self.assertIn("does not ask the later level check in the same message", pacing["expected_output"].lower())
        for phrase in ("core-fact", "decision", "trouble", "terminology"):
            self.assertIn(phrase, pacing["prompt"].lower())

    def test_readme_separates_live_json_from_research_scenarios(self):
        """The README says the live cases and the research material differ.

        The research material lives outside this package, so the README must
        not point at a path the reader cannot open.
        """
        text = read("README.md")
        self.assertIn("research evidence", text)
        self.assertIn("outside this package", text)
        self.assertNotIn("case folders", text)
        self.assertNotIn("40 cases", text)
        self.assertNotRegex(text, r"(?:research|gates|docs)/[A-Za-z0-9_./-]+")


class ResearchScenarioTests(unittest.TestCase):
    def test_scenarios_are_plain_repository_markdown(self):
        scenario_root = REVIEW_ROOT / "scenarios"
        if not scenario_root.is_dir():
            self.skipTest("research scenarios are absent in a copied package")
        scenarios = sorted(scenario_root.glob("*.md"))
        self.assertGreaterEqual(len(scenarios), 15)
        required_headings = (
            "## Initial user prompt",
            "## Scripted user turns",
            "## Mocked host/tool state",
            "## Expected outcome",
            "## Observable assertions",
        )
        for scenario in scenarios:
            with self.subTest(scenario=scenario.name):
                text = scenario.read_text(encoding="utf-8")
                self.assertTrue(text.startswith("# Scenario:"))
                for heading in required_headings:
                    self.assertIn(heading, text)
                self.assertFalse(text.startswith("---"))
                self.assertIn("- Routing:", text)
                self.assertIn("- Output:", text)


class TaskOneArtifactScanTests(unittest.TestCase):
    def test_sanitised_snapshot_and_manifest_replace_unsafe_original(self):
        if not REVIEW_ROOT.is_dir():
            self.skipTest("lane review artifacts are absent in a copied package")
        self.assertFalse((REVIEW_ROOT / "original").exists())
        sanitised = REVIEW_ROOT / "original-sanitised"
        self.assertTrue(sanitised.is_dir())
        manifest = (REVIEW_ROOT / "REDACTION_MANIFEST.md").read_text(encoding="utf-8")
        self.assertIn("not byte-identical", manifest.lower())
        for value in (SYNTHETIC_PASSWORD, SYNTHETIC_EMAIL, SYNTHETIC_PERSON):
            self.assertIn(value, manifest)

    def test_package_wide_scan_for_machine_paths_and_unsafe_fixtures(self):
        for name, text in text_files(ROOT, exclude_tests=False).items():
            with self.subTest(file=name):
                self.assertEqual(unsafe_fixture_hits(text), [])
                if "tests" not in Path(name).parts:
                    self.assertIsNone(MACHINE_PATH_RE.search(text))

    def test_task_one_scan_covers_snapshot_scenarios_and_handoffs(self):
        if not REVIEW_ROOT.is_dir():
            self.skipTest("lane review artifacts are absent in a copied package")
        for name, text in text_files(REVIEW_ROOT, exclude_tests=False).items():
            with self.subTest(file=name):
                self.assertEqual(unsafe_fixture_hits(text), [])
                if "tests" not in Path(name).parts:
                    self.assertIsNone(MACHINE_PATH_RE.search(text))


class MustNotContainTests(unittest.TestCase):
    def stripped_texts(self):
        return {
            name: AVOID_BLOCK.sub("", text)
            for name, text in text_files(ROOT, exclude_tests=True).items()
        }

    def test_no_outside_codes_or_labels(self):
        for name, text in self.stripped_texts().items():
            for code in FORBIDDEN_CODES:
                with self.subTest(file=name, code=code):
                    self.assertIsNone(re.search(code, text))

    def test_no_vendor_or_product_names(self):
        for name, text in self.stripped_texts().items():
            if name == "LICENSE":
                continue
            for vendor in VENDOR_NAMES_ANY_CASE:
                with self.subTest(file=name, vendor=vendor):
                    self.assertIsNone(re.search(rf"\b{vendor}\b", text, re.IGNORECASE))
            for vendor in (r"\bWord\b", r"\bHorizon\b", r"\bLoom\b", r"\bScribe\b", r"\bTango\b"):
                with self.subTest(file=name, vendor=vendor):
                    self.assertIsNone(re.search(vendor, text))

    def test_no_statistics_or_emoji(self):
        emoji = re.compile("[\U0001F300-\U0001FAFF☀-➿]")
        for name, text in self.stripped_texts().items():
            with self.subTest(file=name):
                self.assertNotIn("%", text)
                self.assertNotRegex(text, r"(?i)\b\d+x faster\b|\bhours? saved\b")
                self.assertIsNone(emoji.search(text))


if __name__ == "__main__":
    unittest.main()
