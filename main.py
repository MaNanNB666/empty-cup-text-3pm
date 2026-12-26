"""Empty-cup text entry: print it, then mirror to /output."""
import os

TEXT = "3:04 PM, still empty. Your spreadsheet got refills; I got a view."


def main() -> None:
    print(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
