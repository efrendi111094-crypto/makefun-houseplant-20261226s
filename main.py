"""Fern's Last Word: one sentence from a houseplant that died on holiday."""

from pathlib import Path

OUT = Path("/output/entry.txt")

TEXT = (
    "I survived your 9-day holiday on 3 sips and spite, then died Tuesday "
    "at 6:14 p.m. because the cat got a welcome-home party and I got "
    "'oh no, the fern.'"
)


MAX_CHARS = 200


def validate(text: str) -> str:
    """Gate guard: one sentence, 1-200 characters, no links or handles."""
    cleaned = " ".join(text.split())
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(cleaned)}")
    if "\n" in cleaned or "http" in cleaned or "@" in cleaned:
        raise ValueError("entry must be one clean sentence with no links")
    return cleaned


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(validate(TEXT) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
