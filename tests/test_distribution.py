"""Check that a tagged checkout is a complete, installable collection bundle."""
from pathlib import Path
import unittest
from urllib.parse import unquote, urlsplit

import yaml
from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAMES = {"notion-collection-" + role for role in ("add", "pick", "setup", "taste")}


class DistributionTest(unittest.TestCase):
    def test_agent_guide_is_reachable_in_both_languages(self):
        parser = MarkdownIt()
        for page, alternate in (("README.md", "README.ru.md"), ("README.ru.md", "README.md")):
            with self.subTest(page=page):
                document = (ROOT / page).read_text(encoding="utf-8")
                links = {token.attrGet("href") for block in parser.parse(document)
                         for token in block.children or [] if token.type == "link_open"}
                self.assertIn(alternate, links)
                self.assertIn("INSTALL.md", links)

    def test_skill_discovery(self):
        self.assertEqual({p.name for p in SKILLS.iterdir()}, NAMES)
        for name in sorted(NAMES):
            with self.subTest(name=name):
                text = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
                prefix, front, instructions = text.split("---\n", 2)
                self.assertEqual(prefix, "")
                metadata = yaml.safe_load(front)
                self.assertEqual(metadata["name"], name)
                self.assertTrue(metadata["description"].strip())
                self.assertTrue(instructions.strip())
                ui = yaml.safe_load((SKILLS / name / "agents/openai.yaml").read_text(encoding="utf-8"))
                self.assertIn("$" + name, ui["interface"]["default_prompt"])

    def test_packaged_markdown_links(self):
        parser = MarkdownIt()
        pages = [ROOT / "README.md", ROOT / "README.ru.md", ROOT / "README.en.md", ROOT / "INSTALL.md",
                 *SKILLS.rglob("*.md"), *(ROOT / "tests/scenarios").rglob("*.md")]
        for page in pages:
            for block in parser.parse(page.read_text(encoding="utf-8")):
                for token in block.children or []:
                    if token.type not in ("link_open", "image"):
                        continue
                    url = urlsplit(token.attrGet("href" if token.type == "link_open" else "src"))
                    if url.scheme in ("https", "http", "mailto") or not url.path:
                        continue
                    with self.subTest(page=page.relative_to(ROOT), target=url.path):
                        target = (page.parent / unquote(url.path)).resolve()
                        self.assertTrue(target.is_relative_to(ROOT) and target.is_file())
