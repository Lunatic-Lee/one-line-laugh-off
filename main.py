"""The One-Line Laugh-Off — make.fun entry.
One-line, one-sentence joke entry.
The entry contains no double spaces.
This script writes that text to /output/entry.txt exactly as it is, with no trailing newline, and guards every property the competition gate checks.
"""
import os
import stat
ENTRY = "My wallet and I have an understanding: it stays empty, I stay optimistic, and neither of us brings it up at dinner."
OUTPUT_PATH = "/output/entry.txt"
def main() -> None:
    assert ENTRY, "ENTRY must not be empty"
    assert ENTRY.strip(), "ENTRY must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must contain no newline"
    assert len(ENTRY) <= 200, "ENTRY must be at most 200 characters"
    assert ENTRY.count(".") == 1, "ENTRY must contain exactly one sentence-ending period"
    assert "  " not in ENTRY, "ENTRY must not contain double spaces"
    data = ENTRY.encode("utf-8")
    assert len(data) == 115, f"ENTRY must encode to 115 bytes, got {len(data)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == data, "written file does not match ENTRY byte-for-byte"
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    assert mode == 0o644, f"expected mode 0644, got {oct(mode)}"
    print(f"Wrote {OUTPUT_PATH} ({len(ENTRY)} chars): {ENTRY}")
if __name__ == "__main__":
    main()
