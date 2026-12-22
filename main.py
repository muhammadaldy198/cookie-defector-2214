import os

# One gift tag from the ladder, 113 characters, written exactly as judged.
LINE = (
    "To: Dad. From: the ladder. You fell off me Dec 3 hanging lights, "
    "told Mom it was ice. I want custody of the roof."
)


def main():
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
