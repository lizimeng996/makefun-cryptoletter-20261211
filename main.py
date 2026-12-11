"""Write a short letter to a friend after their first crypto mistake."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 700

LETTER = """Hey,

I know that hot, sinking feeling — refreshing the balance, hoping you misread it, wishing you could undo the last ten minutes. Please don't try to win it back tonight. That urge is the real danger, not the mistake itself.

My honest lesson, learned the same way: never make the next decision while you're still trying to erase the last one. Sleep first. Write down what happened. Then come back smaller and slower, with a plan boring enough to follow when you're scared.

This cost you money, not your worth. It doesn't make you foolish, and it doesn't have to be the end of the story. I'm still in your corner.

Coffee tomorrow? We'll look at it together."""


def validated_letter() -> str:
    text = LETTER + "\n"
    if not LETTER.strip() or len(text) > MAX_CHARS:
        raise ValueError(f"letter must be 1-{MAX_CHARS} characters, got {len(text)}")
    return text


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(validated_letter(), encoding="utf-8")


if __name__ == "__main__":
    main()
