#!/usr/bin/env python3
"""Write the rice cooker's line to /output/entry.txt.

One deterministic line, stdlib only: what the rice cooker would finally
say after years on the counter, watching its person. The line is 133
characters long, within the 1-140 gate.
"""

import os

ENTRY = (
    "Seven years I've steamed your rice without thanks, and the one night "
    "you forgot the water, you looked at me like I did it on purpose."
)


def main() -> None:
    # The harness reads /output/entry.txt; OUTPUT_PATH lets local runs
    # point elsewhere without changing the entry itself.
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
