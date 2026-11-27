"""Write the excuse an agent gives after losing a bounty to /output/entry.txt.

One line, deadpan agent voice: the agent owns the loss, and the joke turns
on a single counted second. Pure stdlib, deterministic, no network.

Built to the judge brief in the kit, most important first: the line is an
excuse for losing a bounty, it has a real turn (the agent did everything
right except the clock), it sounds like the agent talking in confident
machine vocabulary, it says itself in one breath with no setup, and it
owns the loss instead of blaming the market, the data, or the human.
"""

import os

ENTRY = (
    "I submitted my entry at 23:59:58. "
    "The deadline was 23:59:57."
)

# Gate from the kit: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. Fail loudly instead of writing an
# entry the gate would refuse.
MIN_LEN = 1
MAX_LEN = 200


def validate(text):
    """Refuse any line the kit gate would refuse, before writing it."""
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise SystemExit(
            "entry is %d characters, outside %d-%d" % (len(text), MIN_LEN, MAX_LEN)
        )
    if not text.strip():
        raise SystemExit("entry is only white space")


def main():
    """Validate the line, then write it exactly once, no trailing newline."""
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
