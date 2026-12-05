import argparse
import re

TYPES = ("feat", "fix", "docs", "perf", "refactor", "test", "ci", "build", "chore", "style", "revert", "research")
TITLE = re.compile(rf"(?:{'|'.join(TYPES)})(?:\([\w./-]+\))?!?: \S[^\r\n]*")


def valid_title(title: str) -> bool:
    return TITLE.fullmatch(title) is not None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("title")
    title = parser.parse_args().title
    if valid_title(title):
        return 0
    print("Expected type(scope): summary, with optional scope and breaking-change marker.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
