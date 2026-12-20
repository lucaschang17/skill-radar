# Skill 雷达用例 · Skill Radar use cases

在 Codex 输入 `$`，选中 `skill-radar`，然后使用下面的提示词。示例回复假定提到的 Skill 可以在当前会话中使用。

In Codex, type `$`, select `skill-radar`, and use one of the prompts below. The sample replies assume the named skills are available in the current session.

[中文 README](../README.md) · [English README](../README.en.md)

![示例图展示开工前选 Skill、比较 PowerPoint 和 HTML 演示，以及选好后把 PDF 表格整理成 Excel](use-cases.png)

## 开工前选一个 · Pick a skill before starting

```text
$skill-radar 我要写一篇中文小说，还没定篇幅和平台。用哪个 Skill？
```

```text
$skill-radar I want to write a novel in Chinese. I haven't chosen a length or platform. Which skill fits?
```

> 可以先用 `$chinese-novelist` 定题材、主角和核心冲突。确定要写知乎盐言或番茄短故事时，可以选 `$story-short-write`。
>
> 下一句可以输入 `$chinese-novelist 先帮我定题材、主角和核心冲突。`

## 比较同类 Skill · Compare related skills

```text
$skill-radar 比较 pptx 和 slides。我需要修改现有的 PowerPoint，保留母版并交付 .pptx。哪个更合适？
```

```text
$skill-radar Compare pptx and slides. I need to edit an existing PowerPoint, keep its slide master, and deliver a .pptx file. Which skill fits?
```

> `$pptx` 能编辑已有 PowerPoint 文件，符合交付 `.pptx` 的要求。`$slides` 适合交付可在浏览器中打开的 HTML 演示文稿。

遇到同名 Skill 时，在提示词末尾加上「请列出各项的来源和适用范围。」

## 了解一个 Skill · Explain a skill

```text
$skill-radar pptx 能处理哪些任务？给我两个可以直接试的调用示例。
```

```text
$skill-radar What can pptx do? Give me two example prompts I can try.
```

> `$pptx` 可以编辑现有演示文稿，也能提取幻灯片内容。例如 `$pptx 修改第 4 页的标题` 或 `$pptx 提取这份演示文稿的演讲备注`。

## 按用途盘点 · Inventory by purpose

```text
$skill-radar 盘点当前可用的数据类 Skill，按清洗、分析和可视化分组，说明你查了哪些来源。
```

```text
$skill-radar List available data skills by cleaning, analysis, and visualization. Say which sources you checked.
```

回复应列出实际找到的 Skill，并简述各自用途。如果目录查询报错，回复会说明清单可能有缺项。

## 选好后直接做 · Choose and continue

先把 PDF 加到 Codex 会话里，再使用提示词。

```text
$skill-radar 把这份 PDF 里的表格整理成 .xlsx。先说明用哪个 Skill，再直接做。
```

```text
$skill-radar Turn the tables in this PDF into an .xlsx file. Explain which skills fit, then do the task.
```

> 如果两项都可用，可以用 `$pdf` 提取表格，再用 `$xlsx` 整理并生成工作簿。

## 找不到合适的 Skill · When no suitable skill is available

```text
$skill-radar 我要按自研的版式规范生成布局文件。如果找不到专用 Skill，就说明查了哪些来源，再给我一个常规做法。
```

```text
$skill-radar I need to produce a layout file for our internal format. If no dedicated skill fits, tell me where you looked and outline a manual approach.
```

> 如果合适的 Skill 不在已查范围内，回复会说明范围。常规做法可以从读取版式规范和一份样例开始，再据此生成并校验布局文件。
