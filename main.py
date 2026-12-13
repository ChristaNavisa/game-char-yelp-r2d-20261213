import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 He lowered the difficulty mid-boss, "
    "then told his friends he beat it on hard. "
    "I was there. I am the receipt, and I am bleeding on it."
)


def main():
    assert 1 <= len(LINE) <= 199
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
