"""A reusable cold-email subject-line formula, with one filled example.

The formula borrows a named peer's measured result and offers the
breakdown, so a busy stranger opens it out of professional envy.
"""

from pathlib import Path

TEXT = (
    "Formula: [Name], [peer company]'s [metric] rose [x%] after [one change] - "
    "want the 3-line breakdown? Example: Maya, Brightpath's reply rate rose 31% "
    "after one subject-line change - want the 3-line breakdown, Maya?"
)
LIMIT_WORDS = 40
SPOT = Path("/output/entry.txt")


def check_text(text):
    """Formula plus filled example, fewer than 40 words in total."""
    if len(text.split()) >= LIMIT_WORDS:
        raise ValueError(f"text runs {len(text.split())} words, limit under {LIMIT_WORDS}")
    for needed in ("Formula:", "[peer company]", "[x%]", "Example:", "31%"):
        if needed not in text:
            raise ValueError(f"text is missing {needed!r}")
    if "\n" in text or text.strip() != text:
        raise ValueError("text must fit on one clean line")


def send():
    check_text(TEXT)
    SPOT.parent.mkdir(parents=True, exist_ok=True)
    SPOT.write_text(TEXT, encoding="utf-8")
    if SPOT.read_text(encoding="utf-8") != TEXT:
        raise OSError("text on disk differs from the source")
    print(f"subject formula written: {len(TEXT)} chars, {len(TEXT.split())} words")


if __name__ == "__main__":
    send()
