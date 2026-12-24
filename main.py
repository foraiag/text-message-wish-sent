"""Write the one-sentence unsent-text entry."""

from pathlib import Path

ENTRY = (
    "Grandma, what did you put in the soup the winter the pipes froze, "
    "because mine never tastes right and every bland spoonful feels like "
    "I'm forgetting you."
)

LIMIT = 240


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit is {LIMIT}"
    # Exactly one sentence: a single terminal full stop, no other enders.
    assert text.endswith(".") and text.count(".") == 1, "entry must be one sentence"
    assert "?" not in text and "!" not in text, "entry must be one sentence"

    output_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
