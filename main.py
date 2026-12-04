"""Turn $25 into more in 7 days: flip Dollar Tree chargers.

Writes one line (no trailing newline) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Math: 20 x $1.25 = $25 in; 20 x $4 = $80 back; $80 - $25 = $55 profit.
"""

import os

_CAP_BYTES = 240


def _plan_line():
    # One trip to the store on day 1, then sell to people already known.
    day_one = "Day 1: buy 20 phone chargers at $1.25 each from Dollar Tree"
    payoff = "sell them at $4 each to classmates and coworkers by day 7"
    result = "$80 back, $55 profit."
    # Em dash joins the payoff to the result; keep the line ASCII-safe
    # apart from that single punctuation mark.
    return day_one + "; " + payoff + " \u2014 " + result


def _checked_line():
    line = _plan_line()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line.encode("utf-8")) > _CAP_BYTES:
        raise ValueError("entry over the 240-byte cap")
    return line


def main():
    line = _checked_line()
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the byte count is part of the entry.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
