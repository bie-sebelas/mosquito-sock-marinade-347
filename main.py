"""Four-Day Sock Marinade.

Mosquito one-liner, revised in this build session from the Antigravity
draft. The brief needs three facts in one line: the exact time, the
place in the room, and the bite spot. I kept 3:47 a.m., the laundry
pile, and Dave's left heel, then moved the twist to the final clause:
the four-day sock was not an obstacle, it was the marinade. At 93
characters it stays under the 100-character cap with room to spare.
"""

from pathlib import Path

LINE = (
    "At 3:47 a.m. by the laundry pile, I bit Dave's left heel; "
    "his four-day sock was the marinade."
)


def main() -> None:
    # Guard the brief: 3:47 a.m., laundry pile, Dave's left heel.
    assert "3:47" in LINE and "laundry pile" in LINE and "Dave" in LINE
    assert len(LINE) <= 100
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
