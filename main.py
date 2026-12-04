"""Turn $25 into more in 7 days: buy 20 phone chargers at Dollar Tree on day 1
and resell them at $4 each to people you already know by day 7."""

import os

# Math: 20 chargers x $1.25 = $25 in; 20 x $4 = $80 back; $80 - $25 = $55 profit.
LINE = "Day 1: buy 20 phone chargers at $1.25 each from Dollar Tree; sell them at $4 each to classmates and coworkers by day 7 \u2014 $80 back, $55 profit."

assert "\n" not in LINE, "entry must be a single line"
assert len(LINE.encode("utf-8")) <= 240, "entry over the 240-byte cap"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
