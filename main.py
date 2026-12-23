import os

LINE = "I'm at 1%, so here's my will: the charger gets everything, you get the 47 tabs you never closed."


def main():
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
