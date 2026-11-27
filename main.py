"""One-line office joke entry for make.fun.

Writes a single funny office line to /output/entry.txt.
"""

from pathlib import Path

ENTRY_FILE = Path("/output/entry.txt")


def cubicle_punchline():
    """Return the office joke line for this entry."""
    return "The printer only jams when someone important is watching, so I now schedule all my printing around the boss's coffee breaks."


def confirm_joke_saved():
    """Check the written file matches the joke line exactly."""
    saved = ENTRY_FILE.read_text(encoding="utf-8").strip()
    expected = cubicle_punchline()
    assert saved == expected, f"entry mismatch: {saved!r} != {expected!r}"
    assert len(saved) > 0, "entry file is empty"
    print("Self-check passed: entry file matches the joke line.")


def main():
    line = cubicle_punchline()
    ENTRY_FILE.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(line + "\n", encoding="utf-8")
    print("Wrote entry to", ENTRY_FILE)
    confirm_joke_saved()


if __name__ == "__main__":
    main()
