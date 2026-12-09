#!/usr/bin/env python3
"""Write one Wi-Fi-password punchline to /output/entry.txt.

Stdlib only. Deterministic: the same single line on every run.
"""

import os

LINE = "Our Wi-Fi password is 32 random characters, so guests give up and use their data and the printer hasn't printed since 2023."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    tmp = target + ".tmp"
    data = LINE.encode("utf-8")
    with open(tmp, "wb") as f:
        f.write(data)
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
