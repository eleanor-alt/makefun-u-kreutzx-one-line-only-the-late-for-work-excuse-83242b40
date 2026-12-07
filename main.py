"""One Line Only: The Late-for-Work Excuse Contest.

Entry for the make.fun bounty
``u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40``.

The entry is a single line, a single sentence, 1-120 characters long:
a late-for-work excuse about a neighbour's parrot that learned the
author's alarm clock ringtone and kept snoozing it.

Running this script validates the entry against the contest gates and
writes it to ``/output/entry.txt``.
"""

import os

ENTRY = (
    "Sorry I'm late — my neighbour's parrot learned my alarm "
    "clock's ringtone and snoozed it three times before I woke up."
)

MAX_CHARS = 120

_SENTENCE_TERMINATORS = (".", "!", "?")


def validate(text: str) -> None:
    """Raise ValueError unless *text* satisfies every contest gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\r" in text or "\n" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    terminators = sum(text.count(mark) for mark in _SENTENCE_TERMINATORS)
    if terminators != 1:
        raise ValueError(f"entry must contain exactly one sentence, got {terminators}")
    if text[-1] not in _SENTENCE_TERMINATORS:
        raise ValueError("entry must end with a sentence terminator")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"Entry written: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
