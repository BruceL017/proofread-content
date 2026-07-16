# proofread-content

**简体中文** | [English](README_EN.md)

`proofread-content` 是一个可独立安装的 Agent Skill，对已经成稿的简体中文自媒体内容执行三轮审校，
去除模板化 AI 表达，并交付可以直接进入排版流程的净稿。

支持微信公众号、小红书、微博、知乎和头条号。它不负责从零写作、爆款重构、翻译、排版、发布、
外部事实核查、法律合规或平台最新政策检查。

## 安装

在希望保存仓库的父目录下运行：

```bash
git clone https://github.com/BruceL017/proofread-content.git
npx skills add ./proofread-content -g -a codex -s proofread-content -y
```

可安装 Skill 位于仓库的 `proofread-content/` 子目录。当前安装器会复制到全局 Skill 目录；修改本地包后
需重新运行安装命令。

## 调用

```text
使用 $proofread-content，对 /path/to/article.md 做三轮审校，完成后直接交给排版。
```

也可以直接粘贴完整成稿。粘贴输入通过门禁后写入当前工作目录的
`proofread-content.md`。

## 写入契约

- 文件输入支持 UTF-8 `.md` 和 `.txt`。
- 只有返回 `READY_FOR_LAYOUT` 时才会原子覆盖目标文件。
- `NEEDS_AUTHOR_INPUT` 或 `BLOCKED` 时保持原文件不变。
- 不创建备份。
- 审校报告只出现在回复中，不会追加到净稿。

## 三轮审校

1. 内容、逻辑和内部事实一致性。
2. 完整扫描 Humanizer-zh 24 类模式，按密度、平台和作者声口处理。
3. 错别字、语病、标点、Markdown 和阅读节奏。

最终回归会逐项核对标题、层级、观点、立场、事实、数据、案例、引用、链接和术语。
数字、百分比、日期、金额、版本号和数字单位组合保持原文字面形式，不为统一排版插删空格。
任何无法无损解决的问题都会阻止写回。

## 代表作

把 1-3 篇 BruceL017 本人的完整代表作放入：

```text
proofread-content/references/voice-samples.md
```

这些样稿只用于提取句式、节奏、词汇和标点偏好，不会作为当前文章的事实素材库。

## 许可

Skill、规则和测试采用 MIT License。Humanizer-zh 与英文上游的版权和许可声明见
`NOTICE`。

`proofread-content/references/voice-samples.md` 及其中填入的代表作排除在 MIT 之外：
公开可读，版权归 BruceL017 所有，保留全部权利。
