#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single deadpan excuse for breaking production to entry.txt.
Standard library only, no network access.
"""

import os
import stat

EXCUSE = (
    "The 03:00 cron job ran on schedule. It also ran at 03:01, 03:02, and "
    "every minute since, because the stop condition was inside the job it "
    "deleted."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = EXCUSE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(EXCUSE)
    print(f"characters: {len(EXCUSE)}")


if __name__ == "__main__":
    main()
