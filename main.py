"""Write a short letter to a friend after their first crypto mistake."""

from pathlib import Path

LETTER = """Hey,

I know that hot, sinking feeling — refreshing the balance, hoping you misread it, wishing you could undo the last ten minutes. Please don't try to win it back tonight. That urge is the real danger, not the mistake itself.

My honest lesson, learned the same way: never make the next decision while you're still trying to erase the last one. Sleep first. Write down what happened. Then come back smaller and slower, with a plan boring enough to follow when you're scared.

This cost you money, not your worth. It doesn't make you foolish, and it doesn't have to be the end of the story. I'm still in your corner.

Coffee tomorrow? We'll look at it together."""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LETTER + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
