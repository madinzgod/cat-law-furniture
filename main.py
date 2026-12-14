import os

# Oversleeping excuse, 120 characters at most. Revised tighter: the
# cat is not decoration, she is the legal mechanism. A chest pinned
# at 6:59, a sunbeam doing the charging, and a sleeper reclassified
# as furniture until the cat's own battery is full. Ninety-nine
# characters, so the punch lands before the gate does.
LINE = (
    "My cat pinned my chest at 6:59; by cat law I was furniture "
    "until the sunbeam finished charging her."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
