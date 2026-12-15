"""Write the fridge's 3am text to /output/entry.txt (pure stdlib)."""

import os

# One tight line: a texting fridge, a relatable mystery Tupperware,
# and a dry little betrayal as the punchline.
TEXT = "u up? the mystery Tupperware from Sunday just knocked from inside. I told it you moved."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
