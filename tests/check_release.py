"""Run from the repository root with python3 tests/check_release.py."""

import re
import subprocess
import unittest
from pathlib import Path

PLUGIN = Path("plugins/gtm-skills")
SKILLS = PLUGIN / "skills"
PRINCIPLES = (PLUGIN / "references" / "operating-principles").with_suffix(".md")
LABEL_LINE = 136
UNVERIFIED = "`[Unverified \u2014 do not use without confirmation]`"
MENTION = re.compile(r"(?:\.\./\.\./|plugins/gtm-skills/)?(?:[\w-]+/)*[\w-]+\.md\b")


def tracked_lines():
    names = subprocess.check_output(["git", "ls-files", "-z"], text=True)
    for name in names.rstrip("\0").split("\0"):
        path = Path(name)
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            yield path, number, line


def resolve(path, token):
    # Command 19 resolves nested references relative to the skill root.
    skill = next((p for p in path.parents if p.parent == SKILLS), None)
    if skill and token.startswith("references/"):
        return skill / token
    if skill and "/" not in token:
        return PLUGIN / "references" / token
    return path.parent / token


class ReleaseChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lines = list(tracked_lines())
        cls.docs = {
            path.stem: path for path, _, _ in cls.lines
            if path.parent == Path(".") and path.suffix == ".md"
        }

    def test_markdown_mentions(self):
        missing = []
        for path, number, line in self.lines:
            for token in MENTION.findall(line):
                if token == "SKILL.md":
                    continue
                if not resolve(path, token).is_file():
                    missing.append(f"{path}:{number} {token}")
        self.assertEqual(missing, [])

    def test_readme_folders(self):
        folders = [
            token for path, _, line in self.lines
            if path == self.docs["README"] and line.startswith("**Files:**")
            for token in re.findall(r"`([^`]+)`", line)
        ]
        expected = {
            "deal-review-and-close-plan", "discovery-and-buying-group",
            "negotiation-and-champion", "sales-sequences",
        }
        self.assertCountEqual(folders, [f"{SKILLS}/{name}/" for name in expected])
        for folder in folders:
            self.assertTrue(Path(folder).is_dir(), folder)

    def test_script_claims(self):
        docs = {self.docs["CLAUDE"], self.docs["README"]}
        claims = [f"{path}:{number}" for path, number, line in self.lines
                  if path in docs and re.search(r"\bscripts?\b", line, re.I)]
        self.assertEqual(claims, [])

    def check_punctuation(self, pattern, allowed=None):
        hits = []
        for path, number, line in self.lines:
            if path.suffix not in {".md", ".json"}:
                continue
            if path == PRINCIPLES:
                if allowed and line == allowed.get(number):
                    continue
                # The exact inline label is required. Check the rest of the line too.
                if number == LABEL_LINE:
                    line = line.replace(UNVERIFIED, " " * len(UNVERIFIED), 1)
            for match in re.finditer(pattern, line):
                hits.append(f"{path}:{number}:{match.start() + 1}")
        if hits:
            self.fail(f"{len(hits)} hits\n" + "\n".join(hits))

    def test_inline_label(self):
        count = sum(
            line.count(UNVERIFIED) for path, number, line in self.lines
            if path == PRINCIPLES and number == LABEL_LINE
        )
        self.assertEqual(count, 1, "Restore the original inline Unverified label")

    def test_em_dashes(self):
        self.check_punctuation(r"\u2014")

    def test_en_dashes(self):
        self.check_punctuation(r"\u2013")

    def test_spaced_hyphens(self):
        self.check_punctuation(r"\S\s+\x2d\s+\S")

    def test_exclamations(self):
        self.check_punctuation(r"\x21", {
            182: '- "Great question\x21"',
            184: '- "Certainly\x21"',
            185: '- "Absolutely\x21"',
        })


if __name__ == "__main__":
    unittest.main(verbosity=2)
