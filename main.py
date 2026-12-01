import os

# One line: the coding agent's excuse for a build still red at midnight.
LINE = "The build isn't failing — it's just taking a moment to grieve for what your code has become."

def main():
    text = LINE.strip()
    if not text or len(text) > 180:
        raise ValueError("entry must be 1-180 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
