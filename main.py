"""Entry for the make.fun bounty "Your Fridge Light Saw Everything at 3 A.M."

Writes one line (160 characters or fewer), spoken by the fridge light at
3 a.m., naming the leftover being eaten, the excuse made in the moment,
and who gets blamed at breakfast, turning on its last clause.
"""

import os

ENTRY = (
    "At 3:03 he ate the wedding cake saved for their anniversary: "
    "'a taste test.' Tomorrow he'll blame the dog, who has been dead since March."
)


def main() -> None:
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
