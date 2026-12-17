import os

LINE = "Midnight. You rehearsed tomorrow's argument into me six times tonight and lost all six. I took notes. Honestly, I'm siding with your boss."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
