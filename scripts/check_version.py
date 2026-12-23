# BETRIEBSART: ci · .github/workflows/version.yml runs it on every pull request and on every push to main
"""One version number for honeyhop: the file VERSION, the README, and the rule that a change to the game raises it.

    python3 scripts/check_version.py                  VERSION and README name the same number, written as number.number.number
    python3 scripts/check_version.py --base <commit>  in addition: a change to anything but documentation raises VERSION
"""
import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORM = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
README_LINE = re.compile(r"\*\*Status: early, version (\S+)\.\*\* .*")


def is_documentation(path):
    """Documentation, the tooling of this repository and VERSION itself do not make a new version of the game."""
    return path in ("VERSION", ".gitignore", "LICENSE") or path.startswith(("docs/", ".github/", "scripts/")) \
        or ("/" not in path and path.endswith(".md"))


def number(text, where):
    line = text[:-1] if text.endswith("\n") else text
    if not FORM.fullmatch(line):
        raise SystemExit(f"{where}: expected one line such as 0.0.2, found {line!r}")
    return tuple(int(part) for part in line.split("."))


def git(*args):
    done = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=False)
    if done.returncode:
        raise SystemExit(f"git {' '.join(args)}: {done.stderr.strip()}")
    return done.stdout


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", help="the commit this change is compared with")
    base = parser.parse_args().base
    text = (ROOT / "VERSION").read_text(encoding="utf-8")
    here, version = number(text, "VERSION"), text.strip()
    status = [line for line in (ROOT / "README.md").read_text(encoding="utf-8").splitlines() if line.startswith("**Status:")]
    if [m and m.group(1) for m in map(README_LINE.fullmatch, status)] != [version]:
        raise SystemExit(f"README.md: expected one line '**Status: early, version {version}.** ...', found {status}")
    if base is None:
        print(f"version {version}: VERSION and README agree")
        return
    changed = [path for path in git("diff", "--name-only", "--no-renames", "-z", base, "HEAD").split("\0") if path]
    game = [path for path in changed if not is_documentation(path)]
    if git("ls-tree", "--name-only", base, "--", "VERSION"):
        before = number(git("show", f"{base}:VERSION"), f"VERSION at {base}")
        if here < before:
            raise SystemExit(f"VERSION went back from {'.'.join(map(str, before))} to {version}")
        if game and here == before:
            raise SystemExit(f"these files changed, but VERSION is still {version}: {', '.join(game)}")
    print(f"version {version}: VERSION and README agree, {len(game)} changed files outside the documentation")


if __name__ == "__main__":
    main()
