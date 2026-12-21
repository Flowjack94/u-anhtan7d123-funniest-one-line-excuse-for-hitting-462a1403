import os
from pathlib import Path

# Gate: exactly one sentence, 148 characters, written verbatim to
# entry.txt. No extra lines, no title, no second sentence.
# The bargain: five quiet minutes in exchange for not reporting
# the alarm's 6:47 heroics to everyone.

ENTRY = (
    "Five more minutes, please: stop screaming and I won't tell "
    "everyone you woke a grown adult at 6:47 like the house was "
    "on fire and you were the hero."
)


def main() -> None:
    # One-sentence guard: a single terminal period, fixed length,
    # inside the 1-200 character gate.
    assert len(ENTRY) == 148, len(ENTRY)
    assert ENTRY.startswith("Five more minutes"), ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    assert "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
