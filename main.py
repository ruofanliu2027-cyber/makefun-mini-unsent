#!/usr/bin/env python3
"""Write one unsent text message to /output/entry.txt."""

import os

ENTRY = (
    "dad, i'm in your driveway with the engine still running because i "
    "drove here on autopilot after getting fired and i still don't know "
    "how to tell you the job you bragged about at church is gone"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
