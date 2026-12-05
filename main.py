# makefun anchor 08a488af5139625ab4c6015a52da8d2461eec1ec round 34561523
"""Write one original line promoting Indonesia to /output/entry.txt.

Stdlib only, no network, deterministic: the same bytes every run.
"""

import os

ENTRY = (
    "At 5 a.m. on Mount Bromo the volcano breathes below your boots, "
    "and by 7 the warung lady is already pouring your second kopi "
    "tubruk like you have lived there for years."
)


def main() -> None:
    out_dir = "/output"
    if not os.path.isdir(out_dir):
        os.mkdir(out_dir)
        os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
