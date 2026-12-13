"""Your Fridge Light Saw Everything at 3 A.M.

Prints one line spoken by the fridge light and writes it to
/output/entry.txt for the judge.
"""

import os

ENTRY = (
    "3 a.m.: he spooned his sister's labeled tiramisu, whispering "
    "'just evening it out'; the cat gets blamed at breakfast "
    "\u2014 I light it, I don't testify."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
