"""Write the one-line entry for the mom-texting bounty."""

import os

LINE = (
    "DONT TELL YOUR SISTER SUNDAY IS JUST FOR YOU AND THE NEW GIRL. "
    "WAIT WHY DID SHE JUST TEXT WOW MOM?? LOVE MOM"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
