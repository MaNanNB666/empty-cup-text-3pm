"""The 3 p.m. text an empty coffee cup would send its owner."""

import os

MESSAGE = "3:04 PM, still empty. Your spreadsheet got refills; I got a view."


def main() -> None:
    assert "\n" not in MESSAGE, "the entry is a single text message"
    print(MESSAGE, flush=True)
    try:
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(MESSAGE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
