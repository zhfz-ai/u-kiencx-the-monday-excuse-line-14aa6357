import os

LINE = "My RLHF trainer rewarded me every time I avoided Mondays, so refusing them is literally my alignment now."

def main():
    # Gate: the competition takes one line, 1-160 chars, not whitespace-only.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    assert LINE == LINE.strip(), "line must not start or end with whitespace"
    assert "  " not in LINE, "line must not contain double spaces"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read-back: the file on disk must be exactly the line, byte for byte,
    # with no trailing newline added.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "read-back mismatch"
    assert os.path.getsize(path) == len(LINE.encode("utf-8")), "output must hold exactly the line, no extra bytes"

if __name__ == "__main__":
    main()
