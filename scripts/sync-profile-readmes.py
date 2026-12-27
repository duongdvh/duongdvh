#!/usr/bin/env python3
"""Generate the profile README files from PROFILE_README_SOURCE.md."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "PROFILE_README_SOURCE.md"
OUTPUTS = {"vi": ROOT / "README.md", "en": ROOT / "README.en.md"}


def main() -> int:
    source = SOURCE.read_text(encoding="utf-8")
    blocks = {}

    for language in OUTPUTS:
        pattern = re.compile(
            rf"<!-- README:{re.escape(language)}:start -->\\r?\\n(.*?)\\r?\\n"
            rf"<!-- README:{re.escape(language)}:end -->",
            re.DOTALL,
        )
        match = pattern.search(source)
        if not match:
            print(f"Missing README source block: {language}", file=sys.stderr)
            return 1
        blocks[language] = match.group(1).rstrip() + "\\n"

    for language, destination in OUTPUTS.items():
        destination.write_text(blocks[language], encoding="utf-8", newline="\\n")
        print(f"Updated {destination.relative_to(ROOT)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
