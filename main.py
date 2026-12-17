"""The One Reply That Ends Any Group-Chat Argument — entry program.

Three original candidates drafted in this session:

1. "You've spent 47 minutes and 83 messages on a $6 pizza topping.
   Split it, order both, and let the garlic bread mediate."
   Rejected: concrete and funny, but it only fits food fights, so it
   cannot plausibly end *any* group-chat argument.

2. "Truce terms: ten minutes of silence, then one sentence and a snack
   each. Typing early means cleanup duty and apologizing to the router."
   Rejected: the router twist is cute, yet the reply is a procedure
   people must agree to, and it needs follow-up to work.

3. "New rule: every reply starts 'You might be right because…'
   Watch this argument suddenly remember laundry, rent, and a 7 a.m. alarm."
   Chosen: it works on any topic because it changes how the next
   message must begin, forcing each side to state the other's case;
   the concrete laundry/rent/alarm tail gives the laugh and the exit.
   22 words, inside the 25-word brief and the 280-character gate.
"""

import os
from pathlib import Path

ENTRY = (
    "New rule: every reply starts 'You might be right because…' "
    "Watch this argument suddenly remember laundry, rent, and a 7 a.m. alarm."
)


def output_path() -> Path:
    """Return where the grader expects the entry text."""
    directory = Path(os.environ.get("OUTPUT_DIR", "/output"))
    return directory / "entry.txt"


def main() -> None:
    # Gate checks from the brief: at most 25 words, 1-280 characters.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
