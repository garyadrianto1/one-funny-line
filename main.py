import os

LINE = "My plant died, so I bought a plastic one. It died too. I have accepted that I am the problem."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
        f.write(LINE)


if __name__ == "__main__":
    main()
