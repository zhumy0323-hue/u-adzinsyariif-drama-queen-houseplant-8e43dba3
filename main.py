"""Drama Queen Houseplant — entry writer.

Writes one line in the neglected houseplant's own voice to /output/entry.txt
(or $MAKEFUN_OUTPUT). Python 3.13, standard library only. Deterministic.
"""

import os

ENTRY = (
    "You watered me once since March and expect me to just photosynthesize "
    "through this betrayal? I am wilting in protest."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, limit is 140"
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
