import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / "proofread-content"
SKILL = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
HUMANIZER = (SKILL_ROOT / "references/humanizer-zh-24.md").read_text(
    encoding="utf-8"
)
PLATFORMS = (SKILL_ROOT / "references/platform-registers.md").read_text(
    encoding="utf-8"
)
VOICE = (SKILL_ROOT / "references/voice-samples.md").read_text(encoding="utf-8")
AGENT = (SKILL_ROOT / "agents/openai.yaml").read_text(encoding="utf-8")


class SkillContractTests(unittest.TestCase):
    def test_frontmatter_has_only_name_and_description(self):
        self.assertTrue(SKILL.startswith("---\n"))
        frontmatter = SKILL.split("---\n", 2)[1]
        keys = set(re.findall(r"^([a-zA-Z0-9_-]+):", frontmatter, re.MULTILINE))

        self.assertEqual(keys, {"name", "description"})
        self.assertIn("name: proofread-content", frontmatter)

    def test_description_covers_triggers_and_exclusions(self):
        frontmatter = SKILL.split("---\n", 2)[1]
        for phrase in (
            "去 AI 味",
            "三轮审校",
            "终稿润色",
            "发布前审校",
            "$proofread-content",
            "Do not use",
            "AI-detector evasion",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, frontmatter)

    def test_three_passes_and_gate_are_ordered(self):
        markers = (
            "### 3. 第一轮：内容与一致性",
            "### 4. 第二轮：去 AI 味与声口",
            "### 5. 第三轮：细节与阅读节奏",
            "### 6. 最终回归门禁",
            "### 7. 原子写回",
        )
        positions = [SKILL.index(marker) for marker in markers]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("CREATE A TODO LIST FOR THE TASKS BELOW", SKILL)

    def test_status_and_transaction_contract_is_explicit(self):
        for value in (
            "READY_FOR_LAYOUT",
            "NEEDS_AUTHOR_INPUT",
            "BLOCKED",
            "原文件保持不变",
            "不创建备份",
            "原子替换",
            "proofread-content.md",
        ):
            with self.subTest(value=value):
                self.assertIn(value, SKILL)

    def test_preservation_and_no_fabrication_are_hard_constraints(self):
        for value in (
            "MUST 保持标题",
            "MUST 原样保留数字",
            "NEVER 发明数字",
            "NEVER 从代表作中搬运事实",
            "不得跨小节搬段",
            "PRESERVATION_LEDGER",
            "HUMANIZER_LEDGER",
        ):
            with self.subTest(value=value):
                self.assertIn(value, SKILL)

    def test_protected_literals_cannot_be_reformatted(self):
        for value in (
            "不得为\n  “统一排版”在这些受保护字面值内部插删空格",
            "原文字面形式",
            "受保护字面形式逐字一致",
            "2026年7月15日",
            "2026 年 7 月 15 日",
            "37 %",
        ):
            with self.subTest(value=value):
                self.assertIn(value, SKILL)

    def test_all_24_humanizer_patterns_exist_once(self):
        numbers = [
            int(value)
            for value in re.findall(r"^### ([0-9]+)\.", HUMANIZER, re.MULTILINE)
        ]
        self.assertEqual(numbers, list(range(1, 25)))

    def test_every_humanizer_pattern_has_a_complete_review_unit(self):
        sections = re.findall(
            r"^### ([0-9]+)\..*?(?=^### [0-9]+\.|\Z)",
            HUMANIZER,
            re.MULTILINE | re.DOTALL,
        )
        self.assertEqual(len(sections), 24)

        for number in range(1, 25):
            match = re.search(
                rf"^### {number}\..*?(?=^### [0-9]+\.|\Z)",
                HUMANIZER,
                re.MULTILINE | re.DOTALL,
            )
            self.assertIsNotNone(match)
            section = match.group(0)
            for marker in ("**信号：**", "**语境门：**", "**安全动作：**", "**例：**", "改前", "改后"):
                with self.subTest(pattern=number, marker=marker):
                    self.assertIn(marker, section)

    def test_humanizer_uses_context_not_absolute_bans(self):
        for value in (
            "不是禁词表",
            "密度",
            "语境",
            "NEVER 为了具体化而补造",
            "内部五维诊断",
            "不向用户展示数值",
        ):
            with self.subTest(value=value):
                self.assertIn(value, HUMANIZER)

    def test_reviewed_reference_rules_cannot_override_preservation(self):
        self.assertNotIn("支持离线编辑", HUMANIZER)
        self.assertIn("NEVER 把带归因的观点升级", HUMANIZER)
        self.assertIn("NEVER 把现有列表合并成段落", HUMANIZER)
        self.assertIn("锁定所有标题文本和大小写", HUMANIZER)
        for check in ("单行式段尾", "揭示答案前机械使用破折号", "本可自明的隐喻"):
            with self.subTest(check=check):
                self.assertIn(check, HUMANIZER)

    def test_all_platform_registers_exist(self):
        for platform in (
            "微信公众号",
            "小红书",
            "微博",
            "知乎",
            "头条号",
            "通用自媒体",
        ):
            with self.subTest(platform=platform):
                self.assertIn(f"## {platform}", PLATFORMS)

    def test_platform_routing_rejects_explicit_unsupported_values(self):
        for document in (SKILL, PLATFORMS):
            with self.subTest(document=document[:30]):
                self.assertIn("用户明确指定其他平台时", document)
                self.assertIn("platform=unknown", document.replace("`", ""))
                self.assertIn("不写回文件", document)

    def test_voice_samples_are_public_but_not_fact_sources(self):
        self.assertIn("1-3 篇", VOICE)
        self.assertIn("NEVER 从样稿搬运事实", VOICE)
        self.assertIn("版权归 BruceL017 所有", VOICE)
        self.assertIn("<!--", VOICE)

    def test_agent_metadata_is_callable(self):
        self.assertIn('display_name: "Proofread Content"', AGENT)
        self.assertIn("$proofread-content", AGENT)

    def test_result_schema_has_stable_early_exit_fields(self):
        for value in (
            "platform: 微信公众号 | 小红书 | 微博 | 知乎 | 头条号 | 通用自媒体 | unknown",
            "source: <输入文件绝对路径 | inline | none>",
            "block_reason",
            "pass_1: <一句话 | not_run>",
        ):
            with self.subTest(value=value):
                self.assertIn(value, SKILL)

    def test_every_branch_uses_the_single_result_subflow(self):
        self.assertIn("### 8. 子流程：输出结果", SKILL)
        self.assertIn("这是唯一允许结束执行的出口", SKILL)
        self.assertIn("没有其他路径可以结束", SKILL)
        self.assertNotRegex(SKILL, r"返回[^\n]*并结束")

    def test_dual_input_requires_one_exclusive_choice(self):
        self.assertIn("明确且排他地指向其中一种输入", SKILL)
        self.assertIn("同时要求处理两者", SKILL)
        self.assertIn("不读取或覆盖任一目标", SKILL)

    def test_blocked_schema_covers_post_gate_write_failures(self):
        self.assertIn("全部硬门禁通过、随后因", SKILL)
        self.assertIn("临时文件或原子写回失败而阻塞时填 `passed`", SKILL)
        self.assertIn("`output` 是 `unchanged`", SKILL)

    def test_forward_test_manifest_covers_required_scenarios(self):
        manifest_path = ROOT / "tests" / "fixtures" / "cases.json"
        cases = json.loads(manifest_path.read_text(encoding="utf-8"))
        platforms = {case["platform"] for case in cases}
        statuses = {case["expected_status"] for case in cases}

        self.assertTrue(
            {"微信公众号", "小红书", "微博", "知乎", "头条号"}.issubset(platforms)
        )
        self.assertTrue(
            {"READY_FOR_LAYOUT", "NEEDS_AUTHOR_INPUT", "BLOCKED"}.issubset(
                statuses
            )
        )
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertTrue((ROOT / "tests" / "fixtures" / case["file"]).is_file())


if __name__ == "__main__":
    unittest.main()
