"""The Meeting That Should Have Been One Line.

Writes one original sentence to $MAKEFUN_OUTPUT_DIR/entry.txt: the single
line that could have replaced an entire pointless meeting. Deterministic,
no network, writes only inside the output directory.
"""

import os

LINE = (
    "We've spent an hour in this meeting deciding to schedule another "
    "meeting \u2014 which means this meeting's only achievement was proving "
    "it never needed to happen."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
