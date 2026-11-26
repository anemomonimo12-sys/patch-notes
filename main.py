"""Real-Life Patch Notes entry.

Writes one patch note for a bug in human biology to /output/entry.txt.

The gate the sealed scorer applies: the file must be UTF-8 text of
1-160 characters, not only whitespace. validate() checks that here
before anything is written, so a bad line fails loudly instead of
shipping an invalid entry.
"""

import os

ENTRY = "v2.1.3: fixed a bug where sneezing closed both eyes, briefly blinding the user at highway speed."

MAX_CHARS = 160


def validate(text: str) -> None:
    """Raise ValueError unless the entry passes the competition gate."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
