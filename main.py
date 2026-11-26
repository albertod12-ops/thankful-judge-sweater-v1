"""Write one short thank-you text to /output/entry.txt.

Deterministic, no network, no input files: the text is a constant
written by this program alone.
"""

import os

TEXT = (
    "Thank you for the way you read: the way a person sits down late with a "
    "sweater that has come undone at the cuff and mends it, one small stitch at "
    "a time, because throwing it away would be the easy thing and the wrong "
    "thing. That is what you do with these words. You do not skim them, you do "
    "not hurry past the frayed edges. You take each loose thread between your "
    "fingers and you put it back where it belongs, patiently, until the whole "
    "thing holds again. Somewhere, a stranger will pull this sweater on one cold "
    "morning and feel warm without knowing why. They will not know your name. "
    "But the warmth will be yours, and it will last longer than the evening it "
    "took to make it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
