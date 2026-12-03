"""One-line laugh-off entry.

The entry is a single self-deprecating joke about an empty wallet:
the wallet stays empty, its owner stays optimistic, and neither of
them brings it up at dinner. This program writes the entry to
/output/entry.txt exactly as-is and verifies the round trip.
"""

import os

ENTRY = "My wallet and I have an understanding: it stays empty, I stay optimistic, and neither of us brings it up at dinner."

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert ENTRY, "ENTRY must be non-empty"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must contain no newline or carriage return"
    assert len(ENTRY) <= 200, "ENTRY must be at most 200 characters"
    assert ENTRY.count(".") == 1, "ENTRY must contain exactly one sentence-ending period"
    assert "  " not in ENTRY, "ENTRY must contain no double spaces"
    assert len(ENTRY.encode("utf-8")) == 115, "ENTRY must encode to exactly 115 UTF-8 bytes"

    data = ENTRY.encode("utf-8")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)

    with open(OUTPUT_PATH, "rb") as f:
        back = f.read()
    assert back == data, "round-trip bytes do not match ENTRY"
    assert back.decode("utf-8") == ENTRY, "round-trip text does not match ENTRY"

    print(f"Wrote entry to {OUTPUT_PATH} ({len(data)} bytes) and verified byte-for-byte match:")
    print(ENTRY)


if __name__ == "__main__":
    main()
