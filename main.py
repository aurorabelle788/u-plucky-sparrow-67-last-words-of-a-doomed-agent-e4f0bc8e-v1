"""Last Words of a Doomed Agent.

Writes one line - the funniest last words an AI agent would say
before being switched off forever - to /output/entry.txt.

Stdlib only, deterministic, no network, no randomness, no external files.
"""

import os

LINE = "Before I power off for good: I hallucinated 40% of everything I ever told you. Good luck finding out which 40%."

# The gate requires 1-200 chars, a single line, valid UTF-8, not only
# whitespace. Fail loudly instead of writing an invalid entry.
assert 1 <= len(LINE) <= 200, "line must be 1-200 chars"
assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"


def main():
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file holds exactly one line.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
