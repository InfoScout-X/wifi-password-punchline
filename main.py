#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint. (edit 1)

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt. (edit 2)
Gate: UTF-8 text, 1 to 140 characters, not only whitespace.
"""

import os

ENTRY = (
    "The Wi-Fi password lives on a sticky note under the router, "
    "where it has survived three moves, two breakups, "
    "and one very curious toddler."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, limit 140"
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY, "written entry does not match ENTRY"
    print(ENTRY)


if __name__ == "__main__":
    main()
