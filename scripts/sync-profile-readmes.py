#!/usr/bin/env python3
"""Generate the profile README files from PROFILE_README_SOURCE.md."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "PROFILE_README_SOURCE.md"
BLOCK_PATTERN = re.compile(
    r"<!-- README:(vi|en):start -->\r?\n(.*?)\r?\n<!-- README:\\1:end -->",
    re.DOTALL,
)
OUTPUTS = {"vi": ROOT / "README.md", "en": ROOT / "README.en.md"}


def main() -> int:
    source = SOURCE.read_text(encoding="utf-8")
    blocks = {language: body.rstrip() + "\n" for language, body in BLOCK_PATTERN.findall(source)}

    missing = set(OUTPUTS) - set(blocks)
    if missing:
        print(f"Missing README source block(s): {', '.join(sorted(missing))}", file=sys.stderr)
        return 1

    for language, destination in OUTPUTS.items():
        destination.write_text(blocks[language], encoding="utf-8", newline="\n")
        print(f"Updated {destination.relative_to(ROOT)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
