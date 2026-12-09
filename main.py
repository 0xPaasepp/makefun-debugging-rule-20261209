"""The One-Sentence Debugging Rule.

Writes a single debugging rule to /output/entry.txt and prints it.

The trap: a step that fails yet reports success. The move: verify the
step's real result before touching any code, because a lie at the
boundary makes every fix that follows chase the wrong bug.
"""

import os

RULE = (
    "When a step fails but reports success, stop and verify its real "
    "result before touching any code \u2014 a lie at the boundary wastes "
    "every fix that follows."
)

OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    text = RULE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("rule must be 1 to 200 characters, got %d" % len(text))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
