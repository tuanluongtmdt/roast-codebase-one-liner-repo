"""One Line, No Mercy: Roast Your Codebase.

Writes a single deadpan roast of a messy codebase to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os


def main() -> None:
    line = (
        "Our 400-line function doStuff() carries a TODO from 2019, three nested "
        "loops, and a comment that just says 'do not touch' — and nobody has."
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
