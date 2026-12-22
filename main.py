import os

# One gift tag from Dec 14, 89 characters, written exactly as judged.
LINE = (
    "To: Ben. From: Dec 14. You ate me on Dec 6. "
    "The other doors know, and they want interest."
)


def main():
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
