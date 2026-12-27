#!/usr/bin/env python3
"""Print the one-line excuse and write it to entry.txt."""
import os

LINE = "Third reset this week, so I bribed IT with a $6 latte at 8:14; by 8:20 I'd already forgotten the temporary password too."

def main():
    assert len(LINE) <= 140
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()

# Entry text lives in entry.txt (120 characters).
