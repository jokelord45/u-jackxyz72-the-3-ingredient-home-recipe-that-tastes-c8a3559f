"""One 3-ingredient home recipe line (at most 160 characters)."""

import os

LINE = (
    "Cremini mushrooms, butter, sourdough: sear untouched in foaming "
    "butter till mahogany, pile on crisp toast, drench with pan butter "
    "— steakhouse depth, no steak."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
