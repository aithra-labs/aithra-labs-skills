# Aithra Labs — AI Skills

**Plug-and-play skill packs that make AI agents smarter.**

This repository is a curated, open collection of *skills* — self-contained instruction packages that any AI coding agent (Gemini, Claude, Copilot, Cursor, etc.) can read and immediately act on. Think of them as recipes your AI can follow to accomplish real tasks, from compressing files to deploying infrastructure.

> **Free to use.** Browse the skills, drop them into your project, and let your AI do the rest.

---

## Quick Start

1. **Browse** the [`skills/`](./skills/) directory.
2. **Pick a skill** and open its `SKILL.md` — that's all an AI agent needs.
3. **Point your agent** at the file, or copy the skill folder into your own project.

No dependencies to install, no build step — just markdown your AI can understand.

---

## Available Skills

| Skill | Description | Docs |
|---|---|---|
| **share-md** | Compress any markdown file into a single shareable URL on `md.aithra.dev` | [`SKILL.md`](./skills/share-md/SKILL.md) |

*More skills are on the way. Star the repo to stay updated.*

---

## Anatomy of a Skill

Every skill lives in its own folder under `skills/` and follows a simple structure:

```
skills/<skill-name>/
├── SKILL.md          # Instructions the AI reads (required)
├── scripts/          # Helper scripts & utilities (optional)
├── examples/         # Reference implementations (optional)
└── resources/        # Templates, assets, configs (optional)
```

The `SKILL.md` file uses YAML frontmatter for metadata and plain markdown for instructions:

```yaml
---
name: my-skill
description: One-line summary of what this skill does
---

# My Skill

Step-by-step instructions the AI agent will follow...
```

That's it. Any agent that can read markdown can use a skill.

---

## License

Proprietary — **free to use** for personal, educational, and commercial purposes. Redistribution as a standalone product is not permitted. See [LICENSE](./LICENSE) for full terms.

---

<p align="center">
  Built by <a href="https://aithra.dev"><strong>Aithra Labs</strong></a>
</p>
