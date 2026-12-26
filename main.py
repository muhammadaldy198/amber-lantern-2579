"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself moving the alarm across the room makes me disciplined, "
    "then at 6:20 I cross the floor, silence it, and return to bed "
    "like a trained athlete."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
