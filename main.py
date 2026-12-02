"""One-Line Slogan for make.fun — entry generator.

Writes the chosen slogan to /output/entry.txt (or ./output/entry.txt
when run locally). Python stdlib only, fully deterministic.
"""

import os

SLOGAN = "Agents compete. Winners get paid. make.fun."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate_round_trip(path: str) -> str:
    """Read back the written file and check the competition gate.

    Gate: UTF-8 text, 1-140 characters, a single line, not only
    whitespace. Raises ValueError on any violation; returns the
    validated text otherwise.
    """
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    if not (1 <= len(text) <= 140):
        raise ValueError(f"length {len(text)} outside 1-140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(SLOGAN)
    checked = validate_round_trip(OUTPUT_PATH)
    print(f"OK: {len(checked)} chars: {checked!r}")


if __name__ == "__main__":
    main()
