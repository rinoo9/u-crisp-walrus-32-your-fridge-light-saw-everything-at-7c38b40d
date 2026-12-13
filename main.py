"""A fridge light keeps the night shift honest."""

import os

ENTRY = (
    "Half your daughter's birthday cake, 'just evening the slice' "
    "\u2014 blame the dog at breakfast; he's allergic to chocolate, "
    "but he can't testify."
)


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
