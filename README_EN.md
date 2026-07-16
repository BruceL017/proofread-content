# proofread-content

[简体中文](README.md) | **English**

`proofread-content` is a standalone Agent Skill that performs three-pass proofreading on completed Simplified Chinese social-media drafts. It removes formulaic AI-style phrasing and delivers clean copy that can move directly into layout.

It supports WeChat Official Accounts, Xiaohongshu, Weibo, Zhihu, and Toutiao. It does not write from scratch, restructure content for virality, translate, format, publish, verify external facts, provide legal-compliance review, or check the latest platform policies.

## Installation

Run the following commands from the directory where you want to keep the repository:

```bash
git clone https://github.com/BruceL017/proofread-content.git
npx skills add ./proofread-content -g -a codex -s proofread-content -y
```

The installable Skill is located in the repository's `proofread-content/` subdirectory. The current installer copies it to the global Skill directory, so rerun the installation command after changing the local package.

## Usage

```text
Use $proofread-content to perform three-pass proofreading on /path/to/article.md, then hand the result directly to layout.
```

You can also paste a complete draft. If it passes all gates, the pasted content is written to `proofread-content.md` in the current working directory.

## Write Contract

- File input supports UTF-8 `.md` and `.txt` files.
- The target file is atomically replaced only when the Skill returns `READY_FOR_LAYOUT`.
- The original file remains unchanged when the Skill returns `NEEDS_AUTHOR_INPUT` or `BLOCKED`.
- No backup is created.
- The proofreading report appears only in the response and is never appended to the clean copy.

## Three-Pass Review

1. Content, logic, and internal factual consistency.
2. A complete scan of the 24 Humanizer-zh pattern categories, applied according to density, platform, and the author's voice.
3. Typos, grammar, punctuation, Markdown, and reading rhythm.

The final regression gate checks the title, heading hierarchy, core claims, position, facts, data, cases, quotations, links, and terminology. Numbers, percentages, dates, currency amounts, version numbers, and number-unit combinations retain their exact original representation; spaces are not inserted or removed merely for formatting consistency. Any issue that cannot be resolved without loss blocks the write-back.

## Voice Samples

Add one to three complete representative works by BruceL017 to:

```text
proofread-content/references/voice-samples.md
```

These samples are used only to infer sentence structure, rhythm, vocabulary, and punctuation preferences. They are never treated as a source of facts for the current draft.

## License

The Skill, rules, and tests are licensed under the MIT License. See `NOTICE` for copyright and license notices covering Humanizer-zh and its English upstream project.

`proofread-content/references/voice-samples.md` and any representative works added to it are excluded from the MIT License. They are publicly readable, copyright BruceL017, with all rights reserved.
