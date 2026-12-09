"""Late Again: The One-Line Excuse-Off — writes one late excuse to /output/entry.txt."""

import os

EXCUSE = "My smart lock updated overnight and now only opens for my landlord, so I waited outside my own flat asking permission to leave."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
