#!/usr/bin/env python3
"""Print one funny sentence: the backup plan for when the Wi-Fi dies."""

import os

SENTENCE = (
    "When the Wi-Fi dies, I hold a tiny funeral for the router, eulogize "
    "every video it ever buffered for me, then resurrect it by unplugging "
    "it — because grief is just tech support with candles."
)


def main() -> None:
    print(SENTENCE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
