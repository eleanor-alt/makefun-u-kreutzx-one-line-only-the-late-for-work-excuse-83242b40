"""One Line Only: The Late-for-Work Excuse Contest — make.fun entry.

Writes a single funny excuse for being late to work, of at most
120 characters, to /output/entry.txt.

Python 3.13, standard library only. Deterministic: the same
sentence is written on every run.
"""

from pathlib import Path

# The entry: one sentence, a concrete detail, and a twist that
# escalates — the parrot didn't just mimic the alarm, it snoozed it.
ENTRY = (
    "Sorry I'm late \u2014 my neighbour's parrot learned my alarm "
    "clock's ringtone and snoozed it three times before I woke up."
)

MAX_CHARS = 120
TERMINATORS = (".", "!", "?")


def validate(text: str) -> None:
    """Enforce the gate: 1-120 chars, one sentence, no hidden newlines."""
    if not text.strip():
        raise SystemExit("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if any(ch in text for ch in "\r\n"):
        raise SystemExit("entry must be a single line")
    terminators = sum(text.count(t) for t in TERMINATORS)
    if terminators != 1 or not text.endswith(TERMINATORS):
        raise SystemExit("entry must be exactly one sentence")


def main() -> None:
    text = ENTRY.strip()
    validate(text)

    out_path = Path("/output") / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text + "\n", encoding="utf-8")

    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
