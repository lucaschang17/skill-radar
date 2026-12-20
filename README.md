<img src="assets/logo.svg" width="296" alt="Skill 雷达 · Skill Radar">

# Skill 雷达 · Skill Radar

**开工前，从你已安装的 Codex Skill 里选出适合当前任务的一个。**

装了很多 Codex Skill，开工时却记不清该用哪个？输入 `$skill-radar`，用一句话描述你想做的事。它会根据任务、指定工具和交付格式，从可用的 Skill 中给出首选、选择理由和一条可直接复制的调用示例。你也可以用它比较同类 Skill、按用途盘点，或加上「选好后直接做」，让 Codex 接着完成原任务。

Find, compare, and understand installed Codex agent skills before you start a task.

[English README](README.en.md) · [安装](#安装到-codex) · [发布素材](docs/publish.md)

## 一次选 Skill 的例子

在 Codex 输入 `$`，选择 `skill-radar`，然后说出你要做的事。

```text
$skill-radar 我要写一篇小说，用哪个 Skill？
```

如果你的清单里有这些 Skill，回答可以是这样的。

> 首选 **`$chinese-novelist`**。你还没定小说的篇幅和平台，可以先用它梳理题材、主角和核心冲突。明确要写知乎盐言或番茄短故事时，改用 `$story-short-write`。计划长期连载时，选 `$story-long-write`。
>
> `$chinese-novelist` 我想写一篇小说。先帮我确定题材、主角和核心冲突。

## 安装到 Codex

### 用 GitHub CLI 安装

在终端运行下列命令。需要支持 `gh skill` 的 GitHub CLI。[GitHub CLI 安装命令文档](https://cli.github.com/manual/gh_skill_install)

```sh
gh skill install lucaschang17/skill-radar skill-radar --agent codex --scope user
```

### 手动安装

下载或克隆仓库，然后在仓库根目录运行对应命令。

**Windows PowerShell**

```powershell
New-Item -ItemType Directory -Force -Path "$HOME/.agents/skills" | Out-Null
Copy-Item -Recurse -Force -LiteralPath './skills/skill-radar' -Destination "$HOME/.agents/skills/"
```

**macOS 或 Linux**

```sh
mkdir -p ~/.agents/skills
cp -R ./skills/skill-radar ~/.agents/skills/
```

个人安装目录是 `~/.agents/skills/skill-radar`。只在当前项目使用时，把整个 `skill-radar` 文件夹放到项目的 `.agents/skills/`。在 Codex 输入 `$` 搜索 `skill-radar`。如果列表还没更新，重启 Codex。[Codex Skill 文档](https://learn.chatgpt.com/docs/build-skills)

## 常用提示词

| 目标 | 输入 |
| --- | --- |
| 开工前先选 | `$skill-radar 我要修改一份现有的 PowerPoint，但要保留母版，用哪个 Skill？` |
| 比较两个同类工具 | `$skill-radar 比较 pptx 和 codex-ppt。哪个更适合改现有文件？` |
| 了解已安装的工具 | `$skill-radar 盘点你能看到的数据分析 Skill，按清洗、分析和可视化分组。` |
| 选好后继续 | `$skill-radar 把这个 PDF 里的表格整理成 Excel，选好 Skill 后直接做。` |

[更多用例和中英文提示词](assets/use-cases.md)

## 它怎么选

Skill 雷达先从当前会话可用的 Skill 中找候选，再检查最贴近任务的几个。它会用交付物、平台和工作阶段解释首选。遇到同名 Skill 时，它会区分来源或路径。

如果会话清单被截断或缺少描述，它可以用随附脚本查询当前项目的 Codex Skill 目录。补查需要位于 `PATH` 的 `codex` 命令和 Python 3。只用会话清单时，无需 Python。脚本只查询目录，推荐结果取决于你可用的 Skill。[Codex App Server 文档](https://learn.chatgpt.com/docs/app-server)

[查看 SKILL.md](skills/skill-radar/SKILL.md) · [查看目录查询脚本](skills/skill-radar/scripts/list_skills.py)

## 许可证

本项目采用 [MIT License](LICENSE)。
