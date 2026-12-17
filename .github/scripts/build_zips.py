"""Build one ZIP per skill: every top level folder with a SKILL.md becomes dist/<folder>.zip."""
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / "dist"


def tracked_files(folder):
    # Only files known to git, so local leftovers never end up in a ZIP.
    out = subprocess.run(
        ["git", "ls-files", "-z", "--", folder],
        cwd=ROOT, check=True, capture_output=True,
    ).stdout.decode("utf-8")
    return sorted(f for f in out.split("\0") if f)


def main():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    skills = sorted(p.parent.name for p in ROOT.glob("*/SKILL.md"))
    if not skills:
        sys.exit("No skill folders found.")

    DIST.mkdir(exist_ok=True)
    for old in DIST.glob("*.zip"):
        old.unlink()

    for skill in skills:
        text = (ROOT / skill / "SKILL.md").read_text(encoding="utf-8")
        match = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
        name = re.search(r"^name:\s*(\S+)", match.group(1), re.M) if match else None
        if not name or name.group(1).strip("\"'") != skill:
            sys.exit(f"{skill}/SKILL.md: the name in the header must be '{skill}'.")
        if f"/{skill}.zip" not in readme:
            print(f"::warning file=README.md::No download link for {skill}")

        files = tracked_files(skill)
        with zipfile.ZipFile(DIST / f"{skill}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for f in files:
                z.write(ROOT / f, f)
        print(f"{skill}.zip: {len(files)} files")


if __name__ == "__main__":
    main()
