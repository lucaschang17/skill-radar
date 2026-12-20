# 在 GitHub 发布 Skill 雷达

## 上传仓库文件

如果你拿到的是发布 ZIP，先解压，再把 `README.md`、`README.en.md`、`LICENSE` 和 `assets/`、`docs/`、`skills/` 上传到 GitHub 仓库根目录。保留文件夹结构，让 GitHub 首页显示 README，并让安装命令找到 `skills/skill-radar/SKILL.md`。[GitHub 上传文件说明](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository)

## 设置仓库首页

**仓库名**　`skill-radar`

**About 简介**

```text
Find the right Codex skill before you start. Recommend, compare, and browse installed agent skills. 开工前选对 Skill。
```

**Topics**

```text
agent-skills, codex, codex-skills, openai-codex, skill-discovery
```

把 Topics 填到仓库首页的 **About**。GitHub 支持按名称、简介、README 和 Topics 搜索仓库。[仓库搜索](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories) · [仓库 Topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics)

在 **Settings → General → Social preview** 上传 [`social-preview.png`](../assets/social-preview.png)。分享仓库链接时，支持链接预览的平台可以显示这张图。[GitHub 分享预览设置](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)

横版标识适合 README 和发布帖。[横版 Logo（SVG）](../assets/logo.svg) · [横版 Logo（PNG）](../assets/logo.png) · [方形图标（SVG）](../skills/skill-radar/assets/icon.svg)

## 生成可安装的发布版本

推送到公开仓库后，在仓库根目录运行 `gh skill publish --dry-run` 检查打包。准备发布时运行 `gh skill publish`，按提示选择 tag 并创建 Release。外部读者可以用 [README 中的安装命令](../README.md#用-github-cli-安装) 安装。[GitHub CLI 发布命令文档](https://cli.github.com/manual/gh_skill_publish)

单独分享 `skills/skill-radar` 时，把其中的 `LICENSE` 一起带上。[MIT 许可证](../LICENSE)

## 发布帖文案

> 我做了一个 Codex Skill，叫 **Skill 雷达**。装了很多 Skill，开工前只要输入 `$skill-radar`，再说一句你想做的事，就能看到该用哪个、为什么适合，以及下一句怎么调用。比如「我要写一篇小说，用哪个 Skill？」它会根据你的已安装清单，区分通用创作、平台短篇和长篇连载。

> **Skill Radar** helps you pick a Codex skill before starting a task. Describe what you want to do, and it recommends a skill from your own catalog with a reason and a prompt you can use next.

发布时在文案末尾附上仓库地址。共享的演示可以用首页的小说案例或英文版的 PowerPoint 案例。[中文演示](../README.md#一次选-skill-的例子) · [English demo](../README.en.md#try-it)
