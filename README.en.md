<img src="assets/logo.svg" width="296" alt="Skill Radar">

# Skill Radar

**Find the right Codex skill for your task before you start.**

Skill Radar recommends, compares, and explains agent skills you already have. Ask in plain language and get a recommendation, the reason it fits, and a prompt you can use next.

[简体中文](README.md)

## Try it

In Codex, type `$`, select `skill-radar`, and describe the task.

```text
$skill-radar I need to edit an existing PowerPoint deck and keep its slide master. Which skill should I use?
```

If `$pptx` is available, Skill Radar can recommend it and explain how its support for editing existing `.pptx` decks fits the task. Results depend on the skills visible in your workspace.

## Install for Codex

Run the following command with a version of GitHub CLI that supports `gh skill`. [GitHub CLI install reference](https://cli.github.com/manual/gh_skill_install)

```sh
gh skill install lucaschang17/skill-radar skill-radar --agent codex --scope user
```

For a manual install, download or clone the repository and run the command for your shell from the repository root.

**Windows PowerShell**

```powershell
New-Item -ItemType Directory -Force -Path "$HOME/.agents/skills" | Out-Null
Copy-Item -Recurse -Force -LiteralPath './skills/skill-radar' -Destination "$HOME/.agents/skills/"
```

**macOS or Linux**

```sh
mkdir -p ~/.agents/skills
cp -R ./skills/skill-radar ~/.agents/skills/
```

For project-only use, copy the whole `skill-radar` folder into the project's `.agents/skills/` directory. If `skill-radar` does not appear in the `$` picker, restart Codex. [Codex skills documentation](https://learn.chatgpt.com/docs/build-skills)

## Other ways to use it

| Goal | Prompt |
| --- | --- |
| Compare skills | `$skill-radar Compare the PowerPoint skills available in this project.` |
| Take inventory | `$skill-radar List my data skills by cleaning, analysis, and visualization.` |
| Choose and continue | `$skill-radar Pick the right skills to turn this PDF table into Excel, then do the task.` |

[More use cases and bilingual prompts](assets/use-cases.md)

Skill Radar starts with the skills visible in the current session. It reads the strongest candidates to confirm their scope and distinguishes skills with the same name by source or path. If the session list is incomplete, the optional inventory script queries the Codex catalog for the current workspace. That lookup needs Python 3 and `codex` on your `PATH`. [Codex App Server reference](https://learn.chatgpt.com/docs/app-server)

[Skill definition](skills/skill-radar/SKILL.md) · [Inventory script](skills/skill-radar/scripts/list_skills.py)

## License

This project is available under the [MIT License](LICENSE).
