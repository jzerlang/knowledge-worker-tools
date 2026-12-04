"""Build the single-file version of `red-team-a-draft`.

The skill ships as a folder: `SKILL.md` plus three files in `references/`.
That is the right shape for someone who installs the skill. It is the wrong
shape for someone who pastes a URL into a chat window and asks an AI tool to
fetch it, because a fetch of `SKILL.md` alone leaves the reference links
dangling and the review runs without the canonical method.

This script produces one self-contained file, `dist/red-team-a-draft.md`, that
holds the whole method. A prompt can point at it, the tool fetches one URL,
and the skill behaves exactly as it does when installed as a folder.

Two rules govern this script:

* **The skill's behaviour does not change.** The eight-slot contract, the
  eight method steps, the hard stops and the three evidence labels are
  carried across verbatim. Only the packaging changes.
* **The build is reproducible from the sources.** `tests/test_single_file.py`
  regenerates the file and fails if it differs, so the two can never drift.

Run it from the skill folder:

    python3 scripts/build_single_file.py

It needs Python 3 and no internet. It writes `dist/red-team-a-draft.md`.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

FILE = Path(__file__).resolve()
ROOT = FILE.parents[1]                     # .../skills/red-team-a-draft
DIST = ROOT / "dist"
OUTPUT = DIST / "red-team-a-draft.md"

SKILL_FILE = ROOT / "SKILL.md"

# The reference files, in the order they are inlined. The canonical method
# comes first because it is the source of truth for how the review is put
# together, and the skill says to read it first.
INLINE_SOURCES = [
    ("references/CANONICAL_METHOD.md", "Canonical method"),
    ("references/CONTRACT_AND_HARD_STOPS.md", "Working card"),
    ("references/README.md", "Reference index"),
]

# The banner that marks the start of each inlined file.
BANNER = "<!-- INLINED: {label} ({rel}) -->"

# How each reference file is referred to in prose once it has been inlined.
# The key is the relative path as it appears in SKILL.md, the value is the
# phrase that replaces the markdown link.
INLINE_PHRASES = {
    "references/CANONICAL_METHOD.md": "the canonical method below",
    "references/CONTRACT_AND_HARD_STOPS.md": "the working card below",
    "references/README.md": "the reference index below",
}


def build() -> str:
    """Return the single-file build as a string."""
    skill = SKILL_FILE.read_text(encoding="utf-8")

    # Split the frontmatter from the body so we can work on each separately.
    match = re.match(r"^(---\n.*?\n---\n)(.*)$", skill, re.S)
    if not match:
        raise SystemExit("SKILL.md has no frontmatter block")
    front, body = match.group(1), match.group(2)

    # Replace every relative link to an inlined file with a phrase that
    # points at the section now holding that file's content. The link target
    # stays meaningful, so a reader can still find what it pointed at.
    # The link text is replaced too, because it often names the file.
    for rel, phrase in INLINE_PHRASES.items():
        base = rel.rsplit("/", 1)[-1]
        body = re.sub(
            rf"\[[^\]]*\]\({re.escape(rel)}(?:#[^)]*)?\)", phrase, body
        )
        body = re.sub(
            rf"\[[^\]]*\]\({re.escape(base)}(?:#[^)]*)?\)", phrase, body
        )

    # The reference-files list at the end of SKILL.md describes the folder
    # layout. In the single-file build those files are sections, so the list
    # is dropped rather than left pointing at nothing.
    body = re.sub(
        r"\n## Reference files\n.*?(?=\n## |\Z)",
        "\n## Reference files\n\n"
        "In this build the three reference files are inlined below as sections: "
        "the canonical method, the working card and the reference index. "
        "When the skill is installed as a folder, they are separate files and "
        "this section lists them.\n",
        body,
        flags=re.S,
    )

    # Links to the package's own scripts and tests. Those files are not part
    # of the single-file build, so the links are dropped.
    body = re.sub(
        r"\[[^\]]*\]\(scripts/README\.md\)",
        "the scripts note in the skill package",
        body,
    )
    body = re.sub(
        r"\[[^\]]*\]\(tests/test_package\.py\)",
        "the package tests in the skill package",
        body,
    )

    # A bare mention of the working card, with no link. It is inlined below.
    body = body.replace(
        "`references/CONTRACT_AND_HARD_STOPS.md`", "the working card below"
    )

    # Append the inlined files.
    parts = [body.rstrip(), ""]
    for rel, label in INLINE_SOURCES:
        source = ROOT / rel
        if not source.is_file():
            raise SystemExit(f"missing source file: {rel}")
        text = source.read_text(encoding="utf-8").rstrip()
        parts.append(f"---")
        parts.append("")
        parts.append(BANNER.format(label=label, rel=rel))
        parts.append("")
        parts.append(f"## {label}")
        parts.append("")
        parts.append(demote_headings(inline_links(text)))
        parts.append("")

    return front + "\n".join(parts).rstrip() + "\n"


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


def inline_links(text: str) -> str:
    """Rewrite the links inside an inlined file.

    The reference files link to each other, and to `SKILL.md`. Once they are
    sections of one file those links are dead, so each one becomes a phrase
    pointing at the section that now holds the target.

    Line citations such as `references/CANONICAL_METHOD.md:30-43` are left
    alone. The canonical method is inlined verbatim, so its line numbers are
    still correct, and the citation still tells a reader where to look.
    """
    for rel, phrase in INLINE_PHRASES.items():
        base = rel.rsplit("/", 1)[-1]
        # A link to the file, with or without an anchor, under either path.
        text = re.sub(
            rf"\[[^\]]*\]\({re.escape(base)}(?:#[^)]*)?\)", phrase, text
        )
        text = re.sub(
            rf"\[[^\]]*\]\({re.escape(rel)}(?:#[^)]*)?\)", phrase, text
        )
    # A link back to SKILL.md from inside the reference files.
    text = re.sub(
        r"\[SKILL\.md\]\(\.\./SKILL\.md\)", "the skill instructions above", text
    )
    # Links to the package's own scripts and tests. Those files are not part
    # of the single-file build, so the links are dropped.
    text = re.sub(
        r"\[scripts/README\.md\]\(scripts/README\.md\)",
        "the scripts note in the skill package",
        text,
    )
    text = re.sub(
        r"\[tests/test_package\.py\]\(tests/test_package\.py\)",
        "the package tests in the skill package",
        text,
    )
    text = re.sub(
        r"\[scripts/README\.md\]\(\.\./scripts/README\.md\)",
        "the scripts note in the skill package",
        text,
    )
    return text


def write() -> bool:
    """Write the build. Returns True if the file changed."""
    built = build()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    if OUTPUT.is_file() and OUTPUT.read_text(encoding="utf-8") == built:
        return False
    OUTPUT.write_text(built, encoding="utf-8")
    return True


if __name__ == "__main__":
    changed = write()
    if changed:
        print(f"wrote {OUTPUT.relative_to(ROOT)}")
    else:
        print(f"{OUTPUT.relative_to(ROOT)} is already up to date")
    sys.exit(0)
