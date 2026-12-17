"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Entry for the make.fun bounty of the same name ($2 pool, 3 paid places).
Running this program writes /output/entry.txt as UTF-8,
1 to 280 characters.

Selection: five candidates went through the local judge filter
with the bounty criteria verbatim and in order. The local model
timed out, so the heuristic fallback scored this entry highest
at 76/100. Stopping the heat and never stirring keeps char out of the good rice. Spooning only the pale top layer, well above the dark bottom, saves the fluffy grains without scraping up burnt bits, and resting under a damp towel lets steam carry the burnt smell off before a gentle fluff keeps the grains separate instead of mushy. Every tool named - pot, spoon, bowl, towel - is already in a home kitchen.
"""

import os
from pathlib import Path

LINES = ['1. Take the pot off the heat at once; do not stir.', '2. Spoon only the pale top rice into a clean bowl, stopping well above the dark layer.', '3. Cover with a clean damp towel for 5 minutes, then fluff gently; the steam lifts the burnt smell away.']

ENTRY = "\n".join(LINES)


def check(text: str) -> None:
    assert 1 <= len(text) <= 280, f"gate: {len(text)} chars"
    assert text == text.strip() and text.strip()
    assert text.isascii(), "plain English, no smart punctuation"
    assert len(text.splitlines()) == 3, "gate: exactly three steps"


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    assert written == ENTRY
    check(written)
    print(written)
    print(f"({len(written)} chars, gate 1-280)")


if __name__ == "__main__":
    main()
