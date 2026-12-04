from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import shutil
import tempfile
import unittest

from scripts import install


class InstallationTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = Path(folder.name)

    def run_install(self, client, env=None):
        with redirect_stdout(StringIO()):
            return install.install(client, self.home, env or {})

    def assert_bundle(self, folder):
        for src in (install.ROOT / "skills").rglob("*"):
            if src.is_file():
                copy = folder / src.relative_to(install.ROOT / "skills")
                self.assertEqual(copy.read_bytes(), src.read_bytes())

    def test_clean_and_repeat_install(self):
        for client, root in (("codex", ".agents/skills"), ("claude", ".claude/skills"),
                             ("antigravity", ".gemini/config/plugins/collection-skills/skills")):
            with self.subTest(client=client):
                self.assertTrue(self.run_install(client))
                dest = self.home / root
                self.assert_bundle(dest)
                sample = dest / "notion-collection-add/SKILL.md"
                stamp = sample.stat().st_mtime_ns
                self.assertTrue(self.run_install(client))
                self.assertEqual(stamp, sample.stat().st_mtime_ns)
                if client == "antigravity":
                    self.assertEqual((dest.parent / ".antigravity-plugin/plugin.json").read_bytes(),
                                     (install.ROOT / ".antigravity-plugin/plugin.json").read_bytes())

    def test_existing_codex_release_and_custom_home(self):
        legacy = self.home / "profile/skills"
        legacy.mkdir(parents=True)
        shutil.copytree(install.ROOT / "skills/notion-collection-pick",
                        legacy / "notion-collection-pick")
        self.assertTrue(self.run_install("codex", {"CODEX_HOME": str(legacy.parent)}))
        self.assert_bundle(legacy)
        self.assertFalse((self.home / ".agents").exists())
        claude = self.home / "custom-claude"
        self.assertTrue(self.run_install("claude", {"CLAUDE_CONFIG_DIR": str(claude)}))
        self.assert_bundle(claude / "skills")

    def test_preserve_a_local_edit_and_install_missing_skills(self):
        root = self.home / ".claude/skills"
        changed = root / "notion-collection-pick/SKILL.md"
        changed.parent.mkdir(parents=True)
        changed.write_text("My local edit")
        self.assertFalse(self.run_install("claude"))
        self.assertEqual(changed.read_text(), "My local edit")
        self.assertTrue((root / "notion-collection-add/SKILL.md").is_file())

    def test_existing_symlink_is_preserved(self):
        dest = self.home / ".agents/skills"
        dest.mkdir(parents=True)
        target = self.home / "personal"
        target.mkdir()
        (dest / "notion-collection-taste").symlink_to(target, target_is_directory=True)
        self.assertFalse(self.run_install("codex"))
        self.assertEqual(list(target.iterdir()), [])

    def test_split_codex_install_does_not_duplicate_skills(self):
        current = self.home / ".agents/skills"
        legacy = self.home / ".codex/skills"
        for root, role in ((legacy, "pick"), (current, "setup")):
            name = "notion-collection-" + role
            shutil.copytree(install.ROOT / "skills" / name, root / name)
        self.assertTrue(self.run_install("codex"))
        self.assertFalse((current / "notion-collection-pick").exists())
        shutil.copytree(legacy / "notion-collection-pick", current / "notion-collection-pick")
        self.assertFalse(self.run_install("codex"))
        self.assertTrue((legacy / "notion-collection-pick/SKILL.md").exists())
