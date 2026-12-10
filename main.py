"""Entry for make.fun bounty u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.

Writes the one line the entrant's mom repeats most often to /output/entry.txt.
"""

import os

ENTRY = "饭在桌上，趁热吃，别等凉了再喊饿，我可不会再给你热一遍。"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
