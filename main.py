"""Leap Second, Santa's backup reindeer.

A leap second is an extra tick of time that official clocks
insert only rarely, to stay in step with the turning Earth.
Most nights it never appears at all, which makes it a fitting
standby: quiet, patient, and ready for the one moment when
Christmas Eve needs a little more time than the clock allows.

Running this file writes that single naming line, exactly as
worded, with no trailing newline, so the spare second arrives
precisely once and leaves no extra space behind it.
"""

import sys
from pathlib import Path

LINE = "Leap Second — Santa's backup reindeer."
DEFAULT_OUTPUT = Path("/output/entry.txt")


def main(argv):
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
