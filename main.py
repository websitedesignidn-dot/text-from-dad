"""Text From Dad: one reply, no second line needed.

The entry program writes a single dad text to /output/entry.txt.
The line was picked from twenty internal candidates for the three
things the brief rewards most: it sounds like a real dad typed it,
the laugh lands inside one message, and the angle (a name label
eaten along with the food it was guarding) is specific rather than
a recycled dad joke with the nouns swapped.
"""

from pathlib import Path

# Short enough to read as one thumb-typed text rather than a
# caption, with wide margin under the 160-character gate.
DAD_TEXT = (
    "I put your name on the leftovers so your brother "
    "wouldn't eat them. He ate your name too."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def render() -> str:
    """Return the entry text, refusing anything the gate would reject."""
    text = DAD_TEXT.strip()
    if not text:
        raise ValueError("dad text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"dad text is {len(text)} chars, gate allows {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("dad text must be a single line")
    return text


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
