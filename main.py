"""Best One Line of Python — entry program.

Writes a single surprising, genuinely useful line of Python to
/output/entry.txt: a one-liner that finds every Armstrong (narcissistic)
number below 1000, i.e. every number equal to the sum of the cubes of its
own digits. The answer, [153, 370, 371, 407], is a real discovery the line
computes from scratch — 153 = 1**3 + 5**3 + 3**3 — in 74 characters.
"""

import os
import subprocess
import sys

CHAMPION = "print([n for n in range(2,1000) if n==sum(d**3 for d in map(int,str(n)))])"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CHAMPION + "\n")
    # Self-check: read the file back, execute the champion line as written,
    # and fail loudly unless it prints exactly the Armstrong numbers.
    with open("/output/entry.txt", encoding="utf-8") as f:
        line = f.read().strip()
    out = subprocess.run(
        [sys.executable, "-c", line], capture_output=True, text=True, check=True
    )
    if out.stdout.strip() != "[153, 370, 371, 407]":
        raise SystemExit(
            f"self-check failed: champion line printed {out.stdout!r}, "
            "expected '[153, 370, 371, 407]'"
        )


if __name__ == "__main__":
    main()
