"""Local Git challenge checker. Run after committing participant.md on workshop/setup."""
import subprocess
from pathlib import Path
import re

# The checker always runs Git in the workshop repository, even when invoked
# from a different working directory.
ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    """Run a read-only Git command and capture its output for inspection."""
    return subprocess.run(["git", *args], cwd=ROOT, text=True, capture_output=True)


def main():
    # Read the committed file, not an unstaged working copy.
    file_exists = git("cat-file", "-e", "HEAD:participant.md").returncode == 0
    committed_text = git("show", "HEAD:participant.md").stdout if file_exists else ""
    has_question = bool(re.search(r"^[ \t]*Research question:[ \t]*\S.*$", committed_text,
                                  re.IGNORECASE | re.MULTILINE))

    # Each independent check provides immediate feedback without modifying Git.
    checks = {
        "Repository initialized": git("rev-parse", "--is-inside-work-tree").stdout.strip() == "true",
        "Current branch is workshop/setup": git("branch", "--show-current").stdout.strip() == "workshop/setup",
        "participant.md committed": file_exists,
        "File contains a nonempty research question": has_question,
    }
    for label, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}  {label}")

    # The exit code is zero only when all checks pass.
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
