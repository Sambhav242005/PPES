import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK = re.compile(r"!?\[[^\]\n]*\]\(([^\s)]+)\)")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def check(root: Path, tracked: set[str]) -> list[str]:
    errors = []
    for name in sorted(tracked):
        if not name.endswith((".md", ".mdx")):
            continue
        file = root / name
        if not file.is_file():
            errors.append(f"{name}: missing tracked document")
            continue
        fence = None
        for number, line in enumerate(file.read_text(encoding="utf-8").splitlines(), 1):
            marker = FENCE.match(line)
            if marker:
                token, suffix = marker.groups()
                if fence is None:
                    fence = token
                elif token.startswith(fence) and not suffix.strip():
                    fence = None
                continue
            if fence:
                continue
            for match in LINK.finditer(line):
                target = urlsplit(match[1])
                if target.scheme or target.netloc or not target.path:
                    continue
                path = unquote(target.path)
                resolved = ((root if path.startswith("/") else file.parent) / path.lstrip("/")).resolve()
                if not resolved.is_relative_to(root):
                    errors.append(f"{name}:{number}: link leaves repository: {path}")
                    continue
                relative = resolved.relative_to(root).as_posix()
                if relative != "." and relative not in tracked and not any(
                    item.startswith(relative + "/") for item in tracked
                ):
                    errors.append(f"{name}:{number}: missing tracked link target: {path}")
        if fence:
            errors.append(f"{name}: unclosed code fence")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    files = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode().split("\0")
    errors = check(root, set(filter(None, files)))
    for error in errors:
        print(error)
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
