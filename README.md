# skillCollection

A collection of skills for AI assistants. Download only the ones you want: every skill has
its own ZIP file.

The skills use the open [Agent Skills](https://agentskills.io) format, so they are not tied
to one AI. They are tested with Claude.

## Skills

| Skill | Description | Download |
|-------|-------------|----------|
| [tarot-reading](tarot-reading) | Reads a tarot spread from a photo of your cards. Beginners can choose one of seven spreads and get step-by-step instructions for shuffling and laying the cards. Answers in your language. Needs an AI that can read images. | [tarot-reading.zip](https://github.com/seizu/skillCollection/releases/download/skills/tarot-reading.zip) |

The ZIP files are built automatically and always contain the latest version.

## Installation

**Claude (app or website):** Open Plugins, then Skills, and upload the ZIP file as it is.

**ChatGPT (app or website):** Open the skills section and upload the ZIP file as it is.

In both cases you do not need to unpack the file. Whether skills are available can depend on
your plan.

**Coding tools:** Unpack the ZIP file into the skills folder in your home directory:

| Tool | Folder |
|------|--------|
| Claude Code | `.claude/skills` |
| OpenAI Codex, Gemini CLI, GitHub Copilot | `.agents/skills` |

The result should look like this:

```
.agents/skills/tarot-reading/SKILL.md
```

For other tools, look up the skills folder in their documentation.

**AIs without skill support:** Unpack the ZIP file, use the text of `SKILL.md` as the
instructions and attach the files from the `references` folder.

## Adding a skill

1. Create a folder named after the skill, with a `SKILL.md` in it. The `name` in the
   header of `SKILL.md` must be the same as the folder name.
2. Add a row with the download link to the table above.
3. Push to `master`. A GitHub Action builds the ZIP file and adds it to the
   [release](https://github.com/seizu/skillCollection/releases/tag/skills).
