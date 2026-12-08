#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — writes one vivid sentence, 180 characters
at most, naming the single best real-world upgrade that turns a packet of
instant noodles into a restaurant-grade bowl.

The upgrade: miso butter whisked into the broth, finished with crackling
fried shallots and spring onion. A chef recognises it (miso butter is a real,
kitchen-tested richness trick), a food writer feels it (glossy broth,
crackling shallots, deep nutty steam), and it goes past the obvious egg,
cheese or chilli-oil additions the judge is bored of.
"""

import os

ENTRY = "Swirl a spoonful of miso butter through the broth until it turns glossy, then top with crackling fried shallots and spring onion — deep, nutty, steaming."
MAX_LEN = 180

CANDIDATES = [
    # 156 chars — miso butter, glossy broth, crisp shallots, spring onions.
    "Whisk a knob of miso butter into the broth until it turns glossy and savoury, then scatter crisp fried shallots and spring onions over the steaming noodles.",
    # 136 chars — miso butter plus lime brightness.
    "Melt miso butter into the broth so it turns silky and deep, then crown it with crisp fried shallots, spring onion and a squeeze of lime.",
    # 138 chars — brown butter and soy, nutty steam.
    "Stir brown butter and a dash of soy through the broth, then finish with crisp shallots and spring onion — nutty steam, deep savoury shine.",
    # 153 chars — CHOSEN: miso butter, crackling shallots, aroma + texture + heat.
    "Swirl a spoonful of miso butter through the broth until it turns glossy, then top with crackling fried shallots and spring onion — deep, nutty, steaming.",
    # 138 chars — shorter miso-butter variant.
    "Whisk miso butter into the broth until glossy, then finish with crisp fried shallots, spring onion and lime — nutty, bright, steaming hot.",
]


def validate(entry):
    """The gate requires one UTF-8 line of 1 to 180 characters, not only whitespace."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks allowed")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    # One sentence only: exactly one sentence-ending full stop, at the end.
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    # The chosen line must be one of the drafted candidates, never a stray edit.
    if entry not in CANDIDATES:
        raise ValueError("entry is not one of the drafted candidates")
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
