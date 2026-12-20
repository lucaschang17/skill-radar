---
name: skill-radar
description: Recommend, compare, or explain installed Codex skills when asked which skill to use, what a skill does, or which skills are available. 开工前帮我选 Skill、比较同类 Skill、解释用途，或按任务盘点已安装的 Skill。
license: MIT
---

# Skill 雷达

## 确认用户要什么

- 用户问「该用哪个 Skill」，给推荐和一句可以直接复制的调用示例。用户要求「选好直接做」，先说明选择，再读入适用的 Skill 并按原任务范围继续。
- 用户问某个 Skill 的用途或几项的区别，说明它们各自能做什么、适合什么情况。用户要求盘点时，按用途归组，标明清单覆盖的范围。
- 用户只调用 `$skill-radar` 时，优先沿用对话里的任务。确实没有任务信息，再问「你准备做什么？」。

## 从当前可用的 Skill 里找

1. 提取当前动作、交付物、指定平台和限制。按动作和交付物搜中英文同义词与文件格式。例如编辑 PowerPoint 可搜 `edit`、`slides`、`presentation` 和 `pptx`。
2. 先用当前会话的 Skill 清单。清单被截断、缺少候选描述或用户要盘点时，用下方的本机查询补充结果。会话可用的插件 Skill 即使未出现在本机查询结果里，也保留为候选。同名但来自不同路径的条目分别比较。
3. 先读描述，再读少量候选的 `SKILL.md` 核实适用范围和依赖。按用户指定的工具或平台、当前阶段、主要交付物判断。区分创作、拆解、审稿和发布这类相邻任务。优先推荐能完成当前这一步的 Skill。第二个 Skill 需要承担独立阶段或交付物。把 `skill-radar` 排除在推荐结果之外。
4. 给出首选 `$skill-name`，用一句话说明为什么适合当前任务。目标明确但细节未定时，优先给能覆盖当前阶段的通用 Skill，再说明什么条件会让你改选专用 Skill。没有可靠选择时，问一个能区分候选的问题。同名时标注来源或路径。
5. 推荐时保持只读。需要用户显式调用的 Skill，提示用 `$` 选中对应项。找不到合适项时，说明查过的范围。用户已要求执行时，可继续用常规方式完成原任务。

## 查询本机目录

从当前任务的工作目录调用随附的 [目录查询脚本](scripts/list_skills.py)。把示例里的脚本路径替换成相对于本 `SKILL.md` 的实际绝对路径。脚本需要 Python 3 和可用的 `codex` 命令。macOS 或 Linux 可用 `python3`。

```sh
python -X utf8 "<skill-radar directory>/scripts/list_skills.py" -- slides presentation pptx
```

各搜索词独立匹配，命中任意一个就会返回。结果顺序反映词面匹配，按任务重新判断适配度。无搜索词时按名称分页列出，默认显示最多 20 条。用 `--offset` 和 `--limit` 读取更多页。`total_matches` 是匹配总量。`discovery_errors` 大于零时，盘点结果须说明目录可能有缺项。

脚本不可用时，读取会话列出的候选或用户指定目录中的 `SKILL.md` frontmatter。可补查项目和用户的 `.agents/skills`，以及现有的 Codex 用户 `skills` 目录。把只在磁盘找到的条目标注为「启用状态未确认」。结论只覆盖已查范围。
