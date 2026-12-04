"""Build the single-file version of any skill in this repository.

Each skill ships as a folder: `SKILL.md` plus files in `references/`. That is
the right shape for someone who installs the skill. It is the wrong shape for
someone who pastes a URL into a chat window and asks an AI tool to fetch it,
because a fetch of `SKILL.md` alone leaves the reference links dangling and
the skill runs without its method.

This script produces one self-contained file per skill, under `dist/`, that
holds the whole method. A prompt can point at it, the tool fetches one URL,
and the skill behaves exactly as it does when installed as a folder.

Two rules govern this script:

* **The skill's behaviour does not change.** Every rule, heading, hard stop
  and output contract is carried across verbatim. Only the packaging changes.
* **The build is reproducible from the sources.** `tests/test_single_file.py`
  regenerates every file and fails if one differs, so the two can never drift.

Run it from the repository root:

    python3 skills/tools/build_single_file.py

It needs Python 3 and no internet. It writes `dist/<skill-name>.md` inside
each skill folder.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

FILE = Path(__file__).resolve()
REPO_ROOT = FILE.parents[2]                 # .../knowledge-worker-tools
SKILLS_DIR = REPO_ROOT / "skills"

# Skills that are built. Each one has a SKILL.md and a references folder.
SKILL_NAMES = [
    "map-process-flow",
    "red-team-a-draft",
    "write-process-guide",
]

# The banner that marks the start of each inlined file.
BANNER = "<!-- INLINED: {label} ({rel}) -->"


def reference_label(rel: str) -> str:
    """A readable section title for an inlined reference file."""
    stem = rel.rsplit("/", 1)[-1].rsplit(".", 1)[0]
    # Split the stem into words on capitals and underscores.
    words = re.split(r"[_]+|(?<=[a-z0-9])(?=[A-Z])", stem)
    words = [w for w in words if w]
    if not words:
        return stem
    first = words[0].lower()
    rest = " ".join(w.lower() for w in words[1:])
    return f"{first} {rest}".strip()


def collect_sources(root: Path) -> list[tuple[str, str]]:
    """Return the reference files to inline, as (relative path, label)."""
    refs = root / "references"
    if not refs.is_dir():
        return []
    out = []
    for path in sorted(refs.glob("*.md")):
        rel = f"references/{path.name}"
        out.append((rel, reference_label(rel)))
    return out


def inline_links(text: str, phrases: dict[str, str]) -> str:
    """Rewrite the links inside an inlined file.

    The reference files link to each other, and to `SKILL.md`. Once they are
    sections of one file those links are dead, so each one becomes a phrase
    pointing at the section that now holds the target.

    Line citations such as `references/FILE.md:30-43` are left alone. The file
    is inlined verbatim, so its line numbers are still correct, and the
    citation still tells a reader where to look.
    """
    for rel, phrase in phrases.items():
        base = rel.rsplit("/", 1)[-1]
        text = re.sub(
            rf"\[[^\]]*\]\({re.escape(base)}(?:#[^)]*)?\)", phrase, text
        )
        text = re.sub(
            rf"\[[^\]]*\]\({re.escape(rel)}(?:#[^)]*)?\)", phrase, text
        )
    # A link back to SKILL.md from inside the reference files.
    text = re.sub(
        r"\[[^\]]*\]\(\.\./SKILL\.md\)", "the skill instructions above", text
    )
    # Links to the package's own scripts and tests. Those files are not part
    # of the single-file build, so the links are dropped.
    for target in (
        "scripts/README.md",
        "tests/test_package.py",
        "tests/test_single_file.py",
        "scripts/build_single_file.py",
        "evals/evals.json",
    ):
        text = re.sub(
            rf"\[[^\]]*\]\({re.escape(target)}\)",
            "the package files in the skill folder",
            text,
        )
        text = text.replace(
            f"`{target}`", "the package files in the skill folder"
        )

    # Any other path that points outside the package. A single-file build
    # names no file the reader cannot open, so these are removed rather
    # than left as broken pointers.
    for folder in ("research", "gates", "drafts", "docs", "tools", "evals",
                   "tests", "scripts"):
        text = re.sub(
            rf"`{folder}/[A-Za-z0-9_./-]+`",
            "the package files in the skill folder",
            text,
        )

    # Any remaining link to a local file inside the package. Once the file is
    # inlined, a link to another file is dead, so it becomes a phrase.
    def replace_local_link(match):
        target = match.group(2)
        if re.match(r"[a-z][a-z0-9+.-]*:", target):
            return match.group(0)          # an external link, which is fine
        if target.startswith("#"):
            return match.group(0)          # a link inside this document
        return f"{match.group(1)}the package files in the skill folder"

    text = re.sub(
        r"(\[[^\]]*\]\()([^)#\s]+)(?:#[^)]*)?\)",
        replace_local_link,
        text,
    )
    return text


def demote_headings(text: str) -> str:
    """Push the inlined file's headings down one level.

    Each inlined file starts with its own H1 title. Inlined under a section
    heading, two H1s in one document reads badly, so every heading in the
    inlined text moves down one level. The content is unchanged.

    The file's own H1 title is dropped. The section heading above it already
    says what the section is, so the title would say it twice.
    """
    out = []
    in_fence = False
    dropped_title = False
    for line in text.split("\n"):
        # Do not touch headings inside a fenced code block.
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if not in_fence and re.match(r"^# ", line):
            if not dropped_title:
                dropped_title = True
                continue
        if not in_fence and re.match(r"^#{1,5} ", line):
            out.append("#" + line)
            continue
        out.append(line)
    return "\n".join(out)


def build_skill(root: Path) -> str:
    """Return the single-file build for one skill folder."""
    skill_file = root / "SKILL.md"
    skill = skill_file.read_text(encoding="utf-8")

    match = re.match(r"^(---\n.*?\n---\n)(.*)$", skill, re.S)
    if not match:
        raise SystemExit(f"{skill_file} has no frontmatter block")
    front, body = match.group(1), match.group(2)

    sources = collect_sources(root)
    phrases = {
        rel: f"the {label} section below" for rel, label in sources
    }

    # Replace every relative link to an inlined file with a phrase that
    # points at the section now holding that file's content.
    for rel, phrase in phrases.items():
        base = rel.rsplit("/", 1)[-1]
        body = re.sub(
            rf"\[[^\]]*\]\({re.escape(rel)}(?:#[^)]*)?\)", phrase, body
        )
        body = re.sub(
            rf"\[[^\]]*\]\({re.escape(base)}(?:#[^)]*)?\)", phrase, body
        )

    # A bare mention of a reference file, with no link.
    for rel, phrase in phrases.items():
        body = body.replace(f"`{rel}`", phrase)

    # Links to the package's own scripts, tests and evals.
    for target in (
        "scripts/README.md",
        "tests/test_package.py",
        "tests/test_single_file.py",
        "scripts/build_single_file.py",
        "evals/evals.json",
    ):
        body = re.sub(
            rf"\[[^\]]*\]\({re.escape(target)}\)",
            "the package files in the skill folder",
            body,
        )
        body = body.replace(f"`{target}`", "the package files in the skill folder")

    # Any other path that points outside the package. A single-file build
    # names no file the reader cannot open, so these are removed rather
    # than left as broken pointers.
    body = re.sub(
        r"`(?:research|gates|drafts|docs|tools)/[A-Za-z0-9_./-]+`",
        "the package files in the skill folder",
        body,
    )
    body = re.sub(
        r"`(?:evals|tests|scripts)/[A-Za-z0-9_./-]+`",
        "the package files in the skill folder",
        body,
    )

    # The reference-files list describes the folder layout. In the
    # single-file build those files are sections, so the list is replaced
    # with a line that says so.
    body = re.sub(
        r"\n## Reference files\n.*?(?=\n## |\Z)",
        "\n## Reference files\n\n"
        "In this build the reference files are inlined below as sections. "
        "When the skill is installed as a folder, they are separate files "
        "and this section lists them.\n",
        body,
        flags=re.S,
    )

    # Append the inlined files.
    parts = [body.rstrip(), ""]
    for rel, label in sources:
        source = root / rel
        if not source.is_file():
            raise SystemExit(f"missing source file: {source}")
        text = source.read_text(encoding="utf-8").rstrip()
        parts.append("---")
        parts.append("")
        parts.append(BANNER.format(label=label, rel=rel))
        parts.append("")
        parts.append(f"## {label}")
        parts.append("")
        parts.append(demote_headings(inline_links(text, phrases)))
        parts.append("")

    return front + "\n".join(parts).rstrip() + "\n"


def output_path(root: Path) -> Path:
    return root / "dist" / f"{root.name}.md"


def write_all(verbose: bool = True) -> list[Path]:
    """Build every skill. Returns the paths that changed."""
    changed = []
    for name in SKILL_NAMES:
        root = SKILLS_DIR / name
        if not (root / "SKILL.md").is_file():
            raise SystemExit(f"missing skill folder: {root}")
        built = build_skill(root)
        out = output_path(root)
        out.parent.mkdir(parents=True, exist_ok=True)
        if out.is_file() and out.read_text(encoding="utf-8") == built:
            if verbose:
                print(f"{name}: already up to date")
            continue
        out.write_text(built, encoding="utf-8")
        changed.append(out)
        if verbose:
            print(f"{name}: wrote {out.relative_to(REPO_ROOT)}")
    return changed


if __name__ == "__main__":
    write_all()
    sys.exit(0)
