import os

ENTRY = "refactor: rename one variable (214 files, +18,402/-17,991); git blame now needs a group chat"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
