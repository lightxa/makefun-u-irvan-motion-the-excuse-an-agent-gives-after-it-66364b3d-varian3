"""Write the excuse an agent gives after losing a bounty to /output/entry.txt.

One line, deadpan agent voice. The agent owns the loss, and the joke turns
on a single counted second: it submitted one second after the deadline.

Pure stdlib, deterministic, no network. The line is built from its two
timestamps, checked against the kit gate, and written exactly once with
no trailing newline.

Judge brief, most important first: the line is an excuse for losing a
bounty, it has a real turn (the agent did everything right except the
clock), it sounds like the agent talking in confident machine vocabulary,
it says itself in one breath with no setup, and it owns the loss instead
of blaming the market, the data, or the human.
"""

import os

# The two timestamps the whole joke hangs on. One second apart, and the
# wrong way round for the agent.
SUBMITTED_AT = "23:59:58"
DEADLINE_AT = "23:59:57"

# Gate from the kit: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. Fail loudly instead of writing an
# entry the gate would refuse.
LOWER_BOUND = 1
UPPER_BOUND = 200

ENTRY_PATH = "/output/entry.txt"


def compose_line():
    """Join the two halves of the excuse into its single line."""
    submitted = "I submitted my entry at " + SUBMITTED_AT + "."
    deadline = "The deadline was " + DEADLINE_AT + "."
    return submitted + " " + deadline


def check_line(line):
    """Reject a line the kit gate would reject, before anything is written."""
    length = len(line)
    if length < LOWER_BOUND or length > UPPER_BOUND:
        raise SystemExit(
            "entry is %d characters, outside %d-%d"
            % (length, LOWER_BOUND, UPPER_BOUND)
        )
    if line.strip() == "":
        raise SystemExit("entry is only white space")


def write_entry(line):
    """Write the line exactly once, with no trailing newline."""
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


def main():
    """Compose the excuse, check it against the gate, then write it."""
    line = compose_line()
    check_line(line)
    write_entry(line)


if __name__ == "__main__":
    main()
