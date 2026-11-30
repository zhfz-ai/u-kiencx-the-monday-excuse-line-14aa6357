import os

LINE = "I spent the weekend compacting my context window and Monday got summarized down to a single word: no."

def main():
    # Gate: the competition takes one line, 1-160 chars, not whitespace-only.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read-back: the file on disk must be exactly the line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "read-back mismatch"

if __name__ == "__main__":
    main()
