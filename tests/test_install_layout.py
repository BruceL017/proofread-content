import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / "proofread-content"


class InstallLayoutTests(unittest.TestCase):
    def test_installable_skill_is_nested_and_complete(self):
        self.assertFalse((ROOT / "SKILL.md").exists())

        required = (
            "SKILL.md",
            "agents/openai.yaml",
            "references/humanizer-zh-24.md",
            "references/platform-registers.md",
            "references/voice-samples.md",
            "LICENSE",
            "NOTICE",
        )
        for relative in required:
            with self.subTest(path=relative):
                self.assertTrue((SKILL_ROOT / relative).is_file())

    def test_repository_files_are_present(self):
        for relative in ("README.md", "README_EN.md", "LICENSE", "NOTICE"):
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file())

    def test_readmes_link_to_each_other(self):
        chinese = (ROOT / "README.md").read_text(encoding="utf-8")
        english = (ROOT / "README_EN.md").read_text(encoding="utf-8")

        self.assertIn("**简体中文** | [English](README_EN.md)", chinese)
        self.assertIn("[简体中文](README.md) | **English**", english)

    def test_license_and_third_party_notices_are_packaged(self):
        license_text = (SKILL_ROOT / "LICENSE").read_text(encoding="utf-8")
        notice = (SKILL_ROOT / "NOTICE").read_text(encoding="utf-8")

        self.assertIn("MIT License", license_text)
        self.assertIn("Copyright (c) 2026 BruceL017", license_text)
        self.assertIn("Copyright (c) 2026 歸藏", notice)
        self.assertIn("Copyright (c) 2025 Siqi Chen", notice)
        self.assertIn("voice-samples.md", notice)
        self.assertIn("All rights reserved", notice)


if __name__ == "__main__":
    unittest.main()
