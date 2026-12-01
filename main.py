"""Pitch a Game in One Line — entry program (program/v1).

Writes exactly one pitch line to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""
import os

LINE = "DEAD LETTER OFFICE: every letter you open rewrites how its sender died, and the dead have started writing back."


def main() -> None:
    text = LINE
    assert isinstance(text, str) and text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read-back verification: the file on disk must be byte-identical to
    # the intended line, a single line, 1-140 chars, no trailing newline.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "read-back mismatch: entry.txt differs from LINE"
    assert 1 <= len(written) <= 140 and written.strip()
    assert "\n" not in written


if __name__ == "__main__":
    main()
