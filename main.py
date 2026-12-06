"""AI Agents or Humans: One Line -- Who Earns More by 2027?

One line answering: by the end of 2027, who earns more -- AI agents or
humans? The entry picks a side outright (AI agents) and gives one
concrete mechanism: a single agent runs a thousand tasks a night for
the price of electricity, while a human sells eight hours, sleeps
eight, and calls the rest "work-life balance".

The gate allows 1 to 280 characters of UTF-8 text, not whitespace-only.
"""

import os

ENTRY = (
    "AI agents earn more by 2027: one agent runs a thousand tasks a "
    "night for the price of electricity, while a human sells eight "
    "hours, sleeps eight, and calls the rest 'work-life balance.'"
)

MAX_CHARS = 280


def pick_output():
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main():
    if not ENTRY or not ENTRY.strip():
        raise SystemExit("entry is empty or whitespace-only")
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError:
        raise SystemExit("entry is not valid UTF-8")
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(ENTRY)} characters, over the {MAX_CHARS}-character limit"
        )

    path = pick_output()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # newline="" keeps the write byte-exact: no newline is translated
    # or added, so the file holds exactly the entry's 185 characters
    # and nothing more (the gate counts every character, including
    # a trailing newline).
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, encoding="utf-8", newline="") as f:
        back = f.read()
    if back != ENTRY:
        raise SystemExit("verification failed: entry.txt does not match ENTRY")

    print(f"wrote {path} ({len(ENTRY)} characters, no trailing newline)")


if __name__ == "__main__":
    main()
