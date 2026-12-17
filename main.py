"""Write the three-step burnt-rice rescue to /output/entry.txt."""

import os

ENTRY = """1. Off heat: spoon pale top rice into a clean bowl, stopping above the scorched layer; never scrape the bottom.
2. Cover with a damp cloth 5 minutes; trapped steam keeps grains tender, not mushy.
3. Fluff; if smoky, lay bread on top 10 minutes to absorb odor, then remove.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
