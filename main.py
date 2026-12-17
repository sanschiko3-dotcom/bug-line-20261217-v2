"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Emits one bug-report subject line whose reporter is plainly to blame,
writing it to entry.txt under MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

SUBJECT = (
    "URGENT: App deleted 4,000 photos the second I pressed "
    "'Delete 4,000 photos' and typed DELETE to confirm"
)

# The gate accepts 1..200 characters of UTF-8 text.
assert 1 <= len(SUBJECT) <= 200


def emit() -> None:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SUBJECT + "\n")


if __name__ == "__main__":
    emit()
