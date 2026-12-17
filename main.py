"""Write one cold-email subject-line formula plus a filled example.

The formula leads with the recipient's name, borrows credibility from a
peer company's measured result on a named, concrete leak, and ends with
a short question that invites a reply without spam gimmicks.
"""

import os

FORMULA = (
    "[Name], [peer] cut [specific leak] by [result] "
    "in [timeframe]; [company] next?"
)

# One concrete fill per slot: a named recipient and peer, a leak specific
# enough to picture, and a measured result over a stated timeframe.
SLOTS = {
    "[Name]": "Maya",
    "[peer]": "Loopcart",
    "[specific leak]": "mobile checkout drop-off",
    "[result]": "23%",
    "[timeframe]": "11 days",
    "[company]": "Northwind",
}


def fill(formula, slots):
    """Fill every slot, so the example follows the formula exactly."""
    example = formula
    for slot, value in slots.items():
        if slot not in example:
            raise ValueError(f"slot {slot} is not in the formula")
        if not value.strip() or "[" in value or "]" in value:
            raise ValueError(f"slot {slot} has no concrete fill")
        example = example.replace(slot, value, 1)
    if "[" in example or "]" in example:
        raise ValueError("an unfilled slot remains in the example")
    # The proof slots must carry numbers, not vague praise.
    for slot in ("[result]", "[timeframe]"):
        if not any(ch.isdigit() for ch in slots[slot]):
            raise ValueError(f"slot {slot} must state a number")
    return example


EXAMPLE = fill(FORMULA, SLOTS)
ENTRY = f"Formula: {FORMULA}\nExample: {EXAMPLE}"


def check(text, example):
    """Enforce the gate and the brief's length limits."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-280")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    words = len(text.split())
    if words >= 40:
        raise ValueError(f"entry is {words} words, limit is under 40")
    # A subject line must read at a glance in an inbox list, where
    # roughly 80 characters show before truncation on desktop.
    if len(example) > 80:
        raise ValueError(f"example subject is {len(example)} characters")
    return words


def write_entry(text, directory="/output"):
    """Write entry.txt atomically; chmod the file, never the directory."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    tmp = os.path.join(directory, ".entry.txt.tmp")
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)
    os.chmod(path, 0o644)
    return path


def main():
    check(ENTRY, EXAMPLE)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
