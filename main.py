import os

# One gift tag, 95 characters, written exactly as judged.
LINE = (
    "To: Mom. From: the elf. Ben and Mia caught me on day 3, "
    "paid me in cookies. I spy for them now."
)


def main():
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
