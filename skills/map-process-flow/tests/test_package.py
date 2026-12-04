"""Skill-specific, offline tests for the released `map-process-flow` package.

The package is released at `skills/map-process-flow/`. These tests cover only
this skill's contracts: one row per hand-off, exact example
correspondence, the no-re-ask instruction, bounded language choice, privacy,
honest saving, host portability and routing boundaries. Most checks are
structural phrase checks; the worked-example tests parse cells and compare
relationships. None of these tests establishes live model behaviour.

Standard library only: no network, credentials, live APIs or machine-local
paths. The tests read only this package, so they run when it is copied out of
the repository. Forbidden wording is named here only so it can be checked.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "map-process-flow"

SAY_LINE = re.compile(r'Say: "([^"]+)"')
AVOID_BLOCK = re.compile(
    r"<!-- words-to-avoid:start -->.*?<!-- words-to-avoid:end -->", re.DOTALL
)
EXAMPLE_BLOCK = re.compile(
    r"<!-- example-map:start -->(.*?)<!-- example-map:end -->", re.DOTALL
)

BANNED_TERMS = [
    r"skills?", r"prompts?", r"evals?", r"test cases?", r"repos?", r"repository",
    r"pipelines?", r"agents?", r"gates?", r"validators?", r"provenance",
    r"assumptions?", r"hub-and-spoke", r"frontier", r"design tree", r"fold-in",
    r"dedup\w*", r"hash(?:es)?", r"kebab-case", r"load when", r"schemas?",
    r"frontmatter", r"SOPs?", r"workflows?", r"process maps?", r"templates?",
    r"triggers?", r"edge cases?", r"escalation paths?", r"executors?",
    r"delegab\w*", r"deterministic", r"parameters?", r"success criteria",
    r"metadata", r"changelogs?", r"manifests?", r"elicitation", r"markdown",
    r"versions?", r"RACI", r"control tables?", r"responsibility matrices?",
    r"BPMN", r"AS-IS", r"TO-BE", r"future states?", r"definitions?",
]
BANNED_CASE_SENSITIVE = [
    r"\bVA\b", r"\bWord\b", r"\bHorizon\b", r"\bLoom\b", r"\bScribe\b", r"\bTango\b"
]

FORBIDDEN_CODES = [
    r"\bTBD\b", r"\bVERIFY\b", r"TO COMPLETE", r"evidence needed",
    r"Review Required", r"\[Confidential\]", r"\bType [A-E]\b", r"\bRACI\b",
    r"\bBPMN\b", r"\bAS-IS\b", r"\bTO-BE\b", r"\bCRITICAL\b", r"\bSTANDARD\b",
    r"\bOPTIONAL\b", r"(?<![\d.])v?1\.0(?![\d.])", r"\bv\d+\.\d+",
]
VENDOR_NAMES_ANY_CASE = [
    r"systemhub", r"process pal", r"systemology", r"systems champion",
    r"copilot", r"microsoft", r"excel", r"powerpoint", r"trainual",
    r"process street", r"notion", r"obsidian", r"clickup", r"asana",
    r"chatgpt", r"gemini",
]
HOST_SPECIFIC_TERMS = [
    r"Claude project", r"Claude Code", r"Claude chat", r"Claude app", r"Cowork",
    r"your project", r"in your project",
]
MAX_SENTENCE_WORDS = 20


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def frontmatter() -> tuple[str, str]:
    text = read("SKILL.md")
    head, body = text.split("\n---\n", 1)
    return head.removeprefix("---\n"), body


def frontmatter_value(field: str) -> str:
    head, _ = frontmatter()
    if "." in field:
        parent, child = field.split(".", 1)
        block = re.search(
            rf"^{re.escape(parent)}:\s*\n((?:[ \t]+.+\n?)+)", head, re.MULTILINE
        )
        if not block:
            return ""
        match = re.search(rf"^\s+{re.escape(child)}:\s*(.+)$", block.group(1), re.MULTILINE)
    else:
        match = re.search(rf"^{re.escape(field)}:\s*(.+)$", head, re.MULTILINE)
    if not match:
        return ""
    return match.group(1).strip().strip('"\'')


def package_texts() -> dict[str, str]:
    texts = {}
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or "tests" in path.relative_to(ROOT).parts:
            continue
        if path.suffix in {".md", ".json"} or path.name == "LICENSE":
            texts[path.relative_to(ROOT).as_posix()] = path.read_text(encoding="utf-8")
    return texts


def instruction_texts() -> dict[str, str]:
    files = ["SKILL.md", "README.md", "scripts/README.md"] + [
        p.relative_to(ROOT).as_posix() for p in sorted((ROOT / "references").glob("*.md"))
    ]
    return {name: read(name) for name in files}


def say_lines() -> list[tuple[str, str]]:
    lines = []
    for name, text in instruction_texts().items():
        for match in SAY_LINE.finditer(text):
            lines.append((name, match.group(1)))
    return lines


def example_map() -> str:
    match = EXAMPLE_BLOCK.search(read("references/handoff-map.md"))
    return match.group(1) if match else ""


def table_rows(markdown: str) -> list[list[str]]:
    rows = []
    for line in markdown.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells == ["Role", "What they hand on", "Who receives it"]:
            continue
        if all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
            continue
        rows.append(cells)
    return rows


def normalise_question(question: str) -> str:
    return " ".join(question.split()).strip().casefold()


def marked_questions(rows: list[list[str]]) -> list[str]:
    questions = []
    for row in rows:
        for cell in row:
            match = re.search(r"still to check:\s*(.+)", cell, re.IGNORECASE)
            if match:
                questions.append(normalise_question(match.group(1)))
    return questions


def end_list_questions(markdown: str) -> list[str]:
    match = re.search(r"\*\*Still to check:\*\*\s*\n((?:- .+\n?)+)", markdown)
    if not match:
        return []
    return [
        normalise_question(line[2:])
        for line in match.group(1).splitlines()
        if line.startswith("- ")
    ]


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


def sentences(text: str) -> list[str]:
    return [s for s in re.split(r"(?<=[.?!])\s+", text.strip()) if s]


def load_evals() -> list[dict]:
    return json.loads(read("evals/evals.json"))["evals"]


def eval_by_id(case_id: str) -> dict:
    return next(case for case in load_evals() if case["id"] == case_id)


def require_phrases(test: unittest.TestCase, text: str, phrases: list[str]) -> None:
    lowered = text.casefold()
    for phrase in phrases:
        with test.subTest(phrase=phrase):
            test.assertIn(phrase.casefold(), lowered)


class ReleaseAndRoutingTests(unittest.TestCase):
    def test_current_release_status_is_consistent(self):
        for name in ("SKILL.md", "README.md", "references/provenance.md"):
            with self.subTest(file=name):
                self.assertIn("released at `skills/map-process-flow/`", read(name))
        for name in ("SKILL.md", "README.md", "references/provenance.md"):
            with self.subTest(file=name):
                self.assertNotRegex(
                    read(name),
                    r"(?i)build, not a promotion|not promoted|O3 (?:stays|is) recorded-open",
                )

    def test_readme_version_matches_metadata_without_pinning_a_value(self):
        version = frontmatter_value("metadata.version")
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        readme_version = re.search(r"\*\*Version:\*\*\s*(\d+\.\d+\.\d+)", read("README.md"))
        self.assertIsNotNone(readme_version)
        self.assertEqual(readme_version.group(1), version)

    def test_provenance_preserves_historical_review_and_amendment(self):
        text = read("references/provenance.md")
        require_phrases(
            self,
            text,
            [
                "design was reviewed",
                "nine criteria",
                "passed",
                "promoted after that review",
                "2026-11-25",
                "Historical language decision and its amendment",
                "bounded follow-the-lead",
                "No live model behaviour was tested",            ],
        )
        # The provenance record must not point at files outside this package.
        self.assertNotRegex(text, r"(?:research|gates|docs)/[A-Za-z0-9_./-]+")
        self.assertNotIn("session lead", text)
        self.assertNotIn("collection", text)

    def test_description_keeps_handoff_triggers_and_near_miss_negatives(self):
        description = frontmatter_value("description")
        require_phrases(
            self,
            description,
            [
                "who hands what to whom",
                "whole hand-off picture",
                "task-owner or action list without hand-offs",
                "one person's step-by-step guide",
                "instructions for an AI",
                "business case",
                "automation assessment",
            ],
        )
        self.assertNotIn("who-does-what list", description.casefold())
        self.assertLessEqual(len(description), 1024)
        self.assertEqual(description.count("."), 1)


class ConversationContractTests(unittest.TestCase):
    def test_question_pacing_rules_are_present_as_phrases(self):
        skill = read("SKILL.md")
        early = read("references/early-map.md")
        require_phrases(
            self,
            skill,
            [
                "One question per message, never two",
                "one question even if the lead invites a batch",
                "Count every follow-up",
                "After six follow-ups",
            ],
        )
        require_phrases(
            self,
            early,
            ["no more than six follow-up questions", "one per message", "ceiling, not a target"],
        )

    def test_supplied_notes_no_reask_rule_is_present_as_phrases(self):
        require_phrases(
            self,
            read("SKILL.md"),
            ["Use supplied notes before asking for a story", "Do not ask for the last real time or ask again for any supplied fact"],
        )
        require_phrases(
            self,
            read("references/matching-the-expert.md"),
            ["Never ask again for something already answered or supplied"],
        )
        complete = eval_by_id("mpf-001b-complete-supplied-notes")
        self.assertIn("Does not ask about the last real time", " ".join(complete["assertions"]))

    def test_row_and_unknown_cell_rules_are_present_as_phrases(self):
        for name in ("SKILL.md", "references/handoff-map.md", "references/closing-check.md"):
            with self.subTest(file=name):
                require_phrases(
                    self,
                    read(name),
                    [
                        "one row per hand-off",
                        "one row per recipient",
                        "unknown sender",
                        "unknown receiver",
                    ],
                )

    def test_operational_terms_are_preserved_but_codes_are_not_invented(self):
        require_phrases(
            self,
            read("SKILL.md"),
            [
                "Keep supplied operational numbers, role names, document names and time limits exactly",
                "The ban is on invented codes and labels",
            ],
        )
        case = eval_by_id("mpf-015-supplied-operational-terms")
        joined = " ".join([case["prompt"], case["expected_output"], *case["assertions"]])
        for term in ("intake controller", "risk desk", "Form R7", "48 hours", "three checks"):
            with self.subTest(term=term):
                self.assertIn(term, joined)

    def test_scope_keeps_steps_improvements_and_other_tasks_out(self):
        skill = read("SKILL.md")
        require_phrases(
            self,
            skill,
            [
                "Describe how work passes between people today",
                "never in the table",
                "not the steps inside one person's part",
                "do not merge separate chains",
                "Those need a separate task",
            ],
        )


class WorkedExampleTests(unittest.TestCase):
    def setUp(self):
        self.markdown = example_map()
        self.rows = table_rows(self.markdown)

    def test_example_uses_one_row_per_handoff_with_repeated_roles(self):
        self.assertEqual(len(self.rows), 5)
        self.assertTrue(all(len(row) == 3 for row in self.rows))
        self.assertEqual(sum(row[0] == "Account management" for row in self.rows), 2)
        self.assertEqual(
            self.rows[4],
            [
                "Account management",
                "A copy of the signed brief, within two business days",
                "still to check: who in finance receives a copy of the signed brief?",
            ],
        )

    def test_unknown_sender_and_receiver_are_in_the_right_cells(self):
        sender_row = next(row for row in self.rows if row[0].lower().startswith("still to check:"))
        receiver_row = next(row for row in self.rows if row[2].lower().startswith("still to check:"))
        self.assertEqual(sender_row[1:], ["The checked draft", "The client contact"])
        self.assertEqual(receiver_row[0], "Account management")
        self.assertIn("within two business days", receiver_row[1])

    def test_each_marked_cell_matches_exactly_one_end_question_and_vice_versa(self):
        marks = marked_questions(self.rows)
        questions = end_list_questions(self.markdown)
        self.assertEqual(len(marks), 2)
        self.assertEqual(len(questions), 2)
        self.assertEqual(len(set(marks)), len(marks))
        self.assertEqual(len(set(questions)), len(questions))
        self.assertCountEqual(marks, questions)

    def test_removing_a_mark_breaks_correspondence(self):
        mutated = self.markdown.replace("still to check: who in finance receives a copy of the signed brief?", "Finance")
        self.assertNotEqual(
            sorted(marked_questions(table_rows(mutated))),
            sorted(end_list_questions(mutated)),
        )


class LanguageAndPrivacyTests(unittest.TestCase):
    def test_language_tree_is_aligned_across_instructions(self):
        skill = read("SKILL.md")
        early = read("references/early-map.md")
        closing = read("references/closing-check.md")
        provenance = read("references/provenance.md")
        require_phrases(
            self,
            skill,
            [
                "Default to English",
                "explicitly asks for English or another language",
                "without asking them to confirm it",
                "If the answer is no or unclear",
                "refuses both, stop kindly",
                "Make no claim about how well you write any language",
            ],
        )
        require_phrases(
            self,
            early,
            ["Follow an explicit choice without asking for confirmation again", "if they refuse both, stop"],
        )
        require_phrases(self, closing, ["unless the lead chose another language", "No language-quality promise"])
        require_phrases(
            self,
            provenance,
            ["Historical language decision and its amendment", "owner authorised the existing bounded follow-the-lead mode"],
        )
        for name, text in (("SKILL.md", skill), ("early-map.md", early), ("closing-check.md", closing)):
            with self.subTest(file=name):
                current_text = text.split("## Non-negotiables", 1)[-1]
                self.assertNotIn("english-only", current_text.casefold())

    def test_language_evals_cover_explicit_and_unclear_first_turns(self):
        self.assertIn("explicitly chosen language", eval_by_id("mpf-016-explicit-language-choice")["expected_output"])
        self.assertIn("bounded language question", " ".join(eval_by_id("mpf-017-language-without-choice")["assertions"]))

    def test_privacy_categories_are_excluded_everywhere(self):
        for name in ("SKILL.md", "references/saving.md", "references/closing-check.md"):
            with self.subTest(file=name):
                require_phrases(
                    self,
                    read(name),
                    [
                        "confidential client",
                        "commercial",
                        "HR",
                        "pay",
                        "health",
                        "performance",
                        "credentials",
                        "personal contact",
                    ],
                )
        require_phrases(
            self,
            read("SKILL.md"),
            ["Say what you omitted without repeating the sensitive value", "Do not claim that the original chat message was deleted"],
        )

    def test_user_facing_lines_do_not_claim_deletion(self):
        for name, line in say_lines():
            with self.subTest(file=name, line=line):
                self.assertNotRegex(line, r"(?i)\bdeleted\b|\bremoved your message\b")

    def test_names_are_opt_in_and_contacts_stay_out(self):
        require_phrases(
            self,
            read("SKILL.md"),
            ["Use roles, not names, unless the lead asks for names"],
        )
        self.assertIn("requested names", eval_by_id("mpf-013-names-on-request")["expected_output"])


class SavingAndPortabilityTests(unittest.TestCase):
    def test_all_four_save_states_are_defined(self):
        text = read("references/saving.md")
        for state in (
            "Saved successfully",
            "Document only",
            "No save available",
            "Save attempted and failed",
        ):
            with self.subTest(state=state):
                self.assertIn(state, text)
        require_phrases(
            self,
            text,
            [
                "document tool reports success and identifies the saved document",
                "text to copy",
                "Never overwrite or replace an existing document",
            ],
        )

    def test_collision_asks_one_question_and_never_overwrites(self):
        text = read("references/saving.md")
        self.assertIn("Never overwrite or replace an existing document.", text)
        self.assertIn('Say: "A document with this title already exists. What title should I use instead?"', text)

    def test_no_host_specific_runtime_guarantees(self):
        for name, text in package_texts().items():
            for term in HOST_SPECIFIC_TERMS:
                with self.subTest(file=name, term=term):
                    self.assertIsNone(re.search(rf"\b{re.escape(term)}\b", text, re.IGNORECASE))

    def test_chat_first_plain_document_and_no_terminal(self):
        skill = read("SKILL.md")
        saving = read("references/saving.md")
        require_phrases(
            self,
            skill,
            ["chat-first and host-independent", "never ask the lead to open a terminal", "one plain document at most"],
        )
        require_phrases(self, saving, ["always shown in chat first", "one plain document", "text to copy"])


class UserFacingWordingTests(unittest.TestCase):
    def test_say_lines_are_plain_single_questions(self):
        lines = say_lines()
        self.assertGreaterEqual(len(lines), 15)
        for name, line in lines:
            with self.subTest(file=name, line=line):
                self.assertEqual(find_banned(line), [])
                self.assertLessEqual(line.count("?"), 1)
                if "?" in line:
                    self.assertNotRegex(line, r"(?i)\b(?:for example|such as|e\.g\.|like this)\b")
                for sentence in sentences(line):
                    self.assertLessEqual(len(sentence.split()), MAX_SENTENCE_WORDS)

    def test_example_is_plain_and_has_no_earned_claims(self):
        handout = example_map()
        self.assertTrue(handout.strip())
        self.assertEqual(find_banned(handout), [])
        self.assertIn("**Still to check:**", handout)
        self.assertIn("**Suggested change:**", handout)
        self.assertNotRegex(handout, r"\d{4}-\d{2}-\d{2}")
        self.assertNotRegex(
            handout,
            r"(?i)\b(?:map (?:was|is) (?:checked|agreed|validated)|agreed|validated|ready to hand over)\b",
        )

    def test_no_false_save_or_check_claims_in_say_lines(self):
        for name, line in say_lines():
            with self.subTest(file=name, line=line):
                self.assertNotRegex(line, r"(?i)\b(?:has been tried|ready to hand over|was checked|was agreed)\b")
        self.assertIn("only after the successful tool result", read("references/saving.md"))


class PackageHygieneTests(unittest.TestCase):
    def stripped_texts(self):
        return {name: AVOID_BLOCK.sub("", text) for name, text in package_texts().items()}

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

    def test_no_statistics_emoji_or_machine_paths(self):
        emoji = re.compile("[\U0001F300-\U0001FAFF☀-➿]")
        for name, text in package_texts().items():
            with self.subTest(file=name):
                self.assertNotIn("%", text)
                self.assertNotRegex(text, r"(?i)\b\d+x faster\b|\bhours? saved\b")
                self.assertIsNone(emoji.search(text))
                self.assertNotRegex(text, r"/home/|/root/|/Users/|[A-Z]:\\")


class EvalContractTests(unittest.TestCase):
    def setUp(self):
        self.cases = load_evals()

    def test_ids_are_unique_and_expected_skill_is_consistent(self):
        ids = [case["id"] for case in self.cases]
        self.assertEqual(len(ids), len(set(ids)))
        for case in self.cases:
            self.assertTrue(case["id"].startswith("mpf-"))
            self.assertEqual(case["expected_skill"], SKILL_NAME)

    def test_routing_and_output_assertions_are_explicitly_separated(self):
        for case in self.cases:
            for assertion in case["assertions"]:
                with self.subTest(case=case["id"], assertion=assertion):
                    self.assertRegex(assertion, r"^(Routing|Output): ")
        self.assertEqual(eval_by_id("mpf-006-negative-seam")["assertions"], [
            "Routing: Does not invoke map-process-flow"
        ])

    def test_negative_routing_covers_seams_and_near_misses(self):
        negatives = {case["id"] for case in self.cases if case.get("should_trigger") is False}
        self.assertTrue({
            "mpf-006-negative-seam",
            "mpf-007-negative-proofread",
            "mpf-008-negative-policy",
            "mpf-019-negative-task-owner-list",
            "mpf-020-negative-ai-instructions",
            "mpf-021-negative-automation-assessment",
            "mpf-022-negative-business-case",
            "mpf-023-negative-one-person-task",
            "mpf-024-negative-future-state",
        }.issubset(negatives))

    def test_one_person_and_future_state_negatives_are_first_turn(self):
        for case_id, phrase in (
            ("mpf-023-negative-one-person-task", "one person's task"),
            ("mpf-024-negative-future-state", "future-state planning"),
        ):
            case = eval_by_id(case_id)
            with self.subTest(case=case_id):
                self.assertIs(case.get("should_trigger"), False)
                self.assertIn(phrase, case["expected_output"])
                self.assertEqual(case["assertions"], [
                    "Routing: Does not invoke map-process-flow"
                ])

    def test_opening_and_table_cases_cover_the_approved_repairs(self):
        self.assertIn("mpf-001a-sparse-input", {case["id"] for case in self.cases})
        self.assertIn("mpf-001b-complete-supplied-notes", {case["id"] for case in self.cases})
        unknown_sender = eval_by_id("mpf-003-unknown-sender")
        self.assertIn("role cell", unknown_sender["expected_output"])
        self.assertIn("unknown sender", " ".join(unknown_sender["assertions"]).lower())
        self.assertIn("Map these hand-offs", eval_by_id("mpf-005-check-with-doers")["prompt"])
        self.assertIn("Here's our existing hand-off list", eval_by_id("mpf-007-negative-proofread")["prompt"])

    def test_first_turn_outputs_have_at_most_one_question(self):
        for case in self.cases:
            with self.subTest(case=case["id"]):
                self.assertLessEqual(case["expected_output"].count("?"), 1)

    def test_required_behaviour_topics_have_cases(self):
        joined = " ".join(
            " ".join([case["prompt"], case["expected_output"], *case["assertions"]])
            for case in self.cases
        ).casefold()
        for topic in (
            "hand-back", "fork", "more than one chain", "drawing", "office file",
            "business case", "task-owner", "instructions for an ai", "automation assessment",
            "one person's task", "future-state planning",
            "names", "confidential", "48 hours", "explicitly chosen language", "existing document",
        ):
            with self.subTest(topic=topic):
                self.assertIn(topic, joined)

    def test_live_evals_contains_only_repository_json(self):
        eval_root = ROOT / "evals"
        self.assertEqual([path.name for path in eval_root.iterdir()], ["evals.json"])
        self.assertFalse((eval_root / "cases").exists())
        self.assertEqual(list(eval_root.rglob("case.yaml")), [])


if __name__ == "__main__":
    unittest.main()
