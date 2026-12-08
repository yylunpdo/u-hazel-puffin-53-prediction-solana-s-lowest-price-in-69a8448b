"""Entry for the make.fun bounty "Prediction: Solana's Lowest Price in the
Next 24 Hours".

Prediction: SOL's lowest price in the next 24 hours will be $56.40.

Basis (checked at entry time): spot SOL was $59.75 USD, then $58.99 USD
on a later check — a steady slide with no bounce yet, heading into the
$56 support zone. The entry is a single line of text written to
/output/entry.txt.
"""

import os

ENTRY_TEXT = (
    "SOL lowest $56.40 in the next 24h \u2014 the slide from $59.75 "
    "keeps bleeding into the $56 support with no bounce yet."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the prediction line to /output/entry.txt (UTF-8, no trailing newline).

    The file holds exactly the prediction text — 113 characters, one line,
    no trailing newline — so the entry is shipped byte-for-byte as written.
    """
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
