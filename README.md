# skillCollection

A collection of skills for Claude. Download only the ones you want: every skill has its
own ZIP file.

## Skills

| Skill | Description | Download |
|-------|-------------|----------|
| [tarot-reading](tarot-reading) | Reads a tarot spread from a photo of your cards. Beginners can choose one of seven spreads and get step-by-step instructions for shuffling and laying the cards. Answers in your language. | [tarot-reading.zip](https://github.com/seizu/skillCollection/releases/download/skills/tarot-reading.zip) |

The ZIP files are built automatically and always contain the latest version.

## Installation

**Claude app and claude.ai:** Open the skills section in the settings and upload the ZIP
file as it is. You do not need to unpack it.

**Claude Code:** Unpack the ZIP file into the folder `.claude/skills` in your home
directory. The result should look like this:

```
.claude/skills/tarot-reading/SKILL.md
```

## Adding a skill

1. Create a folder named after the skill, with a `SKILL.md` in it. The `name` in the
   header of `SKILL.md` must be the same as the folder name.
2. Add a row with the download link to the table above.
3. Push to `master`. A GitHub Action builds the ZIP file and adds it to the
   [release](https://github.com/seizu/skillCollection/releases/tag/skills).
