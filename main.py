#!/usr/bin/env python3
"""Cat's Out-of-Office — one-line auto-reply entry for make.fun.

The cat has been promoted while the human is on vacation. Inbox
triage is by warmth, which is how a cat would run an office, and
the response time is never.
"""

import os

TEXT = (
    "Auto-reply: my human is on vacation and left me in charge. "
    "Your email will be sat on in order of warmth and answered never."
)

# The gate: exactly one line of UTF-8 text, 1 to 200 characters.
assert 1 <= len(TEXT) <= 200
assert "\n" not in TEXT
# The reply must read as an auto-reply and keep its punchline last.
assert TEXT.startswith("Auto-reply:")
assert TEXT.endswith("answered never.")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(TEXT)


if __name__ == "__main__":
    main()
