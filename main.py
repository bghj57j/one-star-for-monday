# One Star for Monday — make.fun entry.
# A one-star review of Monday written as though Monday were a restaurant.
"""One Star for Monday — make.fun entry.

Writes the entry line to the output directory.
"""
import os


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = "One star. Booked a table for Saturday, got seated on Monday instead. The special was a 7 a.m. alarm and the chef was my boss."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
